"""What does the same high posted price disclose at different levels of competence?"""
from fractions import Fraction as F
from math import lcm

import numpy as np
from scipy.special import logsumexp
from scipy.stats import binom

from learning_the_wires import profit_atoms
from routing_from_reservations import ring_panel
from workshop_records import files


def earnings(cuts, n, p, means, prior, fee):
    if cuts < 0:
        return np.zeros_like(p),0.
    q = binom.cdf(cuts,n,p)
    return q, np.sum(prior*q*(means-fee))


def risk(archive, graphs, chance, offices, ntrials=2048):
    rng=np.random.default_rng(2084401+offices)
    z=chance[archive]
    # Very rare acceptances must still have a finite likelihood.
    ll=np.log(z).astype(np.float64)
    no=np.log1p(-z)
    constant=offices*no.sum(axis=1)
    votes=graphs.astype(float)
    metrics=[]
    for start in range(0,ntrials,128):
        obs=rng.binomial(offices,z[0],size=(min(128,ntrials-start),len(z[0])))
        score=constant[None,:]+obs@(ll-no).T
        mass=np.exp(score-logsumexp(score,axis=1,keepdims=True))
        ties=abs(score-score.max(axis=1,keepdims=True))<1e-10
        best=ties[:,0]/ties.sum(axis=1)
        edge=mass@votes
        action=np.where(abs(edge-.5)<1e-10,.5,edge>.5)
        gross=((graphs[0]-.5)*action).mean(axis=1)
        metrics.extend(zip(best,gross))
    metrics=np.array(metrics)
    return metrics.mean(axis=0),metrics.std(ddof=1,axis=0)/np.sqrt(ntrials)


def main():
    _, levels, archive, graphs, _=ring_panel()
    roots=files("everyone wins")
    ranks=archive[0]
    loss_counts=[]
    for i in range(7):
        atoms=profit_atoms(roots[int(np.flatnonzero(ranks==i)[0])])[0]
        loss_counts.append(round(dict(zip(*atoms))[-54]*32256))
    assert loss_counts==[4381,3595,3202,3102,2757,3215,2645]
    p=np.asarray(loss_counts)/32256
    fee=(levels[-1]+levels[-2])/2
    prior=np.bincount(ranks)/35
    v=np.array(list(map(float,levels)))
    print("fee",fee,"complete information customer gain",np.sum(prior*np.maximum(v-float(fee),0)))
    # An exact integer sign at a given count avoids a cutoff inferred from rounding.
    factors=[F(int(k),35)*(val-fee) for k,val in zip(np.bincount(ranks),levels)]
    common=lcm(*(s.denominator for s in factors))
    weights=[int(s*common) for s in factors]
    def buy(n,k):
        return sum(w*cnt**k*(32256-cnt)**(n-k) for w,cnt in zip(weights,loss_counts))>0
    for n in (1,64,128,256,512,1024,2048,4096):
        # The positive value coefficient belongs to the uniquely lowest loss probability.
        lo,hi=-1,n+1
        while hi-lo>1:
            m=(hi+lo)//2
            if buy(n,m): lo=m
            else: hi=m
        q,income=earnings(lo,n,p,v,prior,float(fee))
        print("private trials, largest bought loss count, service income",n,lo,income)
        if n in (256,1024):
            print("sale probabilities",q.tolist())
            for m in (1,4,16,64):
                est,se=risk(archive,graphs,q,m)
                print("  independent offices",m,"ring / service; SE",np.round(est,6),np.round(se,6))


if __name__=='__main__':
    main()
