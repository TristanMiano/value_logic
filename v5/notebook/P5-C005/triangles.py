"""Two actual checks, T260. Exact interval proof in rational arithmetic.
Codex (GPT-6), P5-C005. No search tolerances or binary floats in the proof.
"""
from fractions import Fraction as Q
from functools import cache

B = Q(19, 20)
LOW = Q(1189, 10000)
HIGH = Q(1191, 10000)
# (surplus fraction of one block, dual penalty)
LINES = [(Q(0), Q(55, 100)), (Q(38, 100), Q(2, 10)), (Q(72, 100), Q(7, 100))]


def log_upper(y):
    # log y = 2 atanh((y-1)/(y+1))
    x = (y-1)/(y+1)
    return 2*atanh_bounds(x)[1]


@cache
def atanh_bounds(x):
    n = 18
    a = sum(x**(2*k+1)/(2*k+1) for k in range(n))
    tail = abs(x)**(2*n+1)/(2*n+1)/(1-x*x)
    return a-tail, a+tail


def basic():
    assert atanh_bounds(Q(3, 4))[0] > B > atanh_bounds(Q(7, 10))[1]
    # Posterior probabilities (1+3m)/4 and three copies of (1-m)/4
    m = Q(866, 1000)
    kl = ((1+3*m)*log_upper(1+3*m)+3*(1-m)*log_upper(1-m))/4
    assert 3*B*m*m/2-kl > LOW
    for _, lam in LINES:
        assert lam <= B and lam <= 2*Q(7, 10)**2


# Tangent lower bounds for k(s)=atanh(sqrt(s))**2/(2*B)+log(1-s)/2.
# The omitted terms are positive. Coefficients follow by differentiation.
COEFF = tuple((sum(Q(1, 2*j+1) for j in range(n))/B-1)/(2*n)
              for n in range(1, 17))
assert min(COEFF) > 0


@cache
def tangent(s):
    t = sum(c*s**i for i, c in enumerate(COEFF))
    u = sum((i+1)*c*s**i for i, c in enumerate(COEFF))
    return t*s, u


@cache
def log1p_upper(x):
    assert 0 <= x < 1
    return sum((-1)**i*x**(i+1)/(i+1) for i in range(15))


def upper(p, q, z, v):
    # Concave log at lower left. Convex costs at the same corner.
    k, kp = tangent(p*p)
    l, lp = tangent(z)
    base = log1p_upper(p*z)-k-2*l
    return base+max((a*b-p*z)/(1+p*z)-2*p*kp*(a-p)-2*lp*(b-z)
                    for a in (p, q) for b in (z, v))


def verify(p, q, z, v):
    # Check only F>0. Below this p, p*z <= (1/B-1)*z <= 2*k(z).
    if q <= 1/B-1:
        return True
    f = upper(p, q, z, v)
    if f > HIGH:
        return False
    r = (p+z)/(1+p*z)
    left = max(0, atanh_bounds(p)[0]/B)
    right = min(1, atanh_bounds(q)[1]/B)
    if left > right:
        return True
    for t, lam in LINES:
        if f <= t*LOW:
            continue
        # Concavity in h**2 at fixed lower reference correlation.
        pen = min(lam*h*h*(r*r-lam*h*h/2) for h in (left, right))
        if (f-t*LOW)**2 > (1-t)*LOW*pen:
            return False
    return True


def subdivide():
    stack = [(Q(0), Q(3, 4), Q(0), Q(9, 16), 0)]
    leaves, deepest = 0, 0
    while stack:
        p, q, z, v, depth = stack.pop()
        if verify(p, q, z, v):
            leaves += 1
            deepest = max(deepest, depth)
            continue
        assert depth < 24, (p, q, z, v)
        a, b = (p+q)/2, (z+v)/2
        stack.extend((x, y, r, s, depth+1)
                     for x, y in [(p, a), (a, q)] for r, s in [(z, b), (b, v)])
    print("verified rectangles", leaves, "max depth", deepest)


if __name__ == "__main__":
    assert __debug__
    basic()
    subdivide()
    for (t, lam), share in zip(LINES, [Q(90, 100), Q(90, 100), Q(98, 100)]):
        a = LOW*(2*share-1-t)/lam
        print("fraction, penalty, mean, guaranteed gain", share, lam, a, a*a, float(a*a))
