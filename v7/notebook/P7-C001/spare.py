"""Learn the value of a backup and test on every local panel."""
from pathlib import Path
import sys
import numpy as np
from dispatcher import net,save

CASES=(("raw",4),("cue",4),("blind",4),("raw",2))
STEPS=(0,5,20,50,100,200,400,800,1200,1600,2400)
WIDTHS=(0,4,64)
SEEDS=range(901,965)
PRICES=(.05,.20,.30,.40,.55)
MIX=(0.,.25,.5,.75,1.)


def truth(d,x):
    return np.prod(x[...,:d],axis=-1)


def stream(seed,agent,case,d,last=max(STEPS)):
    rng=np.random.default_rng([113129,seed,agent])
    x=2*rng.integers(2,size=(last,128,12),dtype=np.int8)-1
    z=truth(d,x)
    if case!="blind":x[...,4]=z*np.where(rng.random(z.shape)<.85,1,-1)
    if case=="cue":x[...,11]=z
    return x,(z+1)/2


def panels(case,d):
    x=(2*((np.arange(4096)[:,None]>>np.arange(12))&1)-1).astype(np.int8)
    z=truth(d,x)
    weight=np.ones(len(z)) if case=="blind" else np.where(x[:,4]==z,1.7,.30)
    if case=="cue":x[:,11]=z
    return x,(z+1)/2,weight/weight.sum()


def path(work,seed,agent,case,d,w):
    return work/"backup"/f"{seed}_{agent}_{case}_{d}_{w}.npy"


def fit(work,seed,agent,case,d,w):
    import torch
    torch.set_num_threads(1)
    p=path(work,seed,agent,case,d,w)
    if p.exists():return
    p.parent.mkdir(exist_ok=True,parents=True)
    torch.manual_seed(18369923*seed+111*agent+w)
    model=net(torch,w,12)
    opt=torch.optim.Adam(model.parameters(),lr=.003)
    x,y=stream(seed,agent,case,d)
    x=torch.tensor(x,dtype=torch.float32)
    y=torch.tensor(y,dtype=torch.float32)
    grid=torch.tensor(panels(case,d)[0],dtype=torch.float32)
    scores=[]
    for j in range(max(STEPS)+1):
        if j in STEPS:
            with torch.no_grad():
                scores.append(model(grid).ravel().numpy().copy())
        if j==max(STEPS):break
        loss=(model(x[j]).ravel()-y[j]).square().mean()
        opt.zero_grad()
        loss.backward()
        opt.step()
    assert np.isfinite(scores).all()
    np.save(p,np.array(scores))


def train(work,start,end,case):
    for seed in range(start,end):
        for a in range(2):
            kind,d=CASES[case]
            for w in WIDTHS:
                fit(work,seed,a,kind,d,w)


def load(work,kind,d,w):
    return np.stack([[np.load(path(work,s,a,kind,d,w)) for a in range(2)]
                      for s in SEEDS]).astype(float).clip(0,1)


if __name__=="__main__":
    train(Path(sys.argv[1]),*map(int,sys.argv[2:]))
