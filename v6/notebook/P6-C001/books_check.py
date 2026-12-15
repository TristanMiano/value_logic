"""Exact check of the weighted equal-lottery identity, including atoms."""
from itertools import combinations
from math import prod, factorial
import sympy as sp


def augmented(x):
    return sp.ones(x.rows,1).row_join(x)


def result(h,p,w):
    a=augmented(h)
    d=a.cols
    n=d+1
    W=sp.diag(*w)
    gram=a.T*W*a
    rhs=p.T*W*p-(p.T*W*a)*gram.inv()*(a.T*W*p)
    second=sp.zeros(p.cols,p.cols)
    total=0
    # Repeated support points have identical answers and give
    # zero dependence-weighted score but can carry positive volume.
    # Count all distinct cases for the numerator. For the
    # denominator count repeated cases by deleting one row.
    for index in combinations(range(h.rows),n):
        b=a[list(index),:]
        c=sp.Matrix([(-1)**i*b[[k for k in range(n) if k!=i],:].det() for i in range(n)])
        assert c.T*b==sp.zeros(1,d)
        assert (c.T*c)[0]==(b.T*b).det()
        z=c.T*p[list(index),:]
        second+=factorial(n)*prod(w[i] for i in index)*z.T*z
        if any(c):
            assert sum(max(0,i) for i in c)==sum(max(0,-i) for i in c)
    for index in combinations(range(h.rows),d):
        total+=n*factorial(d)*prod(w[i] for i in index)*a[list(index),:].det()**2
    assert total==factorial(n)*gram.det()
    assert second/total==rhs
    return rhs


if __name__=="__main__":
    h=sp.Matrix([[0,0],[1,0],[1,1],[2,1],[-1,3],[0,2]])
    y=sp.Matrix([[0,0],[1,0],[1,1],[3,1],[-1,2],[0,1]])
    w=[sp.Rational(i,21) for i in range(1,7)]
    r=result(h,y,w)
    assert r==result(h*sp.Matrix([[1,7],[-2,1]])+sp.ones(*h.shape),y,w)
    assert result(h,h,w)==sp.zeros(2)
    print("residual covariance",r)
    # Even perfect value mixtures cannot exclude an extra bit.
    h=sp.Matrix([[-1,1],[-1,-1],[1,1],[1,-1]])
    v=h[:,0]
    w=[sp.Rational(1,4)]*4
    assert result(h,v,w)==sp.zeros(1)
    assert result(v,h,w)==sp.diag(0,1)
    print("exact computations passed")
