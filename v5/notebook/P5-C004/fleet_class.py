"""Exact optimal split, arbitrary binary prefix files. Use assertions.

Use the pinned data and market in fleet.py. All optimizations in the proof
use rational comparisons. The ranks are recomputed from decimal strings.
"""
from fractions import Fraction as Q
from itertools import product
from hashlib import sha256
from functools import lru_cache
import sys
from zipfile import ZipFile
from io import BytesIO

import numpy as np

from fleet import Path, SOURCE, DIGEST, urlopen
from fleet_proof import sqrt_up

SCALE = 10000
N = 178
UNIT = 1712
TARGET = Q(6706, 10000)
PRICE = Q(2, 5)


def data(archive):
    raw = Path(archive).read_bytes() if archive else urlopen(SOURCE, timeout=45).read()
    with ZipFile(BytesIO(raw)) as z:
        buf = z.read("auto-mpg.data")
    assert sha256(buf).hexdigest() == DIGEST
    rows = [[Q(t.decode()) for t in line.split()[:7]] for line in buf.splitlines()
            if b'?' not in line.split()[:7]]
    old = [r for r in rows if r[6] <= 76]
    new = [r for r in rows if r[6] > 76]
    assert len(old)*8 == UNIT and len(new) == N
    p = [[5*UNIT//8+sum(int(r[j] > s[j])+int(r[j] >= s[j]) for s in old)
          for j in (2, 3, 1)] for r in new]
    y = [r[0] for r in new]
    return p, y


def centered(x):
    return [[N*u-sum(col) for u, col in zip(row, zip(*x))] for row in x]


def gain(data, group):
    x = centered(data)
    z = sum(sum(row[j] for i, row in enumerate(x) if group[i])**2
            for j in range(len(x[0])))
    k = sum(group)
    return Q(N*z, k*(N-k)*sum(t*t for row in x for t in row))


def binary(x, win):
    """Cover the three positive faces. Squared radius of any cell is 2."""
    a = np.array(x, dtype=np.int64)
    assert (a.sum(0) == 0).all() and np.abs(a).max() < 100000
    second = sum(v*v for row in x for v in row)
    assert all(type(v) is int for row in x for v in row)
    first = sum(win)

    @lru_cache(None)
    def good(v):
        assert max(map(abs, v)) < 2**20
        vals = (a@np.array(v, dtype=np.int64)).tolist()
        order = sorted(range(N), key=vals.__getitem__, reverse=True)
        rhs = TARGET.numerator*second*(sum(j*j for j in v)-2)
        lhs = N*TARGET.denominator
        total = hits = 0
        for k, i in enumerate(order[:-1], 1):
            total += vals[i]
            hits += int(win[i])
            score = total
            # If the unique forbidden unordered split is on top, the
            # adjacent swap gives the second best sum for that cardinality.
            if (k == first and hits == first) or (k == N-first and hits == 0):
                score += vals[order[k]]-vals[i]
            # Check only positive maxima. The complement reverses the sign.
            if score > 0 and score*score*lhs > rhs*k*(N-k):
                return False
        return True

    def cover(face, d, i, j):
        def point(s, t):
            v = [s, t]
            v.insert(face, d)
            return tuple(v)
        if all(good(point(i+h, j+l)) for h, l in product((0, 2), repeat=2)):
            return d
        return max(cover(face, 2*d, 2*i+h, 2*j+l) for h, l in product((0, 2), repeat=2))

    print("maximum dyadic denominator", max(cover(f, 1, -1, -1) for f in range(3)),
          "vertices", good.cache_info().currsize)


def cover_price(a, q, depth, step=700):
    # q is the table of point prices times SCALE**2.
    axes = [range(int(min(s)), int(max(s))+step, step) for s in a.T]
    points = np.array(list(product(*axes)), dtype=np.int64)
    assert max(np.max(np.abs(points)), np.max(np.abs(a))) < 100000
    assert np.max(np.abs(q)) < 10**10
    # All distances and sums of N positive parts below 10**14.
    peak = 0
    for i in range(0, len(points), 512):
        u = points[i:i+512]
        dist = sum((u[:, None, j]-a[None, :, j])**2 for j in range(3))
        b = np.maximum(q[None, :]-depth*(SCALE**2*2//5)-dist, 0)
        peak = max(peak, int(b.sum(1).max()))
    return Q(peak, N*SCALE**2)+Q(3*step**2, 4*SCALE**2)


def deeper(x):
    variance = Q(sum(v*v for row in x for v in row), N)
    q = sqrt_up(1/variance)  # increase squared norms of all conditional means
    a = np.array([[round(SCALE*q*v) for v in row] for row in x], dtype=np.int64)
    assert np.abs(a).max() < 100000
    v = Q(int((a*a).sum()), N*SCALE**2)
    err = 2*sqrt_up(v)/SCALE+Q(1, SCALE**2)
    # A price vector proposed by local exploration. Only its inequalities matter.
    centers = np.array([[-3230, -3650, -3670], [2920, 4820, 3280],
                        [10170, 9110, 11590]], dtype=np.int64)
    biases = np.array([67, 107, 123], dtype=np.int64)*10**6
    prices = (((a[:, None]-centers)**2).sum(2)+biases).min(1)
    for leaves in (2, 1):
        beta = prices if leaves == 2 else np.minimum(prices, 120000000)
        base = v+err-Q(int(beta.sum()), N*SCALE**2)
        first = cover_price(a, beta, 1)
        second = cover_price(a, beta, 2)
        result = base+first+leaves*second
        print("two-level leaves", leaves, "base, allowances, net bound",
              *map(float, (base, first, second, result)))
        assert result < TARGET-PRICE


def verify(archive=None):
    assert __debug__
    p, y = data(archive)
    win = [sum(row) >= 3750 for row in p]
    gross = gain(p, win)
    print("gross, fuel", float(gross), float(gain([[v] for v in y], win)))
    assert sum(win) == 56 and gross > TARGET
    for key in (True, False):
        k = win.count(key)
        m = [Q(sum(t for t, z in zip(col, win) if z == key), k*UNIT) for col in zip(*p)]
        mpg = sum(t for t, z in zip(y, win) if z == key)/k
        print(k, list(map(float, m)), "MPG", float(mpg))
        assert all(v > Q(77, 100) if key else v < Q(69, 100) for v in m)
    x = centered(p)
    binary(x, win)
    deeper(x)


if __name__ == "__main__":
    verify(*sys.argv[1:])
