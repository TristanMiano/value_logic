"""Controlled lots that expose population heterogeneity to unknown judges."""
from fractions import Fraction as F
from itertools import product
from math import comb

from scipy.stats import binom

from nonlinear_standards import response


def avg(law,fun):
    return sum(w*fun(x) for x,w in law)


def tail(n,p,t,direction):
    return binom.sf(t-1,n,p) if direction==1 else binom.cdf(t-1,n,p)


def min_trials(p0,p1):
    # Monotone integer threshold test; bound both conditional error rates.
    n=1
    while True:
        q=int(binom.isf(.05,n,p0))+1
        if tail(n,p0,q,1)<=.05 and tail(n,p1,q,-1)<=.05:
            return n,q
        n+=1


def majority(mean):
    # Use the beta-function binomial tail rather than enumerate large samples.
    def ok(m):
        return binom.cdf(m//2,m,(1+float(mean))/2)<=.05
    lo,hi=0,1
    while not ok(2*hi+1):
        hi*=2
    while lo<hi:
        mid=(lo+hi)//2
        if ok(2*mid+1):
            hi=mid
        else:
            lo=mid+1
    return 2*lo+1


def main():
    low,high=F(1,5),F(4,5)
    mu=F(1,2)
    mild=[(mu,F(1))]
    spread=[(F(0),1-mu),(F(1),mu)]
    target=[(F(1,5),F(1,3)),(F(13,20),F(2,3))]
    assert avg(target,lambda x:x)==mu
    dispersion=avg(target,lambda x:(x-mu)**2)/(mu*(1-mu))
    for coeff in product((F(0),F(1,2),F(1)),repeat=3):
        f=lambda x:response(low+(high-low)*x,coeff)
        v0,v1=avg(mild,f),avg(spread,f)
        assert avg(target,f)==(1-dispersion)*v0+dispersion*v1
        assert v1-v0==(coeff[0]-2*coeff[1]+coeff[2])*(high-low)**2*mu*(1-mu)
    gap=F(9,100)
    print("target normalized variance",dispersion,"two-delivery return under controls and target",
          F(1,4),F(1,4)+gap,F(1,4)+gap*dispersion)
    print("anonymous four-receipt marks / direct labeled two-delivery jobs for endpoint populations",
          majority(gap**2/2),min_trials(.25,.34))
    for k in range(1,8):
        laws=[[(F(i,k),F(comb(k,i),2**(k-1))) for i in range(side,k+1,2)] for side in (0,1)]
        for power in range(k):
            assert avg(laws[0],lambda x:x**power)==avg(laws[1],lambda x:x**power)
        span=abs(avg(laws[0],lambda x:x**k)-avg(laws[1],lambda x:x**k))
        print("moment order",k,"reference span",span)
        mix=F(2,5)
        blended=[(x,(1-mix)*w) for x,w in laws[0]]+[(x,mix*w) for x,w in laws[1]]
        for cf in product((F(0),F(1)),repeat=k+1):
            f=lambda x:response(x,cf)
            assert avg(blended,f)==(1-mix)*avg(laws[0],f)+mix*avg(laws[1],f)


if __name__=="__main__":
    main()
