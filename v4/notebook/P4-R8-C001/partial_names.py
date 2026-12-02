"""Price a stable, coarse name for a randomly sampled hidden switch."""

from functools import cache
from math import factorial

import numpy as np
from scipy.optimize import brentq
from scipy.stats import poisson

from parity_customers import at_scale, exact


@cache
def group(s,t):
    if t<s:
        return 0.,0.
    if s==1:
        return 1.,1.
    acc,value=at_scale(s,t)
    return 2*acc-1,8*value


def random_length(s,g,mean):
    """Independent Poisson counts in the g bins; truncate with stated tail tolerance."""
    if mean==0:
        return .5,0.
    mid=mean/g
    low=max(0,int(poisson.ppf(1e-13,mid)))
    hi=int(poisson.isf(1e-13,mid))
    ts=np.arange(low,hi+1)
    mass=poisson.pmf(ts,mid)
    assert abs(mass.sum()-1)<1e-10
    stats=mass @ np.array([group(s,int(t)) for t in ts])
    return (1+stats[0]**g)/2,stats[1]**g/8


def first_depth(s,g):
    """At t=gs the only nonzero term in the multinomial expansion has s readings per bin."""
    n=s*g
    even,v=exact(s,s)
    allot=factorial(n)/(factorial(s)**g*g**n)
    return (1+allot*float(even)**g)/2, allot*(8*float(v))**g/8


def main():
    for n in (8,16):
        for g in sorted({1,2,4,8,n}):
            s=n//g
            acc,value=first_depth(s,g)
            threshold=lambda i,target: brentq(lambda mu: random_length(s,g,mu)[i]-target,
                                               .01,6*n*n,xtol=1e-6)
            print("switches, distinguishable bins, smallest-depth accuracy/value,"
                  " average reads for .90 accuracy / .10 commercial value",
                  n,g,round(acc,8),round(value,10),
                  round(threshold(0,.9),3),round(threshold(1,.10),3))


if __name__=="__main__":
    main()
