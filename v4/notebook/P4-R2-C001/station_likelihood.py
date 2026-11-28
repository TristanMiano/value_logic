"""Use all distance strata in one sequential test of a panel-wide count."""

import argparse
from functools import lru_cache
from itertools import product
from math import comb, log
from pathlib import Path

import numpy as np
from scipy.special import betaln, gammaln
from scipy.stats import hypergeom

from station_analysis import load_panel
from station_audit import LOOKS, THRESHOLDS, allocation, arrays, upper_count

SEED = 0x8CE120CF9130F6B785653A7A6DC19D0A


def count_profile(sizes, draws, successes):
    """Maximum log likelihood at each total count, profiling the stratum counts."""
    increments = []
    log_start = 0.
    for population, n, k in zip(sizes,draws,successes):
        population,n,k = int(population),int(n),int(k)
        log_start += hypergeom.logpmf(k,population,k,n)
        current = np.arange(k, population-n+k,dtype=float)
        if len(current):
            plus = np.log1p(k/(current+1-k))
            minus = np.log1p(-(n-k)/(population-current))
            increments.append(plus+minus)
    all_steps = np.sort(np.concatenate(increments))[::-1] if increments else np.empty(0)
    return int(sum(successes)), log_start+np.r_[0.,np.cumsum(all_steps)]


def predictive_log_mass(train_rates, draws, successes):
    """Ordered Beta-mixture evidence times the same count factors as the null."""
    a,b = .5+64*train_rates, .5+64*(1-train_rates)
    coeff = gammaln(draws+1)-gammaln(successes+1)-gammaln(draws-successes+1)
    return np.sum(coeff+betaln(a+successes,b+draws-successes)-betaln(a,b))


def bound(sizes, draws, successes, rates, alpha):
    lo, profile = count_profile(sizes,draws,successes)
    cutoff = predictive_log_mass(rates,draws,successes)+log(alpha)
    feasible = np.flatnonzero(profile >= cutoff)
    if not len(feasible):
        raise ValueError("An unrestricted finite-population model must fit at least as well as its mixture.")
    return lo+int(feasible[-1])


def check_profiles():
    tested=0
    for sizes in ((3,4),(3,3,3)):
        for draws in product(*(range(1,n+1) for n in sizes)):
            for observed in product(*(range(n+1) for n in draws)):
                lo,profile = count_profile(sizes,draws,observed)
                direct = np.zeros(len(profile))
                support = [range(k, size-n+k+1) for size,n,k in zip(sizes,draws,observed)]
                for counts in product(*support):
                    prob=1.
                    for size,n,k,total in zip(sizes,draws,observed,counts):
                        prob *= comb(total,k)*comb(size-total,n-k)/comb(size,n)
                    s=sum(counts)-lo
                    direct[s]=max(direct[s],prob)
                assert np.allclose(np.exp(profile),direct,rtol=2e-12,atol=1e-15)
                tested+=1
    return tested


def groups_known(train_strata, train_errors, sizes, sample_indices, errors, alpha):
    draws = np.array([len(ix) for ix in sample_indices])
    successes = np.array([errors[ix].sum(axis=0) for ix in sample_indices])
    rates = []
    for h in range(len(sizes)):
        data = train_errors[train_strata==h]
        rates.append((data.sum(axis=0)+.5)/(len(data)+1))
    rates = np.asarray(rates)
    return np.array([bound(sizes,draws,successes[:,j],rates[:,j],alpha)
                     for j in range(len(THRESHOLDS))])


def replay(rows):
    training=[r for r in rows if r.date<20200000]
    train_strata,train_err=arrays(training)
    group, errors=arrays([r for r in rows if r.date>=20200000])
    sizes=np.bincount(group,minlength=3)
    allocation_plan=allocation((train_strata,train_err),group)
    rng=np.random.Generator(np.random.PCG64(SEED))
    uniform=rng.permutation(len(group))
    samples=[rng.permutation(np.flatnonzero(group==h)) for h in range(3)]
    alpha=.05/(3*len(THRESHOLDS))
    first={}
    print("Reads / largest disagreement bound across predicates (%) by method")
    for n in LOOKS:
        idx=uniform[:n]
        methods=[
            ("uniform pooled",groups_known(np.zeros_like(train_strata),train_err,[len(group)],[idx],errors,alpha)),
            ("uniform with distances",groups_known(train_strata,train_err,sizes,
                   [idx[group[idx]==h] for h in range(3)],errors,alpha)),
            ("stratified with distances",groups_known(train_strata,train_err,sizes,
                   [ix[:count] for ix,count in zip(samples,allocation_plan[n])],errors,alpha)),
        ]
        print(n, *(f"{100*max(bounds)/len(group):.3f}" for _,bounds in methods))
        for name,bounds in methods:
            for tol in (.05,.025):
                if max(bounds)<tol*len(group):
                    first.setdefault((name,tol),n)
    for name,_ in methods:
        print(name,*(first.get((name,t),"open") for t in (.05,.025)))


def operating_characteristics(rows, repetitions):
    """Draw counts from the known panel to compare power at fixed budgets."""
    train=arrays([r for r in rows if r.date<20200000])
    strata,errors=arrays([r for r in rows if r.date>=20200000])
    sizes=np.bincount(strata,minlength=3)
    design=allocation(train,strata)
    codes=errors.astype(int) @ np.array([1,2,4])
    patterns=((np.arange(8)[:,None] >> np.arange(3)) & 1)
    populations=np.array([np.bincount(codes[strata==h],minlength=8) for h in range(3)])
    rates=[]
    for h in range(3):
        data=train[1][train[0]==h]
        rates.append((data.sum(axis=0)+.5)/(len(data)+1))
    rng=np.random.default_rng(587103)
    rates=np.array(rates)
    inversion=lru_cache(maxsize=None)(upper_count)
    print("Panel replays per design and budget",repetitions)
    print("Budget / method / median largest upper % / fraction licensing all at 95% / at 97.5%")
    for n in (720,2880,5760,11520):
        outcomes={}
        for name,proportions,draws,prior in (
                ("uniform",populations.sum(axis=0,keepdims=True),np.array([n]),
                 ((train[1].sum(axis=0)+.5)/(len(train[1])+1))[None,:]),
                ("stratified",populations,design[n],rates)):
            groupsizes=proportions.sum(axis=1)
            raw=np.array([rng.multivariate_hypergeometric(hist,int(k),size=repetitions) @ patterns
                          for hist,k in zip(proportions,draws)])
            fixed=[]
            sequential=[]
            for counts in np.transpose(raw,(1,0,2)):
                fixed.append(max(sum(inversion(int(s),int(d),int(k),
                                      .05/(2*3*len(LOOKS)*len(groupsizes)))
                                     for s,d,k in zip(groupsizes,draws,counts[:,j]))
                                 for j in range(3)))
                sequential.append(max(bound(groupsizes,draws,counts[:,j],prior[:,j],.05/9)
                                      for j in range(3)))
            outcomes[name+" planned tails"]=np.array(fixed)/len(strata)
            outcomes[name+" joint likelihood"]=np.array(sequential)/len(strata)
        for name,rates_out in outcomes.items():
            print(n,name,*(f"{z:.3f}" for z in (100*np.median(rates_out),
                   np.mean(rates_out<.05),np.mean(rates_out<.025))))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory",type=Path)
    parser.add_argument("--power-replays",type=int,default=0,
                        help="independent draws of the known panel at each budget")
    args=parser.parse_args()
    print("Small stratum profiles matched by enumeration",check_profiles())
    rows,_,_=load_panel(args.directory)
    replay(rows)
    if args.power_replays:
        operating_characteristics(rows,args.power_replays)


if __name__=="__main__":
    main()
