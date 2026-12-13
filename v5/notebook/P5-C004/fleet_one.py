"""One check decision, hence no requirement for repeats, identities or baselines.

Integers for the finite certificate and floating point for the observed examples.
"""
import sys
import numpy as np
from fractions import Fraction as Q

from fleet_class import data, centered, UNIT, N, SCALE
from fleet_proof import sqrt_up, binary, trimmed
import fleet


def proof(archive):
    p, y = data(archive)
    x = [[Q(v, UNIT*N) for v in row] for row in centered(p)]
    y = [v-sum(y)/N for v in y]
    s = Q(sum(v*v for row in x for v in row), N)
    t = sum(v*v for v in y)/N
    xi = sqrt_up(1/s)
    for a, l, h, limit in [(Q(24, 10000), Q(18, 100), Q(35, 100), Q(1866, 1000)),
                            (Q(23, 10000), Q(0), Q(1, 2), Q(5259, 1000))]:
        w = [[round(SCALE*xi*(v+a*u)) for v in row] for row, u in zip(x, y)]
        w = np.array(w, dtype=np.int64)
        assert np.abs(w).max() < 100000
        v = Q(int((w*w).sum()), N*SCALE**2)
        err = 2*sqrt_up(v)/SCALE+Q(1, SCALE**2)
        tail = sum(max(l-(1-Q(j, UNIT)), (1-Q(j, UNIT))-h, 0)**2
                   for row in p for j in row)/(N*s)
        factor = 6*a*(h-l)*sqrt_up(t)/s
        first = binary(w)-Q(2, 5)+tail+err
        deep = v+trimmed(w)-Q(4, 5)+tail+err
        print(l, h, "multiplier, correction, signed upper prices",
              *map(float, (factor, tail, first, deep)))
        assert max(first, deep) <= 0 and factor <= limit


def illustrate(archive):
    raw, p, y, n = fleet.load(archive)
    x = p[:, 1:4]
    ys = (y[n:]-y[n:].mean())/y[n:].std()
    for title, table, cut in [("frozen", x, n), ("optimum", x[n:], N)]:
        group = (fleet.lloyd(table, cut) if title == "frozen" else
                 np.rint(table*UNIT).sum(1) >= 3750)
        means = fleet.means(table, group, cut)
        r = 1-means[group.astype(int)][-N:]
        s = x[n:].var(axis=0).mean()
        profit = 1-((1-r-x[n:])**2).mean()/s-.4
        print(title, "net", profit, "means", means)
        for l, h, c in [(.18, .35, 1.866), (0, .5, 5.259), (.23, .31, None)]:
            b = np.clip((r-l)/(h-l), 0, 1).mean(axis=1)
            cov = (ys*b).mean()
            v = b.mean()*(1-b.mean())
            best = cov**2/v if v else 0.
            if c:
                alpha = profit/c
                print("range", l, h, "signal", cov, "guarantee", 4*alpha**2,
                      "common", 8*alpha*cov-4*alpha**2, "calibrated", best)
                assert cov >= alpha
            else:
                print("range", l, h, "calibrated", best)


def verify(archive=None):
    assert __debug__
    proof(archive)
    illustrate(archive)


if __name__ == "__main__":
    verify(*sys.argv[1:])
