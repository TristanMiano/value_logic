"""T270. Certify the exact one-check minimax value in C004 on a feasible range.

Python 3.13 with NumPy. Codex (GPT-6) P5-C005. Reuses the C004 mesh
verifier, and exclusion of one unordered split adapted to exact big integers.
"""
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import lcm
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "P5-C004"))
from fleet_class import N, SCALE, UNIT, PRICE, data, cover_price
from fleet_proof import sqrt_up

LOW = Q(215236624, 10**11)
HIGH = Q(215236625, 10**11)
LIMIT = Q(225, 1000)


def avg(x):
    return sum(x)/len(x)


def read(archive):
    table, y = data(archive)
    mu = [Q(sum(col), UNIT*N) for col in zip(*table)]
    x = [[Q(t, UNIT)-a for t, a in zip(row, mu)] for row in table]
    y = [u-avg(y) for u in y]
    s = Q(sum(t*t for row in x for t in row), N)
    var = avg([u*u for u in y])
    # The same candidate at either endpoint, selected by a rough projection.
    m = (LOW+HIGH)/2
    win = [sum((v+m*u)*j for v, j in zip(row, [25, 30, 30])) > Q(16, 10)
           for row, u in zip(x, y)]
    assert sum(win) == 49
    return x, y, s, var, mu, win


def shifted(x, y, a):
    return [[v+a*u for v in row] for row, u in zip(x, y)]


def stats(z, y, s, win):
    means = [[avg([v for v, c in zip(col, win) if c == k])
              for col in zip(*z)] for k in (0, 1)]
    gross = avg([sum(u*u for u in means[k]) for k in win])/s
    cov = -2*avg([avg(means[k])*v for k, v in zip(win, y)])
    return gross, cov, means


def binary(z, s, win):
    den = lcm(*(v.denominator for row in z for v in row))
    w = [[int(v*den) for v in row] for row in z]
    assert all(sum(col) == 0 for col in zip(*w))
    first = sum(win)

    @cache
    def certify(v):
        r = sum(t*t for t in v)-2
        if r <= 0:
            return False
        rhs = PRICE*s*den**2*r
        a = [sum(j*k for j, k in zip(row, v)) for row in w]
        order = sorted(range(N), key=a.__getitem__, reverse=True)
        total = hits = 0
        for k, i in enumerate(order[:-1], 1):
            total += a[i]
            hits += win[i]
            top = total
            if (k == first and hits == first) or (k == N-first and hits == 0):
                top += a[order[k]]-a[i]
            if top > 0 and top*top*rhs.denominator >= rhs.numerator*k*(N-k):
                return False
        return True

    def cover(face, d, i, j):
        assert d <= 2**16
        def point(a, b):
            v = [a, b]
            v.insert(face, d)
            return tuple(v)
        if all(certify(point(i+h, j+k)) for h, k in product((0, 2), repeat=2)):
            return d
        return max(cover(face, 2*d, 2*i+h, 2*j+k) for h, k in product((0, 2), repeat=2))

    level = max(cover(f, 1, -1, -1) for f in range(3))
    return level, certify.cache_info().currsize


def deep(z, s):
    enlargement = sqrt_up(1/s)
    a = np.array([[round(SCALE*v*enlargement) for v in row] for row in z],
                 dtype=np.int64)
    assert abs(a).max() < 100000
    variance = Q(int((a*a).sum()), N*SCALE*SCALE)
    err = 2*sqrt_up(variance)/SCALE+Q(1, SCALE*SCALE)
    assert variance+err < 2*PRICE
    prices = (80+30*(a.sum(axis=1) > 7000))*10**6
    assert max(prices) <= 3*PRICE*SCALE**2
    cap1 = cover_price(a, prices, 1)
    cap2 = cover_price(a, prices, 2)
    bound = variance+err-Q(int(prices.sum()), N*SCALE**2)+cap1+2*cap2
    assert bound < -Q(5, 1000)
    return [float(v) for v in (variance, err, cap1, cap2, bound)]


def verify(archive=None):
    x, y, s, var, mu, win = read(archive)
    b0 = 2*(1-avg(mu))
    end = Q(3, 10000)
    def equation(a, l):
        b = b0-2*l
        return 6*l*b*(1-b)-(2*b-1)*(a*s+3*l*l)
    assert Q(1, 2) < b0-2*end < b0 < Q(3, 5)
    assert equation(LIMIT, end) > 0
    for a in (LOW, HIGH):
        z = shifted(x, y, a)
        gross, cov, means = stats(z, y, s, win)
        assert (gross > PRICE if a == LOW else gross < PRICE)
        assert cov > 0 and LIMIT*s+3*end**2 < 3*LOW*cov
        for row in means+[[Q(0)]*3]:
            assert all(Q(1, 2) < t+u < 1-end for t, u in zip(row, mu))
        print("shift", a, "winning surplus", float(gross-PRICE),
              "cov", float(cov), "projection", binary(z, s, win))
        print("long files", deep(z, s))
    for floor in (Q(1, 10), Q(1, 5), LIMIT):
        lo, hi = Q(0), end
        for _ in range(60):
            mid = (hi+lo)/2
            if equation(floor, mid) > 0:
                hi = mid
            else:
                lo = mid
        bmin, bmax = b0-2*hi, b0-2*lo
        cmin, cmax = (floor*s+3*lo**2)/(3*HIGH), (floor*s+3*hi**2)/(3*LOW)
        lower = cmin*cmin/(bmin*(1-bmin)*var)
        upper = cmax*cmax/(bmax*(1-bmax)*var)
        assert lower <= upper and upper-lower < Q(1, 10**10)
        print("floor", floor, "intercept", float(lo), "check mean", float(bmin),
              "binary share", float(cmin/cov),
              "gain bounds", float(lower), float(upper))
        if floor == Q(1, 10):
            assert Q(1691407, 10**9) < lower <= upper < Q(1691408, 10**9)


if __name__ == "__main__":
    assert __debug__
    verify(*sys.argv[1:])
