"""A scalar valuation of distributions or a scalar valuation of an exchange.
Anonymous individual settlement reports. Client identity never an input.
"""
from pathlib import Path
import sys
import numpy as np
from offers import prior
from syllabus import MAIN,B,F,N,R
from senate import grid

CASES=['8B','8R','12B','12R','wide','tight']
FORMS=['difference','exchange','unit']
TARGETS=['absolute','square','one']
CONTROL=[0,1,2]
FEE=.003


def example_worlds(count,seed):
    """Same ordinal profile for two strengths. Also use C005 measured means."""
    panels=prior()
    out=[]
    for page in panels:
        for voters in [[B,F,N],[R,F,N]]:
            out.append(np.broadcast_to(page[voters],(count,3,3)))
    rng=np.random.default_rng([6829,seed])
    x=rng.uniform(.57,.79,count)
    z=rng.uniform(.58,.76,count)
    y=rng.uniform(.08,.30,count)
    xlow=(1.-z)*rng.uniform(.32,.73,count)
    strength=rng.uniform([.11,.14,.07],[.24,.31,.15],(count,3))
    for a in (x,xlow):
        v=np.zeros((count,3,3))
        v[:,0,1]=a;v[:,0,2]=1.
        v[:,1,0]=y;v[:,1,2]=1.
        v[:,2,0]=1.;v[:,2,1]=z
        out.append(v*strength[...,None])
    return np.stack(out,axis=1)


def sample(count,n,seed):
    g=np.random.default_rng([8394,seed])
    pairs=g.dirichlet(np.ones(3),size=(count,n,2))
    # Scenario endpoints. Direction runs from the second to the first.
    a,b=pairs[:,:,0],pairs[:,:,1]
    d=a-b
    idx=g.integers(0,3,size=(count,n))
    return a,b,idx


def design(a,b,form):
    change=a-b
    h=.5*abs(change).sum(-1)
    if form=='difference':
        x,y,f=a-1/3,b-1/3,np.ones_like(h)
    elif form=='exchange':
        x,y,f=change/2,-change/2,np.ones_like(h)
    elif form=='unit':
        q=change/np.maximum(1.e-12,2*h)[...,None]
        x,y,f=q,-q,h
    else:
        raise KeyError(form)
    # Same linear function for all three interfaces.
    return np.stack([x,y],axis=-2)*3.,f


def inquiries():
    # Empirical decisions across common fixed allocations (grid).
    # Every pair enters once, avoiding any tie-breaking leakage.
    offers=grid(6)
    i,j=np.triu_indices(len(offers),k=1)
    a,b=offers[i],offers[j]
    # Half-circle of centered changes. Odd reflection supplies the rest.
    t=(np.arange(96)+.354)*np.pi/96.
    direction=np.cos(t[:,None]+2*np.pi*np.arange(3)/3.)
    unit=direction/np.max(abs(direction),axis=-1,keepdims=True)
    x=1/3+.25*unit
    y=1/3-.25*unit
    # New generalization pairs, shifted by a shared endowment.
    ra,rb,_=sample(1,384,661)
    ra,rb=ra[0],rb[0]
    bank=np.roll(ra,1,axis=0)
    exchange=np.array([[0,1.,0],[0,.5,.5],[.5,0,.5]])
    duties=dict(grid=(a,b),ring=(x,y),test=(ra,rb),
            shift=(.5*(ra+bank),.5*(rb+bank)),
            other=(.5*(ra+1/3),.5*(rb+1/3)),
            cycle=(exchange,np.roll(exchange,1,axis=0)))
    spans={};pos=0
    for k,(u,v) in duties.items():
        spans[k]=slice(pos,pos+len(u))
        pos+=len(u)
    return (np.concatenate([z[0] for z in duties.values()]),
            np.concatenate([z[1] for z in duties.values()]),spans)
