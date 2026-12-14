"""Direct finite value using elementary money flows, rational integration."""
from functools import lru_cache
from fractions import Fraction as F
from marker import parameters, ROLES, grid, series
import numpy as np


def direct(m,name,N=4):
    tau,h=parameters(m)
    a,b=map(F,ROLES[name])
    @lru_cache(None)
    def V(n,w):
        if n==0:
            return F(0)
        # Mix two populations at joint-law level. No signal probabilities
        # or expected decisions from marker.grid enter this calculation.
        paths=[]
        for k,x in enumerate([F(0),h]):
            for X in [0,1]:
                for U in [0,1]:
                    wt=(x if X else 1-x)*(tau if U else 1-tau)*(w if k else 1-w)
                    paths.append((k, X, U, X^U,wt))
        p=[sum(wt for k,X,U,Y,wt in paths if Y==j) for j in [0,1]]
        vn=V(n-1,w)
        vy=sum(p[j]*V(n-1,sum(wt*k for k,X,U,Y,wt in paths if Y==j)/p[j]) for j in [0,1])
        total=F(0)
        for role,r in enumerate([a,b,1-a-b]):
            if not r: continue
            z=[sum(wt*(X,U,F(1,2))[role] for k,X,U,Y,wt in paths if Y==j) for j in [0,1]]
            knots=sorted(set([0,1,sum(z),z[0]/p[0],z[1]/p[1]]))
            def avg(t):
                keep=vn+max(0,sum(z)-t)
                take=vy+sum(max(0,z[j]-t*p[j]) for j in [0,1])
                # Integrate the upper envelope over fee.
                assert keep<=take<=keep+1
                return (take-keep)*(take+keep)/2+(1-take+keep)*keep
            # Within a knot interval the fee integral is quadratic.
            for l,u in zip(knots,knots[1:]):
                total+=r*(u-l)*(avg(l)+4*avg((l+u)/2)+avg(u))/6
        return total
    return (V(N,F(0))+V(N,F(1)))/2-V(N,F(1,2))


def recurse(m,name,n):
    p,qs,aa=grid(m)
    q,a=np.array(ROLES[name])@qs,np.array(ROLES[name])@aa
    v=np.zeros_like(p)
    for _ in range(n):
        d=v-p*np.roll(v,-5)-(1-p)*np.roll(v,1)
        v=v+a-d*q-d*d/2
    assert n*5<len(p)//2
    return v[len(p)//2]


if __name__=="__main__":
    err=0
    for m in [4,64,256]:
        for name in ROLES:
            for n in [1,2,4]:
                err=max(err,abs(float(direct(m,name,n))-recurse(m,name,n)))
    print("45 direct rational earnings comparisons, max gap",err)
    assert err<1e-12
    for m in [64,128,256]:
        h=series(m)
        print(m,"review/control, myopic/review, free/review",
              *[f'{x:.8g}' for x in (h["review"]["total"]/h["control"]["total"],
              h["review"]["myopic"]/h["review"]["total"],
              h["review"]["free"]/h["review"]["total"])])
