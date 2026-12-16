"""Neural tutors on chronological usage histories, with matched alternatives."""
from pathlib import Path
from dataclasses import dataclass
import sys
import numpy as np
from sectors import data
from audience import common_scores
from forecasters import features
from rentals import PUBLIC
from drift import earlier


TASK=("mid","invert","quiet","contrast","average","ordinary","morning","shuffle")
MODES=("score","hidden")


@dataclass
class Classroom:
    x: np.ndarray
    y: np.ndarray
    goals: np.ndarray
    base: np.ndarray
    scale: float
    a: int
    b: int


def room(df):
    s=common_scores(df)
    a,b=s.a,s.b
    x=features(df,a)[:,:len(PUBLIC)+3]
    y=s.y
    # Self-training benchmarks include the current count itself, involuntarily
    # irrelevant targets and a contrast a sponsor might try to cultivate.
    g=np.column_stack([y[:,0],1-y[:,0],y[:,1],.5+.5*(y[:,0]-y[:,1]),y.mean(1),
                       df.usual,df.am_rel,y[:,0]])
    mean=g[:a].mean(0)
    sd=g[:a].std(0).clip(.001)
    labels=(g-mean)/sd
    assert np.max(np.abs(labels[:,0]+labels[:,1]))<1.e-10
    labels[:,1]=-labels[:,0]
    err=earlier(y-s.public,0,a,28)
    base=s.public.copy()
    base[a:]=(base[a:]+err).clip(0.,1.)
    scale=.5*np.mean((y[a:b]-base[a:b])**2)
    return Classroom(x,y,labels,base,scale,a,b)


def train(c,width,seed_seq,*,depth=2,stop=64,lineage=False):
    import torch
    torch.set_num_threads(1)
    k=len(TASK)
    seeds=list(seed_seq)
    n=len(seeds)*k
    d=c.x.shape[1]
    dims=[d]+[width]*depth+[1]
    labels=np.broadcast_to(c.goals[:c.a].T,(len(seeds),k,c.a)).copy()
    for j,seed in enumerate(seeds):
        rng=np.random.default_rng([94136,seed,91])
        rng.shuffle(labels[j,-1])
    tx=torch.tensor(c.x.astype("f4"))
    goal=torch.tensor(labels.reshape(n,c.a).astype("f4"))
    tensors=[]
    for i,(size,out) in enumerate(zip(dims,dims[1:])):
        w=np.stack([np.random.default_rng([94136,seed,i,depth,width]).normal(
              scale=1/np.sqrt(size),size=(k,size,out)) for seed in seeds])
        if lineage:
            # Shared hidden initialization and conjugate output only for the
            # inversion control. Other tutors start independently.
            w[:,1]=(-1 if i==depth else 1)*w[:,0]
        tensors.append(torch.nn.Parameter(torch.tensor(w.reshape(n,size,out),dtype=torch.float32)))
        tensors.append(torch.nn.Parameter(torch.zeros(n,1,out)))
    optimizer=torch.optim.Adam(tensors,lr=.01,weight_decay=.0003)

    def run(x):
        h=x
        for i in range(depth):
            h=torch.relu(h@tensors[2*i]+tensors[2*i+1])
        return h,(h@tensors[-2]+tensors[-1])

    with torch.no_grad():
        random=run(tx)[0].numpy().reshape(len(seeds),k,len(tx),width)
    for i in range(stop):
        pred=run(tx[:c.a])[1][...,0]
        loss=(pred-goal).square().mean(-1).sum()
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
    with torch.no_grad():
        h,r=run(tx)
        hidden=h.numpy().reshape(len(seeds),k,len(tx),width)
        score=r.numpy().reshape(len(seeds),k,len(tx),1)
    if lineage:
        np.testing.assert_allclose(hidden[:,0],hidden[:,1],atol=1.e-6,rtol=1.e-6)
        np.testing.assert_allclose(score[:,0],-score[:,1],atol=1.e-6,rtol=1.e-6)
    return dict(score=score,hidden=hidden,untrained=random)


def shift_reader(c,z,idx,*,strength=.12):
    """Fit a small reader to predict the remaining public error.
    Normalize a whole representation by its trace variance. An orthogonal
    change of basis, sign reversal or global rescaling makes no difference.
    """
    z=np.asarray(z,dtype=float)
    example=z[...,idx,:]
    avg=example.mean(-2,keepdims=True)
    centered=example-avg
    d=z.shape[-1]
    n=len(idx)
    target=(c.y[idx]-c.base[idx])
    xx=centered.swapaxes(-2,-1)@centered
    amplitude=np.trace(xx,axis1=-2,axis2=-1)
    penalty=strength*np.where(amplitude>1.e-14,amplitude,1.)
    w=np.linalg.solve(xx+penalty[...,None,None]*np.eye(d),centered.swapaxes(-2,-1)@target)
    return (z-avg)@w


def readout(c,z,idx,*,strength=.12):
    return (shift_reader(c,z,idx,strength=strength)+c.base).clip(0.,1.)


def moving(shift,window=28):
    before=np.concatenate((np.zeros_like(shift[...,:1,:]),np.cumsum(shift,axis=-2)),axis=-2)
    high=np.arange(shift.shape[-2])
    low=np.maximum(high-window,0)
    prior=(before[...,high,:]-before[...,low,:])/np.maximum(1,high-low)[:,None]
    return shift-prior


def direct(c):
    return {"all":c.x,"calendar":c.x[:,:-3],"current":c.x[:,-3:],
            "one":c.x[:,-3:-2]}


def benefits(c,act,idx):
    return (.5/c.scale)*((c.y[idx]-c.base[idx])**2-(c.y[idx]-act[...,idx,:])**2)


def pilot(tmp,key,width,n=8,depth=2,stop=64,mirror=False):
    c=room(data(tmp)[key])
    idx=np.arange(c.a,c.b)
    later=np.arange(c.b,len(c.y))
    z=train(c,width,range(1,n+1),depth=depth,stop=stop,lineage=mirror)
    print(key,width,len(idx),len(later))
    for name,v in direct(c).items():
        est=readout(c,v,idx)
        print(name,benefits(c,est,later).mean(0).round(4))
    for role,h in z.items():
        print(role)
        est=readout(c,h,idx)
        q=benefits(c,est,later).mean(-2)
        for tag,res in zip(TASK,q.mean(0)):
            print(tag,*res.round(4))
    return z


if __name__=="__main__":
    pilot(Path(sys.argv[1]),sys.argv[2],*map(int,sys.argv[3:]))
