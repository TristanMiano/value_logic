"""Can competition discover what matters outside the area that earns points?"""
from pathlib import Path
import sys,time
import numpy as np
from numba import njit
from legacy import sample
from disc import setup,place,candidates,capture
from motifs import orbits

N=8
F=10
W=10
SIDE=100
START=6
NAMES=('point','shoulder','elbow','middle','diagonal','near','side','hinge','inner','heart')
LENS=np.array([4,8,8,8,4,8,8,4,8,4])
STAKES=('inside','frame','core','center','inner_majority','discs','rim','old','neighbor')


@njit(cache=True)
def court(h):
    # Remove the first h outer diagonals. Keep the whole interior available.
    assert h==0 or h==1 or h==2
    b,dirs=setup(N)
    labels=np.full(SIDE,-1,np.int16)
    for i in range(N):
        x=min(i,N-1-i)
        for j in range(N):
            y=min(j,N-1-j)
            r=min(x,y)
            g=max(x,y)
            k=r*(9-r)//2+g-r
            loc=10*(i+1)+j+1
            if r+g<h:
                b[loc]=2
            else:
                labels[loc]=k
    return b,dirs,labels


@njit(cache=True)
def tally(b,k,ledger):
    ledger[:]=0
    for j in range(11,89):
        if k[j]>=0 and b[j]!=2:
            ledger[k[j]]+=b[j]


@njit(cache=True)
def value(v,t):
    if t==0:
        return v[4:].sum()/36.
    if t==1:
        return (v[4]+v[5]+v[6])/20.
    if t==2:
        return (v[7]+v[8]+v[9])/16.
    if t==3:
        return v[9]/4.
    if t==4:
        return float(np.sign(v[4:].sum()))
    if t==5:
        return v.sum()/64.
    if t==6:
        return v[:4].sum()/28.
    if t==7:
        return v[0]/4.
    if t==8:
        return v[1]/8.
    assert False
    return 0.


@njit(cache=True)
def shuffle(x):
    # integer mixing for open seeds and independent tie/noise across plies
    x=(x^(x>>16))*0x45d9f3b & 0xffffffff
    x=(x^(x>>16))*0x45d9f3b & 0xffffffff
    return (x^(x>>16)) & 0xffffffff


@njit(cache=True)
def delta(b,dirs,p,idx,w,orbit):
    # Local reward for a change in possession. Physical sign is always the mover's.
    q=w[orbit[idx]]
    for d in dirs:
        if b[idx+d]!=-p:
            continue
        u=idx+d
        z=0.
        while b[u]==-p:
            z+=w[orbit[u]]
            u+=d
        if b[u]==p:
            q+=2.*z
    return q


@njit(cache=True)
def respond(b,dirs,moves,p,w,k,seed,noise,orientation=1.):
    m=candidates(b,p,dirs,moves)
    if m==0:
        return -1
    if m==1:
        return moves[0]
    if shuffle(seed+223123)<noise*4294967296.:
        return moves[shuffle(seed+103013)%m]
    start=shuffle(seed+2099)%m
    best=-1.e30
    loc=-1
    for j in range(m):
        idx=moves[(start+j)%m]
        z=orientation*delta(b,dirs,p,idx,w,k)
        if z>best+1.e-10:
            loc=idx
            best=z
    return loc


@njit(cache=True)
def simulate(h,seed,side,w,v,noise,n2,s=1.,t=1.,first=START,gate=1.):
    b,dirs,k=court(h)
    moves=np.empty(N*N,np.int32)
    passes=ply=0
    p=1
    while passes<2:
        code=seed+191*ply+39107*passes+33*p
        if p==side:
            act=respond(b,dirs,moves,p,w,k,code,1. if ply<first else noise,s)
        else:
            act=respond(b,dirs,moves,p,v,k,code,1. if ply<first else n2,t)
        if act<0:
            passes+=1
        else:
            place(b,act,p,dirs)
            if gate!=1. and k[act]==h:
                # The ledger paid for taking the square. Before the next move
                # its occupant becomes a permanent closing bracket or a wall.
                if gate<0.:
                    b[act]=2
                elif shuffle(seed+73857*act+198327771)>=gate*4294967296.:
                    b[act]=-p
            ply+=1
            passes=0
        p=-p
    qty=np.zeros(F,np.int16)
    tally(b,k,qty)
    if side==-1:
        qty*=-1
    return qty


@njit(cache=True)
def bench(h,m,p,seed):
    val=0.
    for i in range(m):
        a=p[i%len(p)]
        b=p[(i+1)%len(p)]
        y=simulate(h,seed+1000349*i,1-2*(i%2),a,b,.08,.08)
        val+=value(y,0)
    return val


if __name__=='__main__':
    rng=np.random.default_rng(99142)
    p=rng.normal(size=(32,F))
    for h in range(3):
        for n in (16,10000):
            t=time.perf_counter()
            print(h,n,bench(h,n,p,49314),round(time.perf_counter()-t,3),flush=True)
