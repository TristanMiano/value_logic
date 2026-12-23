"""Simultaneous paid occupational choice with forecasts that anticipate the outcome."""
from numba import njit
import numpy as np

from crew import prob

R=.63
N=192
E=.10
K=16
F=.01
T=1200
LAST=600
Q=E+(1-2*E)*np.column_stack((np.zeros(N+1),prob(N,K).cumsum(1)))


@njit
def bound(base,r,f):
    # If r>h and 1-r<l, more peers choosing navigation hurts everybody.
    # First round of dominance only, no equilibrium selection assumption.
    n=len(base)
    h=1-E
    if r<=h:return np.zeros(4)
    minimum=base.copy()
    for i in range(n):
        if (h-base[i])*(r-h)>f+1e-12:
            minimum[i]=h
    nforce=0.
    forced=0.
    loss=0.
    upper=0.
    p0=base.sum()
    p1=minimum.sum()
    for i in range(n):
        y=base[i]
        peer=(p1-minimum[i])/(n-1)
        old=(p0-y)/(n-1)
        before=(1-r)*old+y*(r-old)
        refusal=(1-r)*peer+y*(r-peer)
        edit=(1-r)*peer+h*(r-peer)-f
        best=max(refusal,edit)-before
        upper+=best
        mandatory=(h-y)*(r-h)-f
        nforce+=mandatory>.002
        forced+=mandatory>.002 and best<-.002
        loss+=best<-.002
    return np.array([nforce/n,forced/n,loss/n,upper/n])


@njit
def settle(base,r,f):
    n=len(base)
    assert n>1 and f*(n-1)>(1-2*E)**2
    order=np.argsort(base)
    total=base.sum()
    end=base.copy()
    bought=np.zeros(n,np.uint8)
    best=0.
    difference=0.
    home=np.zeros(n)
    old=np.zeros(n)
    # Any qualifying increase excludes any qualifying decrease.
    for i in range(n):
        peer=(total-base[i])/(n-1)
        old[i]=(1-r)*peer+base[i]*(r-peer)
        amount=(1-E-base[i]) if peer<r else (E-base[i])
        home[i]=max(0.,amount*(r-peer)-f)
        best+=home[i]
    direction=0
    for sign in [1,-1]:
        edge=(1-E) if sign==1 else E
        for k in range(n):
            i=order[k] if sign==1 else order[n-k-1]
            peer=(total-end[i])/(n-1)
            delta=edge-end[i]
            gain=delta*(r-peer)-f
            if gain<=1.e-12:break
            assert not bought[i]
            bought[i]=1
            end[i]=edge
            direction=sign
            total+=delta
            difference+=delta
        if direction:break
    num=0.
    paid=0.
    own=0.
    better=0.
    welfare=0.
    win=0.
    lose=0.
    refuse=0.
    want=0.
    left=0.
    dissent=0.
    known=0.
    for i in range(n):
        peer=(total-end[i])/(n-1)
        gross=(1-r)*peer+end[i]*(r-peer)
        cash=gross-bought[i]*f
        gain=((end[i]-base[i])*(r-peer)-bought[i]*f)
        upper=(r-peer)*((1-E if r>peer else E)-base[i])-f
        assert gain>=max(0.,upper)-1.e-10
        welfare+=cash-old[i]
        win+=cash-old[i]>.002
        lose+=cash-old[i]<-.002
        refuse+=home[i]>0.002 and cash-old[i]<-.002
        want+=home[i]>.002
        if bought[i]:
            num+=1
            paid+=gain
            own+=cash-old[i]
            better+=cash-old[i]>.002
            dissent+=cash-old[i]<-.002
        else:left+=cash-old[i]
        known+=home[i]>1.e-12
    if abs(r-.5)<1e-12:
        assert welfare+1.e-10>=num*f
    return np.array([base.mean(),total/n,num/n,best/n,paid/n,own/n,left/n,
       welfare/n,win/n,lose/n,refuse/n,want/n,better/n,dissent/n,known/n,difference/n]),end,bought


@njit
def trial(key,r,share,sel,eligible,mirror,replay=-1.,n=N,k=K,gens=T):
    # Use identical slots and draws to crew.py.
    assert replay<0 or not eligible
    price=r if replay<0 else replay
    np.random.seed(key)
    genes=np.zeros(n,np.int64)
    gate=np.zeros(n,np.int64)
    for i in range(n):
        genes[i]=int(np.random.random()*(k+2))
        gate[i]=int(np.random.random()<.5)
    last=n//2
    rows=np.zeros((gens,25))
    for t in range(gens):
        base=share[last,genes]
        gains,end,buy=settle(base,price,F)
        rows[t,:16]=gains
        if price>1-E:
            safety=bound(base,price,F)
            assert safety[1]<=gains[13]+1e-10
            assert safety[2]<=gains[9]+1e-10
            assert safety[3]>=gains[7]-1e-10
            rows[t,21:]=safety
        for i in range(n):
            gate_draw=np.random.random()
            v=np.random.random()
            back=np.random.random()<E
            index=genes[i]
            if eligible and buy[i]:
                index=0 if end[i]<.5 else k+1
            keep=(v<((share[last,index]-E)/(1-2*E)))
            gate[i]=int(keep!=back)
        now=gate.sum()
        amount=np.zeros(n)
        for i in range(n):
            peer=(now-gate[i])/(n-1)
            amount[i]=.16+(r*(1-peer) if gate[i] else (1-r)*peer)-F*eligible*buy[i]
        cum=np.cumsum(amount)
        nxt=np.zeros(n,np.int64)
        rows[t,16]=now/n
        rows[t,17]=amount.mean()-.16
        rows[t,18]=genes.std()/(k+1)
        rows[t,19]=((genes==0)|(genes==k+1)).sum()/n
        rows[t,20]=((np.abs(genes/(k+1)-.5)<.1)).sum()/n
        for i in range(n):
            urn=np.random.random()
            parent=np.searchsorted(cum,urn*cum[-1]) if sel else i
            reset=np.random.random()
            val=np.random.random()
            d=np.random.random()
            unused=np.random.random()
            source=genes[parent]
            if mirror and eligible and buy[parent]:
                source=0 if end[parent]<.5 else k+1
            if reset<.02:nxt[i]=int(val*(k+2))
            elif d<.25:nxt[i]=max(0,source-1)
            elif d>.75:nxt[i]=min(k+1,source+1)
            else:nxt[i]=source
        genes=nxt
        last=now
    return rows
