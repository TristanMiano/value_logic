"""Finite short-menu licenses and independent tests for splits of learned states."""
import argparse
from itertools import permutations
from pathlib import Path

import numpy as np
from scipy.stats import beta

from ion_words import design,load_runs
from ion_quotient import PREP,PREP_B,TEST_A,TEST_B,at,join,local


def intervals(counts,words,tail):
    keys=sorted(words,key=lambda w:(len(w),w))
    k,n=np.array([counts[w] for w in keys]).T
    lo=np.where(k==0,0,beta.ppf(tail,np.maximum(1,k),n-k+1))
    hi=np.where(k==n,1,beta.ppf(1-tail,k+1,np.maximum(1,n-k)))
    return dict(zip(keys,zip(lo,hi)))


def distinct(ivals,first,second,tests):
    return any(max(ivals[first+s][0],ivals[second+s][0])
               >min(ivals[first+s][1],ivals[second+s][1]) for s in tests)


def assess_rule(ivals,preps,tests):
    separate=all(distinct(ivals,p,q,tests) for i,p in enumerate(preps) for q in preps[:i])
    stats=[]
    for ch in ("x","y"):
        choices=[[j for j,q in enumerate(preps) if not distinct(ivals,p+ch,q,tests)]
                 for p in preps]
        perms=sum(all(g[i] in row for i,row in enumerate(choices))
                  for g in permutations(range(len(preps))))
        stats.append((sum(len(row)==1 for row in choices),sum(len(row)==0 for row in choices),perms))
    return separate,stats


def first_split(ivals,model):
    strict={}
    first=None
    for w,(lo,hi) in ivals.items():
        state=at(model,w)
        lb,ub,lw,uw=strict.get(state,(0,1,"",""))
        if lo>lb:
            lb,lw=lo,w
        if hi<ub:
            ub,uw=hi,w
        strict[state]=lb,ub,lw,uw
        if lb>ub and first is None:
            first=(state,len(w),len(lw),len(uw),lb,ub)
    return first, max((lb-ub for lb,ub,*_ in strict.values()),default=0)


def main(directory):
    runs=load_runs(directory,max_length=12000)
    comparisons=sum(len(counts) for _,counts in runs)
    # Across all actual short and long row probabilities, not only the two
    # circuits ultimately picked as a split witness.
    tail=.05/(2*comparisons)
    for date,counts in runs:
        used=set(design())
        _,a=local(counts,PREP,TEST_A,used)
        _,b=local(counts,PREP_B,TEST_B,used)
        form=join(a["x"]["permutation"],b["y"]["permutation"],tuple(PREP.index(p) for p in PREP_B))
        # Short certification is a distinct pre-specified family on the six
        # dated training sets. The split-detection inference below uses the
        # larger family and excludes training probabilities entirely.
        train=intervals(counts,used,.05/(2*len(runs)*len(used)))
        print(date,"short reference rows",len(used),"distinct, (forced,empty,permutations)",
              "A",assess_rule(train,PREP,TEST_A),"B",assess_rule(train,PREP_B,TEST_B))
        held=intervals(counts,counts.keys()-used,tail)
        first,gap=first_split(held,form)
        print("  first held-out split (state,max length,lower/upper witness lengths,lower,upper)",
              first,"largest separation",round(float(gap),5))
    print("multiplicity upper bound",comparisons)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory",type=Path)
    main(parser.parse_args().directory)
