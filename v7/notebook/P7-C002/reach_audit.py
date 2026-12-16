"""Brute checks for two deliberation rights. Use small finite rational markets."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys
import numpy as np
from reach import by_case, ceiling, known
from reach_fresh import full_passive

# Price interval in integer units, including rational gross and overhead.
LIMIT = F(15,100)
COST = F(1,1000)
GRID = 7


def atom(l,h,v):
    return (LIMIT*F(l,GRID),LIMIT*F(h,GRID),F(v,100))


def start(l,h):
    return l/(LIMIT-h+l) if LIMIT-h+l else F(1,2)


def gross(t,v):
    c = max(F(), min(t,LIMIT))
    return (v*c-c*c/2)/LIMIT


def poly(z):
    # Integrate the posterior optimal flip within every cell by checking both
    # subintervals at the zero. No sorting or cumulative weight procedure.
    ends = sorted({F(), LIMIT, *(c for row in z for c in row[:2])})
    total = F()
    for lo,hi in zip(ends,ends[1:]):
        for inc,old in product((0,1),repeat=2):
            a = b = F()
            for l,h,v in z:
                if int((lo+hi)/2 < (l,h)[inc])!=old:
                    continue
                p = start(l,h)
                prob = (1-p,p)[inc]
                a += prob*((1-2*old)*v-COST)
                b += prob*(2*old-1)
            if b:
                root = max(lo,min(hi,-a/b))
                for x,y in ((lo,root),(root,hi)):
                    total += max(F(), (a+b*(x+y)/2)*(y-x))
    return total/(LIMIT*len(z))


def decision(z):
    if not z:
        return F()
    v = sum(r[2] for r in z)/len(z)
    old = sort = F()
    for l,h,val in z:
        p = start(l,h)
        old += (1-p)*gross(l,val)+p*gross(h,val)
        sort += gross(p*LIMIT,val)
    return max(F(),max(gross(v,v)*len(z),sort)-old-COST*len(z))


def direct(z, k, floor):
    # Enumerate full trial orderings and retain all on which no entry occurs.
    expected = F()
    for cells in product(range(GRID), repeat=k):
        m = LIMIT*F(min((floor,*cells)),GRID)
        never = [r for r in z if r[0]<=m]
        expected += decision(never)+sum(decision([r]) for r in z if r[0]>m)
    return expected/(len(z)*GRID**k)


def main():
    rng = np.random.default_rng(56241)
    checks = 0
    for _ in range(40):
        z=[atom(*sorted(map(int, rng.integers(0,GRID+1,2))),int(rng.integers(-9,21)))
           for _ in range(6)]
        u=np.array([[l,h,0,v,0] for l,h,v in z], float)
        np.testing.assert_allclose(by_case(u),float(poly(z)),atol=1.e-14)
        np.testing.assert_allclose(known(u),[float(poly([r])) for r in z],atol=1.e-14)
        for floor in (0,2,4,7):
            for k in range(3):
                target=direct(z,k,floor)
                price=float(LIMIT*F(floor,GRID))
                actual=ceiling(u,price,k)["limit"]
                assert abs(actual-float(target))<1.e-13
                assert full_passive(u,price)[0]+1.e-13>=ceiling(u,price,0)["limit"]
                checks+=1
    print(checks,"archive ceilings and 40 current-signal integrals passed")


if __name__=="__main__":
    main()
