"""P7-C010. Exact root and sign certificates for the population hearing."""
from fractions import Fraction as Q
from math import comb
import sys
from pathlib import Path
import numpy as np
from base import table

A=Q(3,5)
RHO=Q(1,10)
DUES=Q(1,125)


def terms(n,k,rho=RHO,a=A):
    x=(1+a)**k*(1-a)**(n-k)
    y=(1-a)**k*(1+a)**(n-k)
    z=(1-rho)*(x+y)/2+rho
    return z*comb(n,k)/(2**n),a*(1-rho)*(x-y)/(2*z)


def basis(n,rho=RHO):
    prob,v=zip(*(terms(n,k,rho) for k in range(n+1)))
    assert sum(prob)==1
    return prob,v


def value(n,rho=RHO):
    prob,v=basis(n,rho)
    return sum(p*t*t for p,t in zip(prob,v))/4


def price(m,rho=RHO):
    return value(2+m,rho)-value(2,rho)


def coeffs(m,rho=RHO):
    # Descending power series in p^2 for (F_m(p) - p) / p.
    import sympy as S
    p=S.symbols('p')
    _,v=basis(m+2,rho)
    poly=sum((v[k+1]*Q(comb(m,k),2**m))*(1+p)**k*(1-p)**(m-k)
             for k in range(m+1))
    z=S.Poly(poly-p,p)
    assert all(z.nth(i)==0 for i in range(0,m+1,2))
    return [Q(z.nth(i)) for i in range(m if m%2 else m-1,0,-2)]


def response(p,c):
    g=0.
    for a in c:
        g=g*p*p+float(a)
    return (g+1.)*p


def certificate(m,rho=RHO):
    import sympy as S
    c=coeffs(m,rho)
    G=S.Poly.from_list(c,S.symbols('u'))
    xs=G.intervals(eps=S.Rational(1,10**15),inf=0,sup=1)
    start=price(m,rho)
    # For a positive fixed point on an increasing map the sign of derivative
    # minus one is the sign of G' at its square. Check simple crossings.
    assert all(mult==1 for _,mult in xs)
    assert G.eval(0)!=0 and G.eval(1)<0
    bounds=[(Q(l),Q(r)) for (l,r),mult in xs]
    assert all(not (l<=p*p<=r) for l,r in bounds for p in (start,A,DUES))
    assert all(l>DUES**2 and r<A**2 for l,r in bounds)
    roots=[float((l+r)/2)**.5 for l,r in bounds]
    assert len(roots)<=2
    assert (G.eval(0)>0)==(len(roots)==1)
    for x in roots:
        assert abs(response(x,c)-x)<1e-9
    active=(bool(bounds) and start>DUES and
            (len(bounds)==1 or start**2>bounds[0][1]))
    x=float(start)
    path=[]
    for t in range(1001):
        path.append(x)
        x=response(x,c) if x>float(DUES) else 0.
    return dict(m=m,rho=float(rho),value=float(start),
                slope=1+float(c[-1]),separator=roots[0] if len(roots)==2 else 0.,
                stable=roots[-1] if roots else 0.,renew=int(active),
                A1=path[1],A8=path[8],A32=path[32],A128=path[128],
                firstbelow=next((j for j,x in enumerate(path) if x<=float(DUES)),-1))


def run(out):
    rows=[]
    for r in (RHO,Q(0),Q(1,4)):
        for m in range(1,42,2):
            rows.append(certificate(m,r))
    table(out,'bench_roots',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
