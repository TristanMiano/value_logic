"""Small arithmetic and grouping checks for T276, T279. No optimizer assumed."""
from fractions import Fraction as F
from itertools import product
from math import factorial


def exp_bounds(x):
    # x in [0,2]. Bound the tail from term 31 by a geometric series.
    assert 0 <= x <= 2
    lo = sum(x**i / factorial(i) for i in range(31))
    return lo, lo + x**31 / factorial(31) / (1 - x / 32)


def log_bounds(x):
    # log((1+t)/(1-t)) by integration of the geometric series
    t = (x - 1) / (x + 1)
    assert 0 <= t <= F(1, 3)
    lo = sum(2*t**i / i for i in range(1, 40, 2))
    return lo, lo + 2*t**41 / 41 / (1-t*t)


def tanh(x):
    a, b = exp_bounds(2*x)
    return (a-1)/(a+1), (b-1)/(b+1)


def log_cosh(x):
    a, b = exp_bounds(x)
    return log_bounds((a+1/a)/2)[0], log_bounds((b+1/b)/2)[1]


def rate(p):
    t, u = tanh(F(1, 2))
    v, w = tanh(F(1))
    bl, bh = (1-p*u)/(2*w), (1-p*t)/(2*v)
    assert 0 < bl <= bh < 1-p
    j, k = log_cosh(F(1, 2))
    l, m = log_cosh(F(1))
    y, z = log_bounds(F(2))
    return (F(1, 2)-p*k-bh*m)/z, (F(1, 2)-p*j-bl*l)/y


a, b = rate(F(1, 10))
c, d = rate(F(2, 5))
assert F('.31214751') < a <= b < F('.31214753')
assert F('.31712023') < c <= d < F('.31712025')
assert F('.00497271') < c-b <= d-a < F('.00497273')
print("T279 gap strictly inside (.00497271, .00497273)")


def saving(assign, m):
    # File is uniform over anonymous classes. Integrate both singleton and address.
    n = len(assign)
    gain = F(0)
    for group in range(m):
        size = assign.count(group)
        if size:
            for a in range(n):
                post = F(int(assign[a] == group), size)
                gain += F(size, n*n)*(post-F(1, n))**2
    return gain


for n, m in [(2, 3), (4, 2), (4, 3), (4, 5), (8, 2), (8, 3)]:
    opt = max(saving(x, m) for x in product(range(m), repeat=n))
    assert opt == F(min(m,n)-1, n*n)
    print(n, m, opt)
