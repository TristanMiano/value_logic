"""Replicate panel.neural with snapshots and independent extensions to training."""
import os
from pathlib import Path
import sys
import numpy as np
import torch
from panel import game,split,stream,neural,TEACH,M

UPDATES=[0,25,100,400,1600]
WIDTHS=[8,32,96]
MAC_TARGET=100


def mac(g,width):
    return width*(g.raw.shape[1]+2*width+g.na)


def matched(g,width):
    return int(np.rint(MAC_TARGET*mac(g,32)/mac(g,width)))


def schedule(g,width):
    return sorted(set([matched(g,width),*UPDATES]))


def trace(g,seed,fit,target,width,checks,features=None):
    features=g.raw if features is None else features
    x=torch.tensor(features,dtype=torch.float32)
    mask=g.legal/g.num[:,None]
    denom=torch.tensor(mask,dtype=torch.float32)
    y=g.scatter(target)
    dims=[x.shape[1],width,width,width,g.na]
    ids,theta=[],[]
    n=target.shape[1]
    for j in range(n):
        gen=stream(g.name,seed,1,j)
        start=gen.choice(fit,(400,96))
        extra=stream(g.name,seed,223,j).choice(fit,(max(checks[-1]-400,0),96))
        ids.append(np.vstack([start,extra])[:checks[-1]])
        values=[]
        for f,k in zip(dims,dims[1:]):
            a=gen.uniform(-f**-.5,f**-.5,size=(f+1,k))
            values.extend([a[:-1],a[-1:]])
        theta.append(values)
    params=[torch.nn.Parameter(torch.tensor(np.stack(a),dtype=torch.float32))
            for a in zip(*theta)]
    batches=torch.tensor(np.stack(ids,axis=1),dtype=torch.long)
    avg=(mask[fit,:,None]*y[fit]).sum(1).mean(0)
    sd=np.sqrt((mask[fit,:,None]*(y[fit]-avg)**2).sum(1).mean(0)).clip(.05)
    labels=torch.tensor(((y-avg)/sd).transpose(2,0,1).copy(),dtype=torch.float32)
    ar=torch.arange(n)[:,None]

    def forward(z):
        for layer,(a,b) in enumerate(zip(params[::2],params[1::2])):
            z=torch.bmm(z,a)+b
            if layer<3:
                z=torch.relu(z)
        return z

    optim=torch.optim.Adam(params,lr=.003,fused=True)

    def score():
        with torch.no_grad():
            q=forward(x.expand(n,-1,-1))
        return q.numpy().transpose(1,2,0)[g.legal]*sd+avg

    if 0 in checks:
        yield 0,score()
    for t,batch in enumerate(batches,1):
        actual=forward(x[batch])
        loss=((actual-labels[ar,batch]).square()*denom[batch]).sum()/96
        optim.zero_grad(set_to_none=True)
        loss.backward()
        optim.step()
        if t in checks:
            yield t,score()


def path(dest,name,width,mode,seed):
    return dest/f"{name}_{width}_{mode}"/f"n{seed}.npz"


def factors(z):
    # col 2j = common, 2j+1 = half spread
    a,b=z[:,0::2],z[:,1::2]
    return np.stack([.5*(a-b),.5*(a+b)],axis=-1).reshape(z.shape)


def write(dest,name,width,mode,first,count):
    g,prize,u,z=game(name)
    y=dict(original=z,parts=factors(z))[mode]
    steps=schedule(g,width)
    for seed in range(first,first+count):
        f=path(dest,name,width,mode,seed)
        if f.exists():
            continue
        fit=split(g,seed)[0]
        out=dict(trace(g,seed,fit,y,width,steps))
        if mode=="original" and seed in (1,101):
            check=neural(g,seed,fit,z,width,400)[0]
            np.testing.assert_allclose(check,out[400],rtol=1e-7,atol=1e-8)
        f.parent.mkdir(parents=True,exist_ok=True)
        tmp=f.with_suffix(".new.npz")
        np.savez(tmp,**{"s"+str(k):v for k,v in out.items()},steps=steps,name=name,
                 width=width,seed=seed,mode=mode)
        os.replace(tmp,f)
        print(name,width,mode,seed,flush=True)


def snapshots(dest,name,width,mode,seed):
    with np.load(path(dest,name,width,mode,seed)) as d:
        assert d["name"]==name and d["width"]==width and d["mode"]==mode and d["seed"]==seed
        for t in d["steps"]:
            yield int(t),d["s"+str(t)]


if __name__=="__main__":
    write(Path(sys.argv[1]),sys.argv[2],int(sys.argv[3]),sys.argv[4],*map(int,sys.argv[5:]))
