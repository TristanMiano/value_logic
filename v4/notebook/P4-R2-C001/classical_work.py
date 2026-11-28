"""Bivalent actions from graded effects and finite empirical prices."""
import argparse
from fractions import Fraction as F
from itertools import product
from pathlib import Path

import numpy as np

from ion_quotient import PREP,PREP_B,TEST_A,TEST_B,at,inferred_models,local,readout_levels
from ion_words import design,load_runs


def finite_proofs():
    values=tuple(F(i,4) for i in range(5))
    for f,g in product(values,repeat=2):
        d=f*(1-g)+g*(1-f)
        assert d==f*(1-f)+g*(1-g)+(f-g)**2
        assert min(f,1-f)<=2*f*(1-f)
        assert int((f>=F(1,2))!=(g>=F(1,2)))<=2*d
    # Exact integrated uniform-price moment: disagree at prices within h
    # of the truth on both sides, optionally contributing different widths.
    for a,b in product([F(i,100) for i in range(51)],repeat=2):
        loss=(a*a+b*b)/2
        error=a+b
        assert 4*loss>=error*error and ((4*loss==error*error)==(a==b))
    print("25 effect pairs and 2601 near-tie price policies checked")


def field(directory):
    sums={}
    for date,counts in load_runs(directory,max_length=12000):
        used=set(design())
        _,a=local(counts,PREP,TEST_A,used)
        _,b=local(counts,PREP_B,TEST_B,used)
        rule=inferred_models(a,b)[0]
        levels,rates=readout_levels(counts,PREP,rule,used)
        for w,(k,n) in counts.items():
            if w in used:
                continue
            idx=at(rule,w)
            p=k/n
            nom,est=levels[idx]/2,rates[idx]
            # Distinct draws from each recorded run/circuit batch.
            assert n>=2
            repeat_disagree=2*k*(n-k)/(n*(n-1))
            group="short" if len(w)<=24 else "long"
            sums.setdefault(group,[]).append([repeat_disagree,min(p,1-p),abs(nom-est),
                                              abs(nom-p),abs(est-p),(est-p)**2/2])
    for key,rows in sums.items():
        a=np.mean(rows,axis=0)
        print(key,len(rows),"literal shot disagreement, optimal shot error, interschool action disagreement, "
              "nominal/learned empirical-price errors, learned regret",np.round(a,6),
              "regret-based upper bound for general policies",round(2*np.sqrt(a[-1]),6))


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory",type=Path)
    finite_proofs()
    field(parser.parse_args().directory)
