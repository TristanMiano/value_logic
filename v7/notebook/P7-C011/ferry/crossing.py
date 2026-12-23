"""Rational bounds for the unique switch of protecting district; no seeds."""
from functools import lru_cache
from fractions import Fraction as Q
from math import comb

P = Q(1, 5)
h = Q(2, 25)
r = Q(4, 25)
A = P * (1-h) / 2
SCALE = 10**11
Cs = (2, 10)


@lru_cache(None)
def direct(c, x):
    # The first c probabilities suffice even for the processed-call mean.
    p = r*x
    def prob(n, i):
        return comb(n, i) * p**i * (1-p)**(n-i)
    gross = (c-sum((c-i)*prob(100, i) for i in range(c))) / 100
    margin = r*sum(prob(99, i) for i in range(c)) - P*x
    return gross-P*x*x/2, gross/(P*x) if x else r/P, margin


def u(c, x):
    return direct(c, x)[0]


def m(c, x):
    return direct(c, x)[2]


def brackets(fn):
    # Find an enclosing pair for the zero of a strictly decreasing function.
    i, j = 0, SCALE
    while j-i > 1:
        k = (i+j)//2
        if fn(Q(k, SCALE)) > 0:
            i = k
        else:
            j = k
    a, b = Q(i, SCALE), Q(j, SCALE)
    assert fn(a) >= 0 >= fn(b)
    return a, b


@lru_cache(None)
def L(c, d):
    return brackets(lambda x: direct(c, x)[1]-x-d)


def p(c, x):
    return m(c, x) + h*m(12-c, x)


def slope(c, d0, d1):
    a, b = L(c, d1)[0], L(c, d0)[1]
    assert p(c, a) < 0 and m(c, a) < 0
    lo = -p(c, a) / (1+(d1-m(c, b)/P)/a)
    hi = -p(c, b) / (1+(d0-m(c, a)/P)/b)
    return lo, hi


def candidates(c, d):
    a, b = L(c, d)
    i, j = L(12-c, Q(0))
    assert p(c, a) < 0 and m(12-c, i) < 0
    def value(x, y):
        return u(c, x) + h*u(12-c, x) + (1-h)*u(12-c, y) - A*d*d
    return value(b, j), value(a, i)


def both(d):
    # Independent analytic upper bound using concavity of U_2 + U_10.
    x = Q(3763, 10000)
    upper = sum(u(c, x) for c in Cs) + abs(sum(m(c, x) for c in Cs))
    n = [L(c, Q(0))[0] for c in Cs]
    assert all(m(c, y) < 0 for c, y in zip(Cs, n))
    return h*upper + (1-h)*sum(u(c, y) for c, y in zip(Cs, n)) - 2*A*d*d


def run():
    d0, dm, d1 = map(Q, ('.05', '.09', '.14'))
    assert L(10, Q(0))[0]-L(2, Q(0))[1] > 2*d1
    assert (1-3*h)*L(2, Q(0))[0] > (1-h)*d1
    assert candidates(2, d0)[0] > both(d0)
    for a, b in [(d0, dm), (dm, d1)]:
        small = slope(2, a, b)[1]
        big = slope(10, a, b)[0]
        print('slope bounds', float(a), float(b), float(small), float(big))
        assert small < big
    dl, dh = map(Q, ('.09139166', '.09139168'))
    assert candidates(2, dl)[0] > candidates(10, dl)[1]
    assert candidates(2, dh)[1] < candidates(10, dh)[0]
    print('fee bounds', float(A*dl**2), float(A*dh**2))
    for c in Cs:
        print('schedule bounds', c, float(L(c, dh)[0]), float(L(c, dl)[1]))


if __name__ == '__main__':
    run()
