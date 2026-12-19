"""An initiative releases a cascade of additional repair work.
All sectors measure only their own current outstanding demands. Independent
sampling of the cascade separates what is learned from what is regulated.
"""
import numpy as np
from numba import njit
from support import table,grade,meanrow

D=3
CAP=9
MODES=['momental','effort','flow','retro','factual','voiced','last','rand']
GAMMA=.68


def route(n,seed):
    g=np.random.default_rng([5520,seed])
    p=g.uniform(.66,.95,(n,D))
    # Strengths vary independently. One direction of advance per episode.
    direction=g.choice([-1,1],size=(n,1))
    perm=(np.arange(D)[None,:]+direction)%D
    q=np.zeros((n,D,D))
    r,c=np.indices(p.shape)
    q[r,c,perm]=p
    q[r,c,(2*c-perm)%D]=1.-p
    return q


def effects(p,gamma=GAMMA,h=CAP):
    z=np.broadcast_to(np.eye(D),p.shape)
    for k in range(1,h):z=np.eye(D)+gamma*p@z
    return z


def tracks(n,seed):
    g=np.random.default_rng([seed,838])
    f=route(n,seed)
    # All input laws lie inside the capacity region with slack in
    # expectation at the stated fractional target.
    action=g.dirichlet(np.full(D,1.8),size=n)
    demand=(action[:,None,:]@effects(f))[:,0]
    return f,action,demand


def encounter(n,seed,t=1024,load=.86):
    p,act,base=tracks(n,seed)
    g=np.random.default_rng([seed,4387,t])
    arrive=g.poisson(load*base[:,None,:],size=(n,t,D)).astype(float)
    count=np.minimum(CAP,g.geometric(1-GAMMA,(n,t))).astype(np.int64)
    chance=g.uniform(size=(n,t,CAP-1))
    starts=g.integers(0,D,(n,t))
    return p,arrive,count,chance,starts


@njit(cache=True)
def path(pos,limit,samples,rows,hist,tally):
    tally[:]=0.
    tally[pos]+=1
    for k in range(limit-1):
        x=samples[k]
        dest=0
        while dest<D-1 and x>rows[pos,dest]:
            x-=rows[pos,dest]
            dest+=1
        hist[pos,dest]+=1.
        tally[dest]+=1.
        pos=dest


@njit(cache=True)
def cascade(hist,discount,cap,effect):
    matrix=np.empty_like(hist)
    old=np.eye(D)
    for i in range(D):
        for j in range(D):
            matrix[i,j]=hist[i,j]*discount/hist[i].sum()
    for k in range(cap-1):
        for i in range(D):
            for j in range(D):
                effect[i,j]=1. if i==j else 0.
                for r in range(D):
                    effect[i,j]+=matrix[i,r]*old[r,j]
        old[:]=effect[:]


@njit(cache=True)
def sample_path(p,arrive,count,chance,starts,mode,eta=.68,cap=CAP):
    t=len(count)
    q=np.zeros(D)
    y=np.empty(D)
    h=np.ones((D,D))/3
    f=np.eye(D)
    out=np.zeros((t,D))
    price=np.empty((t,D))
    history=np.empty((t,D))
    for s in range(t):
        if mode==0:f[:]=np.eye(D)
        elif mode==1:cascade(p,eta,cap,f)
        elif mode in (2,3):cascade(h,eta,cap,f)
        elif mode==4:cascade(p.T,eta,cap,f)
        cost=f@q
        if mode==3:cost=f.T@q
        pick=int(cost.argmax()) if mode!=5 else starts[s]
        price[s]=cost
        history[s]=q
        path(pick,count[s],chance[s],p,h,y)
        q=np.maximum(q-y,0.)+arrive[s]
        out[s]=q
    return out,price,history,h,f
