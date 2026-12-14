"""Exact tests of T325's marginal identity on tied, discrete laws."""
from itertools import combinations
from sympy import Matrix, Rational
from math import prod


def check(rows, full_only=False):
    # Rows are points with integer frequencies. For a generic fixed
    # direction, count the simplices hit by an infinitesimal step.
    # Check the stronger directional version on these finite laws.
    x = Matrix([v for v,f in rows]).T
    p = Matrix([f for v,f in rows])
    d = len(rows[0][0])
    assert x*p == Matrix.zeros(d,1)
    contrasts = x.col_join(Matrix([[1]*len(p)]))
    values = []
    for sign in [-1,1]:
        direction = Matrix([sign*37**j for j in range(d)]+[0])
        found = [0]*len(p)
        mass = 0
        for group in combinations(range(len(p)),d+1):
            a = contrasts[:,list(group)]
            v = abs(a.det())
            if v==0:
                continue
            w = a.inv()[:,d]
            if min(w)<0:
                continue
            step = a.inv()*direction
            assert all(t or r for t,r in zip(w,step))
            if any(t==0 and r<0 for t,r in zip(w,step)):
                continue
            if full_only and min(w)==0:
                continue
            weight = prod(p[j] for j in group)*v
            mass += weight
            for j,share in zip(group,w):
                found[j]+=share*weight
        assert mass>0 and sum(found)==mass
        assert Matrix(found)*sum(p)==mass*p
        values.append(mass)
    assert values[0]==values[1]
    print("dimension, points, unordered mass",d,len(rows),mass)


if __name__=="__main__":
    check([([-1],2),([0],4),([2],1)])
    check([([1,0],1),([0,1],1),([-1,0],1),([0,-1],1)])
    check([([1,2],2),([-2,-1],2),([2,-2],1)],True)
    for d in (2,3,4):
        eye=Matrix.eye(d)
        a=[(list(sign*eye[:,j]),j+1) for j in range(d) for sign in (-1,1)]
        check(a+[([0]*d,1),([1]*d,1),([-1]*d,1)])
    # Paired price law is atom zero and either sign times uniform(0,1).
    mean=Rational(2,9)+Rational(4,9)/4
    square=Rational(2,9)*Rational(7,6)+Rational(4,9)/12
    assert mean**2/square==Rational(3,8)
