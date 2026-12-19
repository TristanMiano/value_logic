"""Students choose examples that turn directions on boards into questions.

Policies receive only binary replies before the offers they must decide.
No role names are supplied to the selection procedure.
"""
from itertools import product
import numpy as np
from numba import njit
from scipy.spatial import ConvexHull, QhullError
from support import child
from heritage import gather, rms
from grant import stage

LAWS = dict(both=[1,1,1,1], together=[19,1,1,19], aligned=[1,0,0,1],
            apart=[1,19,19,1], clash=[0,1,1,0], goal=[1,1,0,0], power=[1,0,1,0])


@njit(cache=True)
def ballots(values,signs,width):
    """Tie on score selects first. Exact indifference on payoff randomizes."""
    reply = np.zeros((len(values),2))
    for row in range(len(values)):
        for i in range(0,values.shape[1],width):
            j = i
            for k in range(i+1,i+width):
                if abs(values[row,k])>abs(values[row,j]):
                    j = k
            sense = 1. if values[row,j]>=0 else -1.
            reply[row] += signs[j,:2]*sense
    return reply/(values.shape[1]//width)


def replies(rules,school,width):
    f,y,_ = school
    assert len(f)%width==0
    half = ballots(np.ascontiguousarray(rules@f.T),np.sign(y),width)
    return np.column_stack([half,-half[:,::-1]])


def law(which):
    p=np.array(LAWS[which],float)
    return p/p.sum()


def vertices(b):
    # Binary answers on assignments 3 and 4 are negations of 2 and 1.
    v,ix = np.unique(b[:,:2],axis=0,return_index=True)
    if len(v)<3 or np.linalg.matrix_rank(v[1:]-v[0])<2:
        return ix[[0,-1]]
    try:
        return ix[ConvexHull(v).vertices]
    except QhullError:
        # A near-line can arise from roundoff of mathematically equal rates.
        pass
    return ix[ConvexHull(np.round(v,11)).vertices]


def distribution(b,p):
    # b shape [pair,question,assignment]. No assignment names here.
    signs = np.asarray(list(product([-1,1],repeat=b.shape[1])))
    q = (1+b[:,None]*signs[None,:,:,None])*.5
    return q.prod(2)*p[None,None,:]


def pick(ans,p,t,limit=None):
    if limit is None:
        # On two opposite assignments, do not use counterfactual answers
        # to choose among equally good questions on the one visible axis.
        if np.count_nonzero(p)==2 and np.allclose(p,p[::-1]):
            q = int(np.argmax(abs(ans[:,np.argmax(p)])))
            return np.array([q]),np.array([q,q])
        choices = vertices(ans)
    else:
        choices = np.arange(limit)
    solo = choices[:,None]
    combos = choices[np.transpose(np.triu_indices(len(choices)))]
    def best(options):
        weights=distribution(ans[options],p)
        scores=np.abs(weights@t.T).sum((1,2))
        return options[np.argmax(scores)]
    return best(solo),best(combos)


def school_data(src,n,i,key,pilot,kind='old',amount=1024,skill='lead'):
    def sample(name):
        x,z,y = gather(src,n,i,name)
        if skill=='border':
            y = y[:,[5,6]]
        return x,z,y
    bank = sample('a')
    # Match the primitives of study 15, here with a full enrollment.
    x,z,y = bank
    sd = rms(x)
    xx = x/sd
    zz = z/rms(z) if kind=='old' else xx[:,-12:]
    pen = .15*np.trace(xx.T@xx)/xx.shape[1]
    h = np.linalg.solve(xx.T@xx+pen*np.eye(xx.shape[1]),xx.T@zz)
    params = sd,h,rms(y[:,:2])
    practice = sample('practice')
    study = sample('study')
    if pilot:
        def cuts(dataset,first):
            return tuple(v[first:first+2048] for v in dataset)
        train = cuts(practice,0)
        test = cuts(practice,2048)
        seen = cuts(study,0)
        new = cuts(study,2048)
        shift = test
    else:
        train = practice
        seen = study
        test = sample('hold')
        shift = sample('fast')
        new = sample('plain')
    menus = [stage(data,params) for data in (train,test,shift)]
    # An entirely separate prediction of value for action, fit on the
    # decision practice games. Linear in the joint unnormalized weights.
    x,t,raw = stage(seen,params)
    _,z,true = stage(new,params)
    inp = seen[0]/sd
    dim = inp.shape[1]
    coef = np.linalg.solve(inp.T@inp+.15*np.sum(inp**2)/dim*np.eye(dim),inp.T@t)
    pred = (new[0]/sd)@coef
    rng=np.random.default_rng(child(key,n,i))
    rules=np.concatenate([np.eye(12),rng.normal(size=(amount,12))])
    return menus,t,z,pred,rules


def value(w,pay,pred=None):
    d = w@pay.T
    if pred is None:
        return abs(d).sum(axis=(-2,-1))
    return (np.sign(np.round(w@pred.T,13))*d).sum(axis=(-2,-1))


def solve(ans,measured,ids,t,z,pred,p,q):
    """p selection law, q deployment. Train and act on p, evaluate on q."""
    design = distribution(ans[None,ids,:],p)[0]
    future = distribution(measured[None,ids,:],q)[0]
    avail = q@abs(z).sum(0)
    teach = p@abs(t).sum(0)
    paid = future@z.T
    payoff = np.sign(np.round(design@pred.T,13))
    gain = (payoff*paid).sum()/avail
    exact = abs(paid).sum()/avail
    forecast = value(future,z,pred)/avail
    train = value(design,t)/teach
    know = np.sum((np.sign(pred)*z)@q)/avail
    initial = abs(z@q).sum()/avail
    blind = np.sign(np.round(pred@p,13))@(z@q)/avail
    # Independent causal replacements of bits by fair coins.
    drop = []
    delta = []
    causal = []
    for j,row in enumerate(ids):
        forgotten=measured[ids].copy()
        forgotten[j]=0.
        v=distribution(forgotten[None],q)[0]
        drop.append(gain-(payoff*(v@z.T)).sum()/avail)
        c,d=(z[:,0]+z[:,1])/2,(z[:,0]-z[:,1])/2
        use = abs(c)>abs(d)
        other = abs(d)>abs(c)
        effect = (payoff*((future-v)@z.T)).sum(0)
        causal.append([effect[use].sum()/avail,effect[other].sum()/avail])
        delta.append(exact-value(v,z)/avail)
    # Post hoc interventions, measured on all four including absent duties.
    def roles(matrix):
        v=matrix[ids]
        c,d=(v[:,0]+v[:,1])/2,(v[:,0]-v[:,1])/2
        return np.stack([c,d],axis=1)
    eff=roles(measured)
    u,v=abs(eff).max(0)
    # Assign roles ONLY on training, measure same orientation on held menus.
    xy=roles(ans)
    a,b = (0,0)
    if len(ids)==2:
        a,b=(0,1) if abs(xy[0,0])+abs(xy[1,1])>=abs(xy[0,1])+abs(xy[1,0]) else (1,0)
    r=eff[a,0]*np.sign(xy[a,0])
    s=eff[b,1]*np.sign(xy[b,1])
    ca=abs(eff[a,1])
    da=abs(eff[b,0])
    dual = (r>.3 and s>.3 and r-ca>.15 and s-da>.15 and len(ids)==2)
    return dict(gain=gain,training=train,ceiling=exact,matched=forecast,known=know,
                blind=blind,reference=initial,c=u,d=v,first=r,second=s,
                leak_c=ca,leak_d=da,dual=float(dual),same=float(len(set(ids))==1),
                minor=min(drop),major=max(drop),essential=min(delta),
                area=abs(np.linalg.det(eff)) if len(ids)==2 else 0.,
                mixture=np.mean(ids>=12),primary=float((ids==0).any()),
                need_c=causal[a][0]-causal[b][0],need_d=causal[b][1]-causal[a][1])


@njit(cache=True)
def aggregate(val,answer,order,probs):
    """Divide probability of a maximum falling in a tie group evenly."""
    out=np.zeros((len(probs),len(val),2))
    for i in range(len(val)):
        row=order[i]
        at=0
        while at<len(row):
            end=at
            s=t=0.
            while end<len(row) and abs(val[i,row[end]])==abs(val[i,row[at]]):
                ix=row[end]
                sign = 1. if val[i,ix]>=0. else -1.
                s += answer[ix,0]*sign
                t += answer[ix,1]*sign
                end+=1
            for j in range(len(probs)):
                out[j,i,0] += s*(probs[j,end]-probs[j,at])/(end-at)
                out[j,i,1] += t*(probs[j,end]-probs[j,at])/(end-at)
            at=end
    return out


def expectations(rules,school,sizes):
    f,y,_ = school
    x = rules@f.T
    order = np.argsort(np.abs(x),axis=1)
    probs = (np.arange(len(y)+1)/len(y))[None,:]**np.asarray(sizes)[:,None]
    half = aggregate(x,np.sign(y),order,probs)
    return np.concatenate([half,-half[:,:,::-1]],2)


def benchmark(z,p):
    scale=p@abs(z).sum(0)
    cash=z*p
    # Know exactly one sign, including when the other is constant.
    ca=(abs(cash[:,0]+cash[:,1])+abs(cash[:,2]+cash[:,3])).sum()/scale
    sa=(abs(cash[:,0]+cash[:,2])+abs(cash[:,1]+cash[:,3])).sum()/scale
    return dict(control=ca,purpose=sa,gc=1-sa,gd=1-ca)


def check_one():
    rng = np.random.default_rng(17718)
    n=0
    for m in (3,4):
        for _ in range(90):
            values = rng.integers(-3,4,size=(4,5)).astype(float)
            answers = rng.integers(-1,2,size=(5,2)).astype(float)
            f = np.eye(5)
            w = expectations(values,(f,answers,None),[m])[0,:,:2]
            menus = np.array(list(product(range(5),repeat=m))).ravel()
            z = ballots(np.ascontiguousarray(values[:,menus]),answers[menus],m)
            np.testing.assert_allclose(w,z,atol=1.e-12)
            n+=1
    print(n,'menu cases')


if __name__=='__main__':
    check_one()
