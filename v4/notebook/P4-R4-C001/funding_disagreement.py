"""Check Bayesian accounting, voluntary purchases, and the rare-quote clock."""
from collections import defaultdict
from fractions import Fraction as Q
from math import log

import numpy as np

from bird_challenges import sample


def h(x):
    x=np.asarray(x,dtype=float)
    return -x*np.log(np.maximum(x,1e-300))-(1.-x)*np.log(np.maximum(1.-x,1e-300))


def two_reader_tree():
    eta=Q(1,5)
    prior=Q(1,2)
    ratio=(1-eta)/eta
    law={0:Q(1)}
    info=premium=0.
    for t in range(18):
        after=defaultdict(Q)
        for k,mass in law.items():
            odds=ratio**k
            prob=odds/(1+odds)
            p=eta+(1-2*eta)*prob
            gain=min(p,1-p)-eta
            buy=gain/prior  # premium uniform between zero and one half
            after[k+1]+=mass*buy*p
            after[k-1]+=mass*buy*(1-p)
            after[k]+=mass*(1-buy)
            info+=float(mass*buy)*float(h(p)-h(eta))
            premium+=float(mass*buy*gain/2)
        assert sum(after.values())==1
        law=after
        entropy=sum(float(m)*float(h(ratio**k/(1+ratio**k))) for k,m in law.items())
        assert abs(info+entropy-log(2))<2e-13
        assert premium<=(1.-2.*float(eta))*info/(2.*(log(2)-float(h(eta))))+1e-13
    print("18 exact rational state laws, total premium, information transferred, posterior entropy",
          premium, info, entropy)


def experiments():
    votes,_=sample()
    trials,stages,eta=600,1000,.15
    rows=np.arange(trials)
    for regime in ("uniform","high floor","cheap"):
        rng=np.random.default_rng(580133)
        hidden=rng.integers(0,votes.shape[1],size=trials)
        logq=np.full((trials,votes.shape[1]),-log(votes.shape[1]))
        q=np.exp(logq)
        info=np.zeros(trials)
        premium=np.zeros(trials)
        bought=np.zeros(trials)
        predictions=[]
        for t in range(1,stages+1):
            batch=votes[rng.integers(0,len(votes),size=(trials,6))]
            mass=(batch@q[:,:,None])[:,:,0]
            pos=np.logaddexp.reduce(np.where(batch,logq[:,None,:],-np.inf),axis=2)
            neg=np.logaddexp.reduce(np.where(batch,-np.inf,logq[:,None,:]),axis=2)
            log_spread=np.minimum(pos,neg)
            col=log_spread.argmax(axis=1)
            d=np.exp(log_spread[rows,col])
            gain=(1.-2.*eta)*d
            if regime=="uniform":
                z=.4*rng.random(trials)
            elif regime=="high floor":
                z=np.full(trials,.10)
            else:
                z=np.zeros(trials)
            buy=np.isfinite(log_spread[rows,col]) if regime=="cheap" else gain>z
            p=eta+(1.-2.*eta)*mass[rows,col]
            info+=buy*(h(p)-h(eta))
            premium+=buy*z
            bought+=buy
            signs=batch[rows,col]
            observed=signs[rows,hidden]^(rng.random(trials)<eta)
            like=np.where(signs==observed[:,None],1.-eta,eta)
            logq+=np.where(buy[:,None],np.log(like),0.)
            logq-=np.logaddexp.reduce(logq,axis=1,keepdims=True)
            q=np.exp(logq)
            if t in (10,100,1000):
                predictions.append((t,np.mean(q[rows,hidden]),np.mean(gain),np.mean(bought)))
        entropy=-(q*np.log(np.maximum(q,1e-300))).sum(axis=1)
        print(regime,"date, true-reader mass, gain above irreducible risk, cumulative purchases",predictions)
        print("mean premium, mean information, entropy accounting residual with Monte Carlo standard error",
              np.mean(premium),np.mean(info),np.mean(info+entropy)-log(votes.shape[1]),
              np.std(info+entropy,ddof=1)/np.sqrt(trials))


def geometric_clock():
    """Jump to purchases. At extremely small probabilities use the log waiting time."""
    eta=.20
    drift=(1.-2.*eta)*log((1.-eta)/eta)
    rng=np.random.default_rng(441927)
    size=1600
    logodds=np.zeros(size)
    for gamma in (.5,1.,2.):
        logodds.fill(0.)
        logtime=np.full(size,-np.inf)
        for n in range(1,1001):
            logd=-np.logaddexp(0.,np.abs(logodds))
            # Price C=eta+Z with P(Z<a*d)=(2d)^gamma, a=1-2eta.
            logp=gamma*(log(2.)+logd)
            expdraw=rng.exponential(size=size)
            approx=np.log(expdraw)-logp
            mid=(logp>-35.)&(logp<-1e-12)
            approx[mid]=np.log1p(np.floor(expdraw[mid]/-np.log1p(-np.exp(logp[mid]))))
            approx[logp>=-1e-12]=0.
            logtime=np.logaddexp(logtime,approx)
            logodds+=np.where(rng.random(size)>eta,1.,-1.)*log((1.-eta)/eta)
        predicted=-np.logaddexp(0.,np.abs(logodds))/logtime
        print(gamma,"median log error / log opportunities, theory, purchases per log opportunity, theory",
              np.median(predicted),-1./gamma,np.median(n/logtime),1./(gamma*drift))


if __name__=="__main__":
    two_reader_tree()
    experiments()
    geometric_clock()
