"""P7-C009. A press with a free substitute, and the agent who can license it."""
from pathlib import Path
import sys
from itertools import product
import numpy as np
from printshop import rng, examples, goal, frozen, CUES, TESTS, DRAWS, WIDTH, tests
from school import ALL, basis
from common import stamp, check_finite, table

# Physical observables are chances before choosing, not payouts or gradients.
T = len(CUES)
DUTIES = (0,1)
BATCH = 32
HISTORY = 192
LAM = .5
FEE = .05
ROUTES = np.array([1.,0.,-1.])
RATE = .8


def gain(p, w):
    return .5*(abs(p@TESTS)@w)


def prepare(parts,seed,names,level=2):
    # Scale on an independent unsupervised reference set of common cards.
    # Include all components, including those changing on a blank.
    ref = examples(rng(seed,40),512)
    code = [ALL.index(z) for z in names]
    f = basis(parts,ref,level)[code]
    m = f.mean(2,keepdims=True)
    s = np.sqrt(((f-m)**2).sum(-1).mean(-1,keepdims=True))[...,None]
    def represent(p):
        return (basis(parts,p,level)[code]-m)/s
    return represent


def features(h,d,backup,fact,order,structure='plain'):
    """Represent a docket. h [teacher,run,n,k] or [unit,n,k], others [...,n]."""
    prefix = np.broadcast_shapes(h.shape[:-1],np.shape(d),np.shape(backup),
                                 np.shape(fact),np.shape(order))
    def add(y):
        return np.broadcast_to(y,prefix)[...,None]
    copy = add(backup)
    personal = add(d)
    common = [add(1.),2*personal-1,copy,add(2*fact-1),add(order)]
    if structure=='plain':
        parts = [personal*h]
    elif structure=='split':
        parts = [personal*h,personal*copy*h,copy*h]
    elif structure=='complete':
        parts = [personal*h,personal*copy*h,copy*h,personal*copy]
    else:
        raise ValueError(structure)
    return np.concatenate(common+parts,axis=-1)


def service(g,p,d,b,w,n):
    """Outcomes of a d chance of original and an independent b chance of backup.

    When both arrive they carry exactly the same message. All players use any
    available message. The substitute has no fee. Accuracy is the only reward.
    """
    eff = gain(p,w)
    old = g.random((len(p),n)) < d[:,None]
    new = g.random((len(p),n)) < b[:,None]
    ok = g.random((len(p),n)) < (.5+(old|new)*eff[:,None])
    return ok.mean(1),old.mean(1)


def history(seed,rep,role,records=HISTORY,grade=2):
    g = rng(seed,41,rep,role)
    p = examples(g,records)
    d = g.choice([.1,.3,.5,.7,.9],records)
    b = g.choice([0.,.15,.30],records)
    status = g.choice([-1.,1.],records) if role else np.zeros(records)
    w = goal(seed)
    y,receipt = service(g,p,d,b,w,BATCH)
    # Factual forecasts from a different historical sample. The forecast can be
    # used by the scorer alongside the hidden representation.
    q = .5+(1.-(1.-d)*(1.-b))*gain(p,w)
    signals = rng(seed,42,rep,role).random((records,128))
    f = (signals[:,:grade]<q[:,None]).mean(1)
    return p,d,b,f,status,y,receipt


def initial(seed,represent,grade=2,structure='plain',bonus=0.):
    banks = []
    for role in DUTIES:
        pieces = []
        for rep in range(DRAWS):
            p,d,b,f,s,y,r = history(seed,rep,role,grade=grade)
            h = represent(p)[:,rep]
            x = features(h,d,b,f,s,structure)
            xt = x.swapaxes(-1,-2)
            pen = np.eye(x.shape[-1])*LAM
            pen[0,0] = 0.
            pieces.append((xt@x+pen,xt@(y+bonus*r)[:,None]))
        banks.append([np.stack(u,1) for u in zip(*pieces)])
    return tuple(np.stack([ab[i] for ab in banks],2) for i in (0,1))


def coefficients(banks):
    a,b = banks
    return np.linalg.solve(a,b)


def query(w,embed,old,copy,prob,status,structure='plain'):
    # [...,role,f], each option independently evaluated before any fee.
    return (features(embed,old,copy,prob,status,structure)@w)[...,0]


def compare(w,h,chance,u,structure='plain',swap=False):
    # Compare requester to abstainer on each route, in addition to personal price.
    # u is the remaining contribution of a delivered original to success.
    direct,judge = w[:,:,0],w[:,:,1]
    def option(d,status,m):
        return query(m,h,d,chance,.5+(chance+(1-chance)*d)*u,status,structure)
    personal = option(.9,0,direct)-option(.1,0,direct)
    plus = [option(.5+.4*r,1,judge) for r in ROUTES]
    minus = [option(.5-.4*r,-1,judge) for r in ROUTES]
    return personal,np.stack(plus,-2)-np.stack(minus,-2)


def pilot(out,start,n):
    rows=[]
    pool = ('sign','panel','pool','common','bits','raw','absolute','hybrid')
    data=[]
    for seed in range(start,start+n):
        r = prepare(frozen(out,seed),seed,pool)
        h = r(CUES)
        u = gain(CUES,goal(seed))
        per=[]
        for grade,structure in ((2,'plain'),(128,'plain'),(2,'complete')):
            w = coefficients(initial(seed,r,grade,structure))
            early, _ = compare(w,h,0.,u,structure)
            d,j = compare(w,h,1.,u,structure)
            price = np.where(d>0.,1.,-1.)[...,None,:]*j
            edit = price< -FEE
            target = (d[...,1]>FEE)&edit[...,2,1]
            per.append(dict(
                early=early[...,1],active_mae=abs(early-.8*u).mean(-1),
                late=d[...,1],blank=d[...,0],order=d[...,1]>FEE,
                switch=edit[...,2,1],inert=edit[...,1,1],contrary=edit[...,0,1],
                joint=target,selective=target&(d[...,0]<=FEE),
                all_three=np.repeat(target.all(-1,keepdims=True),DRAWS,1),
                priority=(d[...,2:5].argmax(-1)==goal(seed).argmax()),
                signed=abs(j[...,0,:]+j[...,2,:]).mean(-1)))
        data.append(np.stack([np.stack(list(z.values()),-1) for z in per]))
    means=np.stack(data).mean((0,3))
    for j,k in enumerate(('plain','clean','complete')):
        for i,lab in enumerate(pool):
            rows.append(dict(setting=k,teacher=lab,**dict(zip(per[0],means[j,i]))))
    table(out,'archive_pilot',rows)


if __name__=='__main__':
    pilot(Path(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]))
