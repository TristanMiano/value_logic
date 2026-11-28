"""Finite, without-replacement licenses for three old predicates on a known panel."""

import argparse
from math import comb
from pathlib import Path

import numpy as np
from scipy.stats import hypergeom

from station_analysis import load_panel

THRESHOLDS = np.array([0, 100, 180])  # tenths of a degree Celsius
LOOKS = (90, 180, 360, 720, 1440, 2880, 5760, 11520)
SEED = 0xC25040D5558985560A43E88A4EAD5E6E


def upper_count(size, sampled, errors, tail):
    """Largest finite-population count not rejected by the lower sample tail."""
    if sampled == 0:
        return size
    if sampled == size:
        return errors
    low, high = errors, size-sampled+errors
    while low < high:
        proposed = (low+high+1)//2
        if hypergeom.cdf(errors, size, proposed, sampled) > tail:
            low = proposed
        else:
            high = proposed-1
    return low


def check_inversion():
    # Count outcomes by integers, including both endpoints of the support.
    tail = .025
    checked = 0
    for size in range(1,12):
        for sampled in range(1,size+1):
            upper = [upper_count(size,sampled,k,tail) for k in range(sampled+1)]
            for total in range(size+1):
                misses = sum(comb(total,k)*comb(size-total,sampled-k)
                             for k in range(max(0,sampled-(size-total)),min(total,sampled)+1)
                             if upper[k] < total)
                assert 40*misses <= comb(size,sampled)
                checked += 1
    return checked


def arrays(rows):
    mean = np.array([r.average for r in rows])
    old = np.array([r.middle for r in rows])
    dist = np.min(np.abs(mean[:,None]-THRESHOLDS),axis=1)
    strata = (dist>10).astype(int)+(dist>30)
    errors = (mean[:,None]>THRESHOLDS)!=(old[:,None]>THRESHOLDS)
    return strata,errors


def allocation(training, test_strata):
    old_strata, train_errors = training
    sizes = np.bincount(test_strata, minlength=3)
    importance = []
    for group in range(3):
        selected = train_errors[old_strata==group]
        rates = (selected.sum(axis=0)+.5)/(len(selected)+1)
        importance.append(sizes[group]*np.sqrt(np.sum(rates*(1-rates))))
    weights = .75*np.array(importance)/sum(importance) + .25*sizes/sizes.sum()
    counts = np.zeros(3,dtype=int)
    at_look = {}
    for index in range(1,max(LOOKS)+1):
        deficit = np.where(counts<sizes, index*weights-counts, -np.inf)
        counts[np.argmax(deficit)] += 1
        if index in LOOKS:
            at_look[index] = counts.copy()
    return at_look


def audit(rows, missing):
    training = arrays([r for r in rows if r.date<20200000])
    group, errors = arrays([r for r in rows if r.date>=20200000])
    sizes = np.bincount(group,minlength=3)
    design = allocation(training,group)
    rng = np.random.Generator(np.random.PCG64(SEED))
    uniform = rng.permutation(len(group))
    samples = [rng.permutation(np.flatnonzero(group==h)) for h in range(3)]
    # Cover 3 predicates x 8 looks, jointly across the two procedures.
    u_tail = .05/(2*len(THRESHOLDS)*len(LOOKS))
    s_tail = u_tail/len(sizes)
    print("Distance strata sizes",sizes.tolist())
    print("Actual complete-panel disagreements",errors.sum(axis=0).tolist())
    print("Audit budget / per-predicate upper disagreement % uniform / stratified / stratum allocation")
    first = {}
    for budget in LOOKS:
        observed = errors[uniform[:budget]].sum(axis=0)
        uniform_bounds = np.array([upper_count(len(group),budget,int(k),u_tail) for k in observed])
        strat_bounds = np.zeros(len(THRESHOLDS),dtype=int)
        counts = design[budget]
        for sub, indices, n in zip(sizes,samples,counts):
            outcomes = errors[indices[:n]].sum(axis=0)
            strat_bounds += [upper_count(int(sub),int(n),int(k),s_tail) for k in outcomes]
        print(budget, np.round(100*uniform_bounds/len(group),3).tolist(),
              np.round(100*strat_bounds/len(group),3).tolist(),counts.tolist())
        for name,bounds in (("uniform",uniform_bounds),("stratified",strat_bounds)):
            for tolerance in (.05,.025):
                if max(bounds) < tolerance*len(group):
                    first.setdefault((name,tolerance,"complete"),budget)
                if max(bounds)+missing < tolerance*(len(group)+missing):
                    first.setdefault((name,tolerance,"all assuming arbitrary completions"),budget)
    for name in ("uniform","stratified"):
        for tolerance in (.05,.025):
            print(name,tolerance,"complete:",first.get((name,tolerance,"complete"),"open"),
                  "all days:",first.get((name,tolerance,"all assuming arbitrary completions"),"open"))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory",type=Path)
    args=parser.parse_args()
    print("Small populations, exact coverage checks",check_inversion())
    rows, _, missing = load_panel(args.directory)
    audit(rows,missing["test"])


if __name__=="__main__":
    main()
