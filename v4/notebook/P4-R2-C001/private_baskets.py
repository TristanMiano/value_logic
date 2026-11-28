"""Private panels, one public trade, and the fixed points of successful use."""
from fractions import Fraction as F
from math import comb

import numpy as np


def binomial_laws(params,k):
    return [[F(comb(k,j))*p**j*(1-p)**(k-j) for j in range(k+1)] for p in params]


def private(prior,value,law):
    means = [sum(w*r[j] for w,r in zip(prior,law)) for j in range(len(law[0]))]
    possible = list(range(len(means)))
    forecasts = [sum(w*v*r[j] for w,v,r in zip(prior,value,law))/means[j] if means[j] else 0
                 for j in possible]
    p = sum(w*v for w,v in zip(prior,value))
    var = sum(m*(q-p)**2 for m,q in zip(means,forecasts))
    buys = [sum(q*s for q,s in zip(forecasts,r)) for r in law]
    cov = sum(w*(v-p)*a for w,v,a in zip(prior,value,buys))
    assert cov == var
    public = var**2/(p*(1-p)) if 0<p<1 else 0
    return var/2,public,buys


def parity(n):
    prior = [F(comb(n-1,i),2**(n-1)) for i in range(n)]
    params = [F(1,10)+F(4*i,5*(n-1)) for i in range(n)]
    v = [F(i%2) for i in range(n)]
    gains = [private(prior,v,binomial_laws(params,k)) for k in range(n)]
    assert all(row[0]==0 for row in gains[:-1]) and gains[-1][0]>0
    gain,innovation,a = gains[-1]
    print(n,"physical classes; first useful private depth",n-1,
          "private gain",float(gain),"one-bit public variance",float(innovation),
          "stake to cover .002 per reading",float(F(2,1000)*(n-1)/gain))
    if n==4:
        print("four-class trade probabilities",a,"gross exact",gain,"public innovation exact",innovation)
        # Half of customers want this outcome and half its complement.
        reverse = private(prior,[1-x for x in v],binomial_laws(params,n-1))[2]
        assert all((x+y)/2==F(1,2) for x,y in zip(a,reverse))
        for label_error in (F(0),F(1,4),F(1,2)):
            observed = [(1-label_error)*x+label_error*y for x,y in zip(a,reverse)]
            p = F(1,2)
            cov = sum(w*(t-p)*z for w,t,z in zip(prior,v,observed))
            assert cov**2/(p*(1-p)) == innovation*(1-2*label_error)**2
    return gain


def replay():
    # Each buyer is offered one panel size chosen by its lab. The stake is
    # private and Pareto(1); the public observer sees only an ordinary trade.
    rng=np.random.default_rng(27119)
    trials,steps=384,2048
    base=np.array([1,3,3,1])/8
    hs=rng.choice(4,size=trials,p=base)
    vals=np.array([0,1,0,1])
    params=[F(1,10)+F(4*i,15) for i in range(4)]
    panels=[np.array(binomial_laws(params,k),dtype=float) for k in (1,2,3,8)]
    fee=.0001
    own=rng.random((steps,trials))
    def simulate(max_depth, cap):
        prior=np.tile(base,(trials,1))
        paid=0.
        for t in range(steps):
            p=prior@vals
            signal=np.zeros_like(prior)
            for k,r in zip((1,2,3,8),panels):
                if k>max_depth:
                    continue
                m=prior@r
                q=(prior*vals)@r/m
                value=.5*np.sum(m*(q-p[:,None])**2,axis=1)
                # S=1/U with optionally bounded top atom at cap.
                buy=np.minimum(1,value/(fee*k))
                if cap:
                    buy=np.where(cap*value>fee*k,buy,0.)
                bought=q@r.T
                signal+=buy[:,None]*(bought-p[:,None])
                paid+=np.sum(buy)/(sum(h<=max_depth for h in (1,2,3,8))*trials)
            signal/=sum(h<=max_depth for h in (1,2,3,8))
            likelihood=np.clip(p[:,None]+signal,0,1)
            action=own[t]<likelihood[np.arange(trials),hs]
            prior*=np.where(action[:,None],likelihood,1-likelihood)
            prior/=prior.sum(axis=1,keepdims=True)
        p=prior@vals
        # A tie gets half credit. Numerical perturbations of an exact parity
        # cancellation are smaller than the decision tolerance below.
        acc=np.mean(np.where(abs(p-.5)<1e-10,.5,(p>.5)==vals[hs]))
        print("max depth",max_depth,"stake cap",cap,"mean purchases",round(float(paid),2),
              "posterior RMSE",round(float(np.mean((p-vals[hs])**2)**.5),4),
              "accuracy",round(float(acc),4))
    for depth,cap in ((2,None),(3,.1),(3,1),(3,None),(8,None)):
        simulate(depth,cap)


if __name__=="__main__":
    for n in (2,3,4,6,8,10):
        parity(n)
    replay()
