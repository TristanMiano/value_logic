"""Exact robust parity plans when the inherited lower log odds share the probes' lattice."""

from fractions import Fraction as Q
from functools import cache
from itertools import product
from pathlib import Path
import json

from adaptive_parity import exact,strength
from file_symmetry import SIGN,expected,product_law,symmetrize


def lattice_plan(indices,delta,cost,horizon):
    signs=[tuple(Q(x*j==answer) for x,j in SIGN) for answer in (1,-1)]
    def bias(i,k):
        return strength(abs(k),delta[i])*(1 if k>=0 else -1)

    def extend(child,t,k,l,i):
        up=child(t-1,k+(i==0),l+(i==1))[0]
        low=child(t-1,k-(i==0),l-(i==1))[0]
        return tuple(((1+pair[i]*delta[i])*s+(1-pair[i]*delta[i])*z)/2-cost[i]
                     for pair,s,z in zip(SIGN,up,low))

    @cache
    def bayes(t,k,l):
        law=product_law(bias(0,k),bias(1,l))
        options=signs.copy()
        if t:
            options.extend(extend(bayes,t,k,l,i) for i in (0,1))
        i=max(range(len(options)),key=lambda i:expected(options[i],law))
        return options[i],i

    @cache
    def protected(t,k,l):
        assert min(k,l)>=0
        origin,i=bayes(t,k,l)
        if min(k,l)==0:
            alpha=symmetrize(origin,[v for v,j in enumerate((k,l)) if j==0])
        elif i<2:
            alpha=signs[i]
        else:
            alpha=extend(protected,t,k,l,i-2)
        a,b=bias(0,k),bias(1,l)
        q=expected(origin,product_law(a,b))
        corners=[expected(alpha,product_law(x,j)) for x,j in product((a,1),(b,1))]
        assert min(corners)==q==corners[0]
        return alpha,i

    a,b=(bias(i,k) for i,k in enumerate(indices))
    alpha,_=protected(horizon,*indices)
    plain=exact(a,b,*delta,*cost,horizon)
    return dict(indices=indices,deltas=list(map(str,delta)),costs=list(map(str,cost)),horizon=horizon,
                weakest=list(map(str,(a,b))),alpha=list(map(str,alpha)),checked_nodes=protected.cache_info().currsize,
                robust=plain["signed"],strength_only=plain["unsigned"],increase=plain["extra"])


def main():
    rows=[lattice_plan(ix,du,fee,h) for ix,du,fee in (
        ((1,1),(Q(1,2),Q(1,2)),(Q(1,50),Q(1,50))),
        ((1,2),(Q(1,3),Q(1,2)),(Q(1,80),Q(1,40))),
        ((2,1),(Q(1,4),Q(2,5)),(Q(1,125),Q(1,60))))
          for h in (2,4,8)]
    Path("aligned_files.json").write_text(json.dumps(rows,indent=2)+"\n",encoding="utf-8",newline="\n")


if __name__=="__main__":
    main()
