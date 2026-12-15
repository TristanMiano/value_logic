"""Rational accounting for the commuting distortion, audit constants and losses."""
from fractions import Fraction as Q
from itertools import product
from math import exp,log,tanh,ceil,log2

eps=Q(54,10000)
def tilt(x):
    return eps*max(-1,min(1,x[0]-x[1]))
def step(x,b):
    return tuple(t+b for t in x)
def plus(x,y):
    return tuple(a+b for a,b in zip(x,y))
def combine(x,y):
    z=plus(x,y)
    return step(z,tilt(x)+tilt(y)-tilt(z))

def audit():
    vals=[(Q(i,4),Q(-j,3)) for i in range(-6,7) for j in (-1,0,2)]
    for x,y in product(vals,repeat=2):
        a=combine(x,y)
        assert max(abs(u-v) for u,v in zip(a,plus(x,y)))<=eps
        for k in (-5,-2,0,1,7):
            assert combine(a,(k,k))==combine(step(x,k),y)==step(a,k)
        for z in vals:
            assert combine(a,z)==combine(x,combine(y,z))
    z=(Q(0),Q(0))
    for n in range(1,201):
        a=(Q(1),Q(-1))
        z=combine(z,a)
        assert z==step((n,-n),(n-1)*eps)
    print("associativity",len(vals)**3,"triples, chain through",n)
    tau=float(eps)
    h=.01
    k=ceil(log2((2*log(3.)+2*tau)/(2*h)))
    assert k==7
    s=.001
    E=8*tau+6*h
    C=(4*s+2*s**2)/(1+2*s**2)
    ell=min(1.,exp(2*E)*4*C)
    F=E+2*log(1+ell)+log(1+4*s)
    bound=tanh(F/2)+2*s/(1+2*s)
    print("audit upper bound",bound)
    assert bound<.075
    # For accumulation use a slightly smaller shift satisfying a .001 pair budget.
    rate=.0053
    assert max(abs(1/(1+3*exp(i*rate))-.25) for i in (-1,1))<.001
    for m in (5,50,200):
        d=(m-1)*rate
        print(m,"diameter",d,"posterior distance",tanh(d/4),
              "loss about upper cutoff",1/(1+3*exp(-min(log(3.),d/2)))-.25)
if __name__=="__main__":
    audit()
