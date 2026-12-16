"""Exact checks for two opposed receivers and a six-state experiment."""
from fractions import Fraction as F
from itertools import product
from math import comb

STATES = [(x,z) for z in (-2,0,2) for x in (-1,1)]
SCORES = [(z+x,z-x) for x,z in STATES]    # shift by 3 then divide by 6
CODES=tuple(product((0,1),repeat=6))


def prob(p):
    return tuple(p/2 if z else (1-2*p)/2 for x,z in STATES)


def ordered(code):
    return all(u<=v for (a,b),u in zip(SCORES,code) for (c,d),v in zip(SCORES,code)
               if a<=c and b<=d)


def value(code,p):
    w=prob(p)
    m=sum(a*b for a,b in zip(code,w))
    if m in (0,1):
        return (F(0),F(0))
    # Gains in units of 1/72. Unconditional means of both centered scores are 0.
    return tuple(sum(b*t*s[k] for s,b,t in zip(SCORES,code,w))**2/(m*(1-m))
                 for k in range(2))


def midpoint(code,p):
    centers=[]
    w=prob(p)
    for a in (0,1):
        ww=[u*int(b==a) for u,b in zip(w,code)]
        centers.append([sum(t*s[k] for s,t in zip(SCORES,ww))/sum(ww)
                        for k in range(2)])
    vote=[sum((c-d)*(2*x-c-d) for x,c,d in zip(s,centers[1],centers[0]))
          for s in SCORES]
    return vote


def positive(expr, x, a,b):
    """Verify a rational expression is nonnegative on [a,b].
    Map the half-line to the interval and check coefficients exactly."""
    import sympy as sp
    u=sp.Symbol('u')
    test=sp.cancel(expr.subs(x,(a+b*u)/(1+u)))
    num,den=sp.fraction(test)
    sign=sp.sign(den.subs(u,0))
    assert sign and all(c>=0 for c in sp.Poly(sign*num,u).all_coeffs())
    assert all(c>=0 for c in sp.Poly(sign*den,u).all_coeffs())
    for end in (a,b):
        assert expr.subs(x,end)>=0


def symbolic():
    import sympy as sp
    p=sp.Symbol('p')
    # Check every code on the two whole intervals. Constants have zero gain.
    count=0
    mono=0
    for code in CODES[1:-1]:
        g=sp.cancel(sum(value(code,p))/2)
        positive(1-g,p,0,sp.Rational(1,5))
        positive(sp.cancel(4*p/(1-p)-g),p,sp.Rational(1,5),sp.Rational(1,2))
        if ordered(code):
            mono+=1
            positive(1-4*p+20*p*p-g,p,0,sp.Rational(1,5))
        count+=1
    return count,mono


def check():
    relative=(0,1,0,1,0,1)
    common=(0,0,0,0,1,1)
    left=(0,0,0,1,1,1)
    assert ordered(common) and ordered(left) and not ordered(relative)
    for j in range(1,100):
        p=F(j,200)
        assert min(value(relative,p))==1
        assert min(value(common,p))==4*p/(1-p)
        assert sum(value(left,p))==2*(1-4*p+20*p*p)
        for first in (relative,common):
            assert all((2*b-1)*score>0 for b,score in zip(first,midpoint(first,p)))
        assert all((2*b-1)*score>0 for b,score in zip(left,midpoint(left,p)))==(p>F(1,10))
    return symbolic()


if __name__=="__main__":
    print(check(), "nonconstant codes, including increasing codes. Strict attractors pass.")
