"""Finite Poisson arrival checks for the value of keeping judgments connected."""
from math import exp,expm1,log1p,prod
from scipy.integrate import quad
import numpy as np


def integrate(f,limit):
    return quad(f,0,limit,epsabs=1e-14,epsrel=1e-11)[0]


def discrete(n,m,p):
    # Two services. Until the first completed block, count blocks with just
    # the first or just the second paid sign. Lost mass means first discovery.
    # Keep sparse triangular support for small checks.
    assert len(p)==2
    law={(0,0):1.}
    for _ in range(m):
        next_law={}
        for (i,j),mass in law.items():
            new=(n-i-j)/(2*n)
            stay=1-new-(p[1]*i+p[0]*j)/(2*n)
            for key,q in [((i,j),stay),((i+1,j),new*p[0]),((i,j+1),new*p[1])]:
                if q: next_law[key]=next_law.get(key,0.)+mass*q
        law=next_law
    return sum(law.values())


def check():
    for p in ([.5,.5],[.9,.1]):
        n,m=12,18
        exact=discrete(n,m,p)
        # Check the poissonization against a mixture of discrete answers.
        pmf=exp(-m)
        mixture=0.
        for k in range(75):
            mixture+=pmf*discrete(n,k,p)
            pmf*=m/(k+1)
        closed=(1-prod(-expm1(-j*m/(2*n)) for j in p))**n
        assert np.isclose(mixture,closed,rtol=0,atol=1e-12)
        print("12 blocks,18 arrivals, p, no discovery fixed or poisson",p,exact,closed)


def compare(n,m,p):
    # Time u is measured in arrivals per block divided by two.
    r=len(p)
    assert abs(sum(p)-1)<1e-12 and min(p)>0
    x=m/(2*n)
    intensity=n*prod(j*x for j in p)
    c=min(p)*sum(1/j for j in p)/r
    def parts(u):
        a=[-expm1(-j*u) for j in p]
        h=prod(a)
        rest=exp((n-1)*log1p(-h))
        # j is the last to be reached. Integrate over the first r-1 arrivals.
        def reached(j):
            other=[v for k,v in enumerate(p) if k!=j]
            def density(v):
                return sum(w*exp(-(p[j]+w)*v)*prod(-expm1(-z*v)
                    for b,z in enumerate(other) if b!=k) for k,w in enumerate(other))
            return integrate(density,u)
        fraction=[reached(j) for j in range(r)]
        still=[exp(-v*u)*prod(a[:j]+a[j+1:]) for j,v in enumerate(p)]
        assert abs(sum(fraction)-sum(still)-h)<1e-10
        return sum(v*f for v,f in zip(p,fraction)),min(p)*(h+sum(still)*(1-rest)),(1-h)*rest
    full=n*integrate(lambda u:parts(u)[0],x)/4
    hide=n*integrate(lambda u:parts(u)[1],x)/4
    print("n,m,p",n,m,p)
    print(f"count {intensity:.8f}, coefficient {c:.6f}, no knowledge at end {parts(x)[2]:.7g}")
    print(f"loss refuse {full:.6f} ({4*full/intensity:.5f} of limit), "
          f"omit {hide:.6f} ({4*hide/(intensity*c):.5f} of limit)")


if __name__=="__main__":
    check()
    for args in [(10**4,2000,[.5,.5]),(10**4,2000,[.9,.1]),
                 (10**6,10**5,[1/3]*3),(10**6,10**5,[.8,.15,.05]),
                 (10**9,5*10**7,[.8,.15,.05]),(10**6,10**5,[.25]*4)]:
        compare(*args)
