"""Synthetic operating pressures, practical search and decoding of held-out commercial roles."""
from pathlib import Path
import os,sys,time
import numpy as np
from numba import njit,prange
import numba
import pandas as pd

RATE=np.array([0.,1.,5.,20.])
K=12


def scene(key,k=K,design='mixed'):
    # Different curves, cargo, missions, and goodwill. Costs lie in [0,1].
    rng=np.random.default_rng([key,510901])
    P=rng.uniform(.6,1.4,k)
    P/=P.sum()
    # Ratio factors vary in normalized range up to a factor exp(3).
    z=rng.uniform(-1.5,1.5,k)
    if design=='blur':
        z*=.18
    if design=='sharp':
        z*=2.
    Q=P*np.exp(z)
    Q/=Q.sum()
    # Rho gives F(c)=c+rho*c*(1-c). Independent of class frequencies.
    rho=rng.uniform(-.7,.7,k)
    if design=='flat':
        rho*=0.
    kind=int(rng.integers(3))
    if design=='hostile':
        kind=1
    w=rng.uniform(0.,1.,k)
    if kind==1:
        w=.2*w+.8*(z-z.min())/(z.max()-z.min())
    if kind==2:
        w=.2*w+.8*(z.max()-z)/(z.max()-z.min())
    a=.02+.27*w
    if design=='blank':
        a*=0.
    extra=rng.uniform(.085,.17) if design!='capacity' else .51
    s=min(.92,P@(a+rho*a*(1.-a))+extra)
    return P,Q,rho,a,s,kind


def classroom(keys,k=K,design='mixed'):
    return tuple(np.array(x) for x in zip(*(scene(t,k,design) for t in keys)))


def frequencies(keys,P,Q,N,j=0):
    if N<0:
        return P,Q
    p=P.copy()
    q=Q.copy()
    for i,key in enumerate(keys):
        rng=np.random.default_rng([key,400901,j])
        for r,x in ((p,P),(q,Q)):
            r[i]=(rng.multinomial(N,x[i])+.5)/(N+.5*P.shape[1])
    return p,q


@njit(cache=True)
def target(P,Q,rho,a,s,n,fold=1.):
    # Oracle check only. Never called by the decision learner.
    factor=P/(P+fold*n*Q)
    lo,hi=0.,1./min(factor)
    for j in range(64):
        mid=(lo+hi)/2.
        q=np.minimum(1.,a+mid*factor)
        if np.sum(P*(q+rho*q*(1.-q)))<s:
            lo=mid
        else:
            hi=mid
    return np.minimum(1.,a+hi*factor)


@njit(cache=True)
def receipts(P,Q,rho,a,n,q):
    total=0.
    for j in range(len(q)):
        # Negative cost = net benefit of aid to the current owner.
        x=q[j]
        y=(1.+rho[j])*(x*x*.5-a[j]*x)-rho[j]*(2*x/3.-a[j])*x*x
        total+=(P[j]+n*Q[j])*y
    return total


@njit(cache=True)
def service(P,rho,q):
    v=0.
    for j in range(len(q)):
        v+=P[j]*q[j]*(1.+rho[j]*(1.-q[j]))
    return v


@njit(cache=True)
def quote(P,rho,s,q):
    # Offer the candidate bids shifted by the same cash amount until the target
    # is met. The only feedback used by the proposer is aggregate service.
    lo,hi=-max(q),1.-min(q)
    for j in range(27):
        mid=.5*(lo+hi)
        delivered=0.
        for r in range(len(q)):
            x=min(1.,max(0.,q[r]+mid))
            delivered+=P[r]*x*(1.+rho[r]*(1.-x))
        if delivered<s:
            lo=mid
        else:
            hi=mid
    for j in range(len(q)):
        q[j]=min(1.,max(0.,q[j]+hi))
    return q


@njit(cache=True)
def search(seed,P,Q,rho,a,s,n,stages,attempts,shrink):
    """Blind scalar-feedback rule editing. Target permits have the same service level."""
    np.random.seed(seed)
    k=len(P)
    q=quote(P,rho,s,np.zeros(k))
    loss=receipts(P,Q,rho,a,n,q)
    start=loss
    step=.10
    for level in range(stages):
        for _ in range(attempts):
            child=q.copy()
            m=1+np.random.randint(3)
            for j in range(m):
                index=np.random.randint(k)
                child[index]+=step*np.random.normal()
            child=quote(P,rho,s,child)
            z=receipts(P,Q,rho,a,n,child)
            if z<loss:
                loss=z
                q=child
        step*=shrink
    return q,start-loss


@njit(cache=True,parallel=True)
def learn(keys,P,Q,rho,a,s,ns,stages,attempts,shrink):
    m,k=P.shape
    q=np.empty((m,len(ns),k))
    improvement=np.zeros((m,len(ns)))
    loss=np.zeros((m,len(ns)))
    for i in prange(m):
        for j in range(len(ns)):
            n=ns[j]
            z=target(P[i],Q[i],rho[i],a[i],s[i],n)
            if stages<0:
                q[i,j]=z
            else:
                q[i,j],improvement[i,j]=search(501000000+64*keys[i]+j,P[i],Q[i],rho[i],a[i],
                                              s[i],n,stages,attempts,shrink)
            x=q[i,j]
            loss[i,j]=(receipts(P[i],Q[i],rho[i],a[i],n,x)-receipts(P[i],Q[i],rho[i],a[i],n,z))/(1.+n)
    return q,improvement,loss


def benchmarks(keys,design='mixed',N=-1,stages=10,attempts=66,shrink=.57,fresh=False,k=K,rates=RATE):
    P,Q,rho,a,s,kind=classroom(keys,k,design)
    p,q=frequencies(keys,P,Q,N)
    obs=learn(keys,p,q,rho,a,s,rates,stages,attempts,shrink)
    truth=learn(keys,P,Q,rho,a,s,rates,-1,1,.57)[0]
    if fresh:
        for j in range(1,len(rates)):
            a1,a2=frequencies(keys,P,Q,N,j)
            copy=learn(keys,a1,a2,rho,a,s,rates,stages,attempts,shrink)
            for u,v in zip(obs,copy):
                u[:,j]=v[:,j]
    return P,Q,rho,a,s,kind,p,q,truth,*obs


def match(x,p,q):
    """Chance of identifying the paying visitor in one hidden ordered pair."""
    d=x[:,:,None]-x[:,None,:]
    return np.sum(p[:,:,None]*q[:,None,:]*((d>0)+.5*(d==0)),axis=(1,2))


def conditional(q,prices,payer,stranger):
    # Classification reward of one in a balanced single-vessel task. ties random.
    hit=(q>prices)+.5*(q==prices)
    return .5*(1.+np.sum((payer-stranger)*hit,axis=1))


def oracle_test(keys,**kw):
    numba.set_num_threads(min(10,numba.config.NUMBA_NUM_THREADS))
    t=time.monotonic()
    p,q,r,a,s,k,u,v,z,x,gap,loss=benchmarks(keys,**kw)
    print('seconds',time.monotonic()-t)
    for b in [p/q,u/v,x[:,1],x[:,1]-x[:,0],x[:,2]-x[:,0],x[:,2]-x[:,1],x[:,3]-x[:,0]]:
        print('accuracy',np.round([match(b,p,q)[k==j].mean() for j in range(3)],5))
    print('loss',loss.mean(axis=0),'caps',(z>=1.-1.e-10).sum(),'rmse',np.mean((x-z)**2,axis=(0,2))**.5)


if __name__=='__main__':
    keys=np.arange(96)
    for setting in ({},{'N':128},{'N':512,'fresh':True},{'stages':2}):
        oracle_test(keys,**setting)
