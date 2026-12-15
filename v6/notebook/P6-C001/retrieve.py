"""Recover frozen log evidence by asking the same old fixed-fee question.

The algorithm knows only width, dimension and desired precision.
query receives log likelihoods and returns True if worth checking.
"""
from math import ceil,log,log2,exp
import numpy as np

def read(query,r,L,eps,ref=0):
    assert L>=1 and 0<eps<=.125 and 0<=ref<r
    spill=log(eps/(1000*r))-L
    def single(scale):
        msg=np.full(r,spill)
        msg[ref]=0.
        return query(msg+scale)
    hi=float(L)
    while not single(log(.6)-hi):
        hi+=log(.6)
        assert hi>=-1.e-9
    lo=max(0.,hi-log(2.))
    def local(a,b,moved,pad,steps):
        for _ in range(steps):
            t=(a+b)/2
            if moved(t):
                a=max(a,t-pad)
            else:
                b=min(b,t+pad)
        return (a+b)/2
    out=np.empty(r)
    out[ref]=local(lo,hi,lambda t:single(-log(3.)-t),eps/64,
                   ceil(log2(16./eps)))
    for j in range(r):
        if j==ref:
            continue
        def ask(t):
            msg=np.full(r,spill)
            msg[ref]=-out[ref]
            msg[j]=log(2.)-t
            # Raising this cause now takes checking OUT of the money.
            return not query(msg)
        out[j]=local(0.,float(L),ask,eps/8,ceil(log2(L/eps)))
    return out

def schedule(r,L,eps):
    spill=log(eps/(1000*r))-L
    for i in range(r):
        x=np.full(r,spill)
        x[i]=0.
        for k in range(-1,ceil(2*L/eps)+1):
            t=k*eps/2
            yield i,t,x-t-log(3.)

def fixed(query,r,L,eps):
    out=np.full(r,-np.inf)
    for i,t,msg in schedule(r,L,eps):
        if query(msg):
            out[i]=t
    return np.clip(out,0.,L)

def check_factory(x,eps,ref,mode):
    log_odds=np.array(x,dtype=float)
    costs=[0.,0.,0.]
    def answer(msg):
        odds=np.exp(log_odds+msg).sum()
        gain=min(odds,1)/(1+odds)-.25
        costs[0]+=1
        costs[1]+=4.*exp(-msg[ref])
        costs[2]+=int(abs(gain)<=eps/1000)
        assert np.max(msg)<=log(2.)+1.e-12
        return gain>(eps/1000)*mode
    return answer,costs

class Need(Exception):
    pass

def branch(r,L,eps,x,ref,prior=()):
    # Enumerate all permitted trajectories for a known vector,
    # branching only if the economic loss makes either bit legal.
    index=0
    def check(v):
        nonlocal index
        odds=np.exp(x+v).sum()
        gain=min(odds,1)/(1+odds)-.25
        if abs(gain)>eps/1000:
            return gain>0
        if index==len(prior):
            raise Need
        index+=1
        return prior[index-1]
    try:
        a=read(check,r,L,eps,ref)
        assert abs(x[ref]-a[ref])<eps/16 and max(abs(x-a))<eps
        return 1
    except Need:
        return sum(branch(r,L,eps,x,ref,prior+(z,)) for z in (False,True))

def audit():
    from itertools import product
    N,branches=0,0
    for L,eps in ((1.,.125),(4.,1/16)):
        for x in product(np.linspace(0.,L,5),repeat=3):
            x=np.array(x)
            for ref in range(3):
                branches+=branch(3,L,eps,x,ref)
                N+=1
            for m in (-1,1):
                q,c=check_factory(x,eps,0,m)
                a=fixed(q,len(x),L,eps)
                assert max(abs(x-a))<=eps
    print("grid / admissible adaptive paths",N,branches)
    g=np.random.default_rng(715892)
    for r,L,eps in ((1,40.,1/8),(9,1.,.005),(32,40.,.05),(128,250.,.0001)):
        total=[]
        for _ in range(48):
            v=g.uniform(0,L,r)
            if r>2:
                v[0],v[1]=0.,L
            ref=int(g.integers(r))
            for mode in (-1,0,1):
                q,c=check_factory(v,eps,ref,mode)
                a=read(q,r,L,eps,ref)
                b=ceil(log2(16/eps))
                k=ceil(log2(L/eps))
                assert max(abs(a-v))<eps
                assert c[0]<=1+int(L/log(5/3))+b+(r-1)*k
                assert c[1]/exp(L)<17+12*b+4*(r-1)*k
                total.append([c[0],max(abs(a-v))/eps,c[1]/exp(L)])
        print("r,L,eps",r,L,eps,"max calls / relative error / normalized waits",
              np.max(total,axis=0),"fixed",r*(ceil(2*L/eps)+2))
    # Two situations with equal current totals. A single offered diagnostic.
    for L in (2.,7.,34.):
        x=np.array([L,L-log(3)])
        for i,w in enumerate((x,x[::-1])):
            q,_=check_factory(w,.1,0,0)
            assert q(np.log([.6,.03])-L)==(i==0)

if __name__=="__main__":
    audit()
