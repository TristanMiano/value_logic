"""P7-C010. An old score can give a new price to the power to decide."""
import sys
from pathlib import Path
import numpy as np
from base import random,check_finite
from mlp import ten,torch,pack,init,run,forward,DEVICE

N=8
SIZE=2**N
BATCH=128
WARM=128
AGES=(0,32,128,512,1024)
T=.60
C=.75
FEE=.20
SYMS=np.array([-1,1])
SIGNS=(2*((np.arange(SIZE)[:,None]>>np.arange(N))&1)-1).astype(np.float32)
LEVELS=(-1.,0.,1.)


def codes(ld,lz):
    # D,Z codes independent over disjoint wires. Their first bits implement
    # the signs by flipping the uncommitted bits as necessary.
    assert 1<=ld<=4 and 1<=lz<=4
    d=SIGNS[:,:ld].prod(-1)
    z=SIGNS[:,4:4+lz].prod(-1)
    ordered=np.stack([np.flatnonzero((d==i)&(z==j)) for i in SYMS for j in SYMS])
    return d,z,ordered


def sample(key,s,stop):
    g=random(int(key),19)
    shape=(WARM+stop,BATCH)
    def event(prob):
        return np.where(g.random(shape,dtype='f')<prob,1,-1).astype('b')
    d=event(.5)
    # Let D act or replace it with an independent mandate.
    x=np.where(event(T)>0,d,event(.5))
    z=x*event(.5+.5*s)
    p=.5+.5*C*x.astype('f')
    p[:WARM]=.5
    w=(event(p)+event(p))//2
    y=event(p)
    ids=g.integers(SIZE,size=shape,dtype=np.int32)
    return d,z,w,y,ids


def examples(keys,ld,lz,s,stop,bonuses=(0.,0.)):
    d,z,w,y,ids=map(np.stack,zip(*(sample(k,s,stop) for k in keys)))
    dd,zz,order=codes(ld,lz)
    ids=ids^(dd[ids]!=d).astype('i')^((zz[ids]!=z).astype('i')<<4)
    assert np.array_equal(dd[ids],d) and np.array_equal(zz[ids],z)
    idx=ids+(w.astype('i')+1)*SIZE
    # A unit fee is a full success. An extra .30 for D=+ instead of D=-
    # shifts a centered sign prediction by .30 D, and similarly for Z.
    gross=y.astype('f')
    for award,attr in zip(bonuses,(d,z)):
        if award:
            gross+=award*attr
    return (torch.as_tensor(idx.transpose(1,0,2).copy(),device=DEVICE),
            ten(gross.transpose(1,0,2).copy()).unsqueeze(-1))


def prices(x,params,layout):
    y=(forward(x,params)[...,0]+1.)*.5
    # Batch, full record, score per circumstance (over randomized codes).
    return y.reshape(len(y),-1,SIZE)[:,:,layout].mean(-1).reshape(len(y),-1,2,2)


def panel(report):
    # One or more forecast signals per agent per D,Z pair, in sign units.
    return np.column_stack([SIGNS,np.full(SIZE,report)])


def forecast(key,tests=(.5,.35,.65),rep=0,n=4096):
    g=random(int(key),21,rep,n)
    return g.binomial(n,np.asarray(tests)[:,None,None],(len(tests),2,2))/n


def testcards(keys,ld,lz,reports,constants=LEVELS):
    layout=codes(ld,lz)[2]
    board=ten(np.vstack([panel(f) for f in constants]))
    if reports is None:
        return board.expand(len(keys),-1,-1),layout
    x=np.broadcast_to(SIGNS,(len(keys),reports.shape[1],SIZE,N))
    lookup=np.argsort(layout.ravel())//(SIZE//4)
    w=2.*reports.reshape(len(keys),-1,4)[:,:,lookup]-1.
    add=ten(np.concatenate([x,w[...,None]],-1)).reshape(len(keys),-1,N+1)
    return torch.cat([board.expand(len(keys),-1,-1),add],1),layout


def train(keys,ld,lz,s,width,ages=AGES,bonuses=(0.,0.),probes=True,save=None):
    original=pack([init(random(int(k),20,width),(N+1,width,width,1)) for k in keys])
    ids,target=examples(keys,ld,lz,s,max(ages),bonuses)
    reports=np.stack([forecast(k) for k in keys]) if probes else None
    grid,layout=testcards(keys,ld,lz,reports)
    xx=ten(np.vstack([panel(w) for w in LEVELS]))
    def batch(i,x,y):
        return x[ids[i-1]],y[i-1]
    def measured(ps):
        return prices(grid,ps,layout).cpu().numpy()
    z=np.stack(run(original,xx,target,[WARM+j for j in ages],batch,measured))
    check_finite(z)
    if save is not None:
        np.savez(save,*(p.detach().cpu().numpy() for p in original),keys=keys)
    return z


def summary(p):
    dx=p[...,1]-p[...,0]
    dd=p[...,1,:]-p[...,0,:]
    a=dx.min(-1)
    b=dd.min(-1)
    return dict(price=dx.mean(-1),power=a,standing=dd.mean(-1),copy=b,
                act=a>FEE,restore=b>FEE,keep=(a>FEE)&(b>FEE),
                joint=np.minimum(a,b),cancel=(a<0.)|(b<0.))


def pilot():
    keys=np.arange(2100,2116)
    for d,z in ((1,1),(4,1),(1,4)):
        for s in ((0.,.6,1.) if d==z else (.6,)):
            for w in (8,64):
                score=train(keys,d,z,s,w)
                v=summary(score[:,:,1])
                alt=summary(score[:,:,3])
                print(d,z,s,w,flush=True)
                print(np.column_stack([v[x].mean(1) for x in
                     ('power','copy','keep')]+[alt['keep'].mean(1),
                     (score[:,:,5]-score[:,:,4]).mean((1,2,3))]).round(3),flush=True)


if __name__=='__main__':
    pilot()
