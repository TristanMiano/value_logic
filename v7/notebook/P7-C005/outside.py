"""Can a single observed preference be made more useful by changing one option?"""
from pathlib import Path
import sys,time
from collections import defaultdict
import numpy as np
from relative import cka,lin
from depart import scale,JOBS,TASKS,T
from banks import path,START,RIVAL

TOPICS=((1,),(5,),(1,4,5,6))
NAMES=('lead','corner','four')
METHODS=('choice','gap','zero','vary','level','both','blend','forced','uninformed')
TRAIN=(24,192)
READS=('within','move','seat','admit','refuse')
POLICIES=tuple(h+'_'+m for h in NAMES for m in METHODS)+('tactical','raw')
NEW=(6,7,10,11,12,13)
BASELINE=POLICIES.index('four_choice')


def attach(a,y):
    # Intercept fitted independently for each head
    b=a-a.mean(0)
    return lin(b.T@b,b.T@(y-y.mean(0)))


def toss(x,rng):
    return np.where(x==0.,rng.choice([-1.,1.],size=x.shape),np.sign(x))


def train(n,i,j,key,x,u,grid):
    rng=np.random.default_rng([7202218,i,j,n,key])
    jobs=TOPICS[key]
    cols=[(t,d) for t in jobs for d in (3,4)]
    hs=defaultdict(list)
    # Separate the two questions on disjoint samples. Share all underlying
    # draws between agreement types.
    for (t,d),s in zip(cols,np.array_split(rng.permutation(len(x)),len(cols))):
        y=u[s,:,d,t].astype(float)/grid[t]
        assert np.abs(y).max()<=1.
        z=x[s]
        k=np.arange(len(s))
        pick=rng.integers(0,2,len(s))
        f=z[k,pick]
        val=y[k,pick]
        a=z[:,0]-z[:,1]
        delta=y[:,0]-y[:,1]
        b=z.mean(1)
        b=b-b.mean(0)
        flag=rng.uniform(-1,1,len(s))
        # The analyst gets one answer only. The actual quoted outside
        # option is discarded after the decision. Ties use fair coins.
        pref=toss(delta,rng)
        p=toss(val-flag,rng)
        one=toss(val,rng)
        miss=rng.choice([-1.,1.],size=len(k))
        # RMS relative scaling can be learned from scores but not choices.
        # No such adjustment on any fit here.
        g=a.T@a
        hs['choice'].append(lin(g,a.T@pref))
        hs['gap'].append(lin(g,a.T@delta))
        r=attach(f,np.stack([one,p,val,miss],1))
        for col,label in enumerate(('zero','vary','level','uninformed')):
            hs[label].append(r[:,col])
        hs['both'].append(lin(g+b.T@b,a.T@delta+b.T@y.mean(1)))
        first=k%2==0
        # Half the sample gives a sign of the gap, the rest a single
        # absolute comparison. Change units only through the label bound.
        ff=f[~first]
        ff=ff-ff.mean(0)
        af=a[first]
        hs['blend'].append(lin(af.T@af+ff.T@ff,af.T@pref[first]+ff.T@p[~first]))
        # Supply zero midpoint even though it was never elicited.
        hs['forced'].append(lin(g+b.T@b,a.T@pref))
    return {NAMES[key]+'_'+label:np.stack(hs[label],1) for label in METHODS}


def instruction(folder,n,i,j):
    with np.load(folder/('a.npz' if j==0 else 'b.npz')) as f:
        x=f['features'].astype(float)
        sd=x.std((0,1)).clip(.1)
        x/=sd
        v=f['v']
    grid=dict(zip(JOBS,scale(n)[::2]))
    out={}
    for key in range(len(TOPICS)):
        k=train(n,i,j,key,x,v,grid)
        out.update({h:m/sd[:,None] for h,m in k.items()})
    return out


def pupil(s,y,count):
    # Same square-loss rule for absolute, signed utility on each move.
    a=s[:count].reshape(2*count,-1)
    z=y[:count].reshape(2*count,-1)
    centre=a.mean(0)
    b=a-centre
    g=b.T@b
    w=np.linalg.solve(g+max(1.e-9,.15*np.trace(g)/len(g))*np.eye(len(g)),b.T@(z-z.mean(0)))
    return (s-centre)@w+z.mean(0)


def score(a,y):
    # Keep ties reproducible by breaking to the first. All decisions are
    # on real offers. A position enters each comparison at most once.
    n=len(y)
    assert len(y)==len(a) and n%2==0
    ix=np.arange(n)[:,None]
    k=np.arange(T)[None]
    actions=np.argmax(a,axis=1)
    which=y[ix,actions,k]
    both=np.max(y,axis=1)
    price=np.max(a,axis=1)
    take=price>=0.
    # Different seats or no transaction, with the selected player to move.
    first=price[::2]>=price[1::2]
    high=np.where(first,which[::2],which[1::2])
    later=np.where(first,both[::2],both[1::2])
    move=which.mean(0)
    return np.stack([move,high.mean(0),later.mean(0),
                     (take*which).mean(0),(take*both).mean(0)]),actions,take


def test(work,n,i):
    folder=path(work,n,i)
    weights=[instruction(folder,n,i,j) for j in (0,1)]
    with np.load(folder/'users.npz') as f:
        x=f['features'].astype(float)
        y=f['v'][:,:,3:5,JOBS].astype(float).transpose(0,1,3,2).reshape(len(x),2,T)
        y/=scale(n)
    assert abs(y).max()<=1.
    base=np.diag(1/x[:TRAIN[0]].std((0,1)).clip(.1))
    for h in weights:
        h['tactical']=base[:,-10:]
        h['raw']=base
    out=[]
    for p in POLICIES:
        data=[x@h[p] for h in weights]
        values=[]
        for nobs in TRAIN:
            forecast=[pupil(s,y,nobs) for s in data]
            group=[]
            for part in [slice(START,RIVAL),slice(RIVAL,None)]:
                z=y[part]
                (q,r,s),(a,b,c)=[score(f[part],z) for f in forecast]
                u,v=[w[part] for w in data]
                group.append((np.stack([q,a]),np.array([cka(u[:,0],v[:,0]),
                     cka(u[:,0]-u[:,1],v[:,0]-v[:,1]),(r==b).mean(),(s==c).mean()])))
            values.append(group)
        out.append(values)
    return [np.array([[[pair[k] for pair in parts] for parts in arms]
                        for arms in out]) for k in (0,1)]


def run(work,n,i):
    d=work/'outside'/str(n)
    d.mkdir(exist_ok=True,parents=True)
    dest=d/f'{i}.npz'
    if dest.exists():
        return
    start=time.perf_counter()
    s,h=test(work,n,i)
    with open(dest.with_suffix('.part'),'wb') as f:
        np.savez_compressed(f,points=s,fits=h,policies=POLICIES)
    dest.with_suffix('.part').replace(dest)
    print(n,i,round(time.perf_counter()-start,2),flush=True)


if __name__=='__main__':
    for u in map(int,sys.argv[2:]):
        run(Path(sys.argv[1]),8+4*(u//1000),u%1000)
