"""Integer verification of a common fuel decoder for all binary prefix codes.

The only input is the pinned UCI archive used by fleet.py. Use Python without -O.
This is a reproducible bound on the finite population, not a confidence estimate.
"""
from fractions import Fraction as Q
from itertools import product
from math import isqrt
import sys
import numpy as np

from fleet import DIGEST, SOURCE, Path, BytesIO, ZipFile, hashlib, urlopen

DEN = 10000
C = Q(2, 5)
W = Q(5, 6)
SLOPE = 26


def mean(x):
    return sum(x) / len(x)


def sqrt_up(q):
    return Q(isqrt(q.numerator * 10**24 // q.denominator)+1, 10**12)


def bounds(archive=None):
    raw = Path(archive).read_bytes() if archive else urlopen(SOURCE, timeout=45).read()
    with ZipFile(BytesIO(raw)) as z:
        data = z.read("auto-mpg.data")
    assert hashlib.sha256(data).hexdigest() == DIGEST
    table = [[Q(v.decode()) for v in line.split()[:7]]
             for line in data.splitlines() if b"?" not in line.split()[:7]]
    early = [r for r in table if r[6] <= 76]
    late = [r for r in table if r[6] > 76]
    assert len(early) == 214 and len(late) == 178

    def prob(x, j):
        wins = sum(int(x > r[j])+int(x >= r[j]) for r in early)
        return Q(5, 8)+Q(wins, 8*len(early))

    p = [[prob(row[j], j) for j in [2, 3, 1]] for row in late]
    mu = [mean(c) for c in zip(*p)]
    y0 = mean([r[0] for r in late])
    y = [r[0]-y0 for r in late]
    x = [[a-b for a, b in zip(row, mu)] for row in p]
    s = mean([sum(j*j for j in r) for r in x])
    t = mean([u*u for u in y])
    nu = W*s/t
    assert 1-3*SLOPE*SLOPE*nu > 0
    xi = sqrt_up(1/s)
    zeta = sqrt_up(1/(s*(1-3*SLOPE*SLOPE*nu)))
    print("mean mpg", y0, "means", mu, "s, t", s, t)
    # Both orthogonal components enlarged away from zero by rational factors.
    # No square roots in the downstream inequalities.
    w = [[xi*(v-mean(row))+zeta*(mean(row)+nu*SLOPE*u) for v in row]
         for row, u in zip(x, y)]
    assert all(sum(column) == 0 for column in zip(*w))
    return np.array([[round(a*DEN) for a in row] for row in w], dtype=np.int64)


def binary(q, mesh=9):
    # Maximize each rational direction by taking the k largest projections.
    n = len(q)
    peak = Q(0)
    values = range(-mesh, mesh+1)
    assert 3*mesh*np.abs(q).max() < 10**8
    for v in product(values, repeat=3):
        if max(map(abs, v)) != mesh or v < (0, 0, 0):
            continue
        a = sorted((q @ np.array(v, dtype=np.int64)).tolist(), reverse=True)
        total, subtotal = sum(a), 0
        scale = n*n*DEN*DEN*sum(s*s for s in v)
        for k, z in enumerate(a[:-1], 1):
            subtotal += z
            num, den = (n*subtotal-k*total)**2, scale*k*(n-k)
            if num*peak.denominator > den*peak.numerator:
                peak = Q(num, den)
    # Cosine squared of each approximating direction is at least this much.
    return peak/(1-Q(1, 2*mesh*mesh))


def trimmed(q, step=700):
    # On any grid box a convex function minus the squared norm is bounded
    # by its maximum at the vertices plus the squared half-diagonal.
    axes = [range(int(min(a)), int(max(a))+step, step) for a in q.T]
    vertices = np.array(list(product(*axes)), dtype=np.int64)
    count = C*DEN*DEN
    assert count.denominator == 1 and len(q) == 178
    assert max(np.abs(vertices).max(), np.abs(q).max()) < 100000
    # Each squared coordinate is below 4e10, each sum below 178*3*4e10.
    peak = 0
    for start in range(0, len(vertices), 512):
        net = vertices[start:start+512]
        distances = sum((q[None, :, i]-net[:, None, i])**2 for i in range(3))
        score = np.maximum(0, int(count)-distances).sum(axis=1)
        peak = max(peak, int(max(score)))
    return Q(peak, len(q)*DEN**2)+Q(3*step*step, 4*DEN*DEN)


def verify(archive=None):
    assert __debug__
    q = bounds(archive)
    total = Q(int((q*q).sum()), len(q)*DEN*DEN)
    err = Q(1, DEN)  # sqrt(3)/(2*DEN) < 1/DEN
    allowance = 2*sqrt_up(total)*err+err**2
    first = binary(q)
    correction = trimmed(q)
    profits = (first-C+allowance, total-2*C+correction+allowance)
    print("rounded energy", float(total), "rounding allowance", float(allowance))
    print("one bit", float(first), "trimmed bonus", float(correction))
    print("upper bounds on net minus 5/6 fuel credit", [float(u) for u in profits])
    assert max(profits) < 0
    return profits


if __name__ == "__main__":
    verify(*(sys.argv[1:]))
