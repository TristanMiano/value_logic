"""Finite contract lotteries from the Delta environment. No launch of fresh cohorts here."""
import sys
import time
from pathlib import Path
import numpy as np
from numba import njit, prange

HERE=Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from families import (SIZE, DAY, F, judge, play, grade, founders, offers,
                      prices, proposals, succeeded)

LEVELS=(4,32,128)
KINDS=('adjust','peer')


@njit(cache=True)
def deal(key, slot, pop):
    seed=80310000+key*256+slot
    np.random.seed(seed)
    j=(slot+1+np.random.randint(len(pop)-1))%len(pop)
    base=pop[slot,0]
    versions=proposals(base,base,base,False,pop[j,0],True,1.)
    return versions,j


@njit(cache=True)
def probes(c):
    # Four available transitions on an unrepaired route. Equal success odds.
    y=np.zeros(F)
    y[11]=1.
    y[8]=1.
    v=np.empty(4)
    y[0]=.90
    v[0]=judge(c,y)
    y[0]=-.30
    y[3]=.62
    v[3]=judge(c,y)
    y[0]=-.10
    y[3]=0.
    y[4]=1.
    fail=judge(c,y)
    for j in (1,2):
        y[j]=2.6
        v[j]=.5*(judge(c,y)+fail)
        y[j]=0.
    return v


@njit(cache=True)
def catalog(key, slot, pop, validation=False):
    # Return all 3 crew options. Baseline, adjustment, neighbour.
    choices,donor=deal(key,slot,pop)
    office=pop[slot,1]
    bids=np.empty((3,4))
    for k in range(3):
        bids[k]=probes(choices[k])
    np.random.seed((86910000 if validation else 83610000)+key*256+slot)
    st=np.full(2,3.)
    val=np.zeros((3,8,2,2))
    out=np.zeros((3,3,8,2,2))
    n = 8192 if validation else 128
    for ix in range(n):
        # One shared weather and job ticket across all eight conditions.
        u=np.random.random(4)
        day=np.random.random((DAY,9))
        offers(day)
        for k in range(4):
            pa=.75 if k>=2 else .25
            pb=.75 if k%2 else .25
            wa=succeeded(succeeded(0.,pa,u[0]),pa,u[1])
            wb=succeeded(succeeded(0.,pb,u[2]),pb,u[3])
            for j in range(3):
                for see in range(2):
                    job=play(choices[j],day,wa,wb,pa,pb,0.,0.,5 if see else 0)
                    for flip in range(2):
                        va,vb=prices(flip==0,st)
                        job[0]=job[4]+va*job[1]+vb*job[2]+1.10*job[8]
                        m=k+4*flip
                        val[j,m,see,0]+=job[0]
                        val[j,m,see,1]+=10.*grade(office,job,va,vb,0.)
        if ix==3:
            out[0]=val/4
        if ix==31:
            out[1]=val/32
    out[2]=val/n
    return out,bids


@njit(cache=True, parallel=True)
def bank(keys, pops):
    val=np.empty((len(keys),64,3,3,8,2,2))
    bids=np.empty((len(keys),64,3,4))
    for t in prange(len(keys)*64):
        i=t//64
        j=t%64
        val[i,j],bids[i,j]=catalog(keys[i],j,pops[i])
    return val,bids


def decision(z, f, t):
    # z ends in (two crew rules, eight roles, two levels of executive knowledge).
    a,b=z[...,0,:,:],z[...,1,:,:]
    a0,b0=a[...,0],b[...,0]
    x,y=a.max(-1),b.max(-1)
    gap=x-y
    va=np.maximum(x,y-f).mean(-1)
    vb=np.maximum(x-f,y).mean(-1)
    future=vb-va
    info=(y-b0).mean(-1)
    retake=(x+f-y).clip(min=0).mean(-1)
    positive=(gap-f).clip(min=0).mean(-1)
    static=b0.mean(-1)-f-np.maximum(a0.mean(-1),va-t)
    flex=np.maximum(x+va[...,None],y+vb[...,None]-f).mean(-1)-t
    first=b0.mean(-1)-f+vb-np.maximum(a0.mean(-1)+va,flex)
    assert np.max(np.abs((va-b0.mean(-1)+f)-(info+retake)))<1.e-10
    assert np.max(np.abs(future-(f-retake+positive)))<1.e-10
    assert np.all(first[static>1.e-9]>0)
    return dict(gift=static, first=first, shed=gap-f, fact=info,
                routing=retake, option=future, price=va-b0.mean(-1)+f,
                role_take=y-x-f)


def samples(keys,pops,target):
    st=time.monotonic()
    z,v=bank(np.array(keys),pops)
    np.savez(target,keys=keys,val=z,bids=v)
    print(target.name,time.monotonic()-st,flush=True)
    return z,v


def pilots(src, dest, names):
    start=np.arange(401,417)
    for name in names:
        if name=='initial':
            x=np.stack([founders(8800000+k,64)[0] for k in start])
        else:
            with np.load(src/(name+'.npz')) as f:
                assert np.array_equal(f['keys'][:16],start)
                x=f['cov'][:16]
        samples(start,x,dest/(name+'.npz'))


if __name__=='__main__':
    pilots(Path(sys.argv[1]),Path(sys.argv[2]),['initial','flex','joint','heir'])
