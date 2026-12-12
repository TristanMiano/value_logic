"""Exploratory replacement contracts with opposite clients. P5-C001.
Usage: python weather_defaults.py [local-zip]. Codex (GPT-6.3 Astra).
"""
import sys

import numpy as np
from scipy.optimize import linprog

from weather_panel import S, load, scores, groups

L, U = -16., 16.


def bounds(price, fee, present):
    # Gross gains at zero or at maximum cannot be read from the purchase policy.
    x = np.clip(np.asarray(price), 0, fee)
    low = np.where(present & (x > 1e-11), x, -np.inf)
    high = np.where(present & (x < fee - 1e-11), x, np.inf)
    return low, high


def interval(x, y, fee, plus, minus, cost=S, validate=False):
    a, b = bounds(x, fee, plus)
    c, d = bounds(y, fee, minus)
    low = max(L, np.max(cost + a - d), np.max(L + (U - L) * a / (U - cost)))
    high = min(U, np.min(cost + b - c), np.min(U - (U - L) * c / (cost - L)))
    assert low <= high + 1e-9
    if validate:
        # Independent feasibility check. Variables giving mean and service value F_j.
        # V+ = F_j, V- = F_j - (mean - s_j).
        n = len(cost)
        eye = np.eye(n + 1)
        obj = eye[0]
        A, z = [], []
        for i, s in enumerate(cost):
            f = eye[i + 1]
            for v, limit in ((f, b[i]), (-f, -a[i]), (f - obj, d[i] - s),
                             (obj - f, s - c[i]),
                             (f - (U - s) / (U - L) * obj, -L * (U - s) / (U - L)),
                             (-f + (s - L) / (U - L) * obj, U * (s - L) / (U - L))):
                if np.isfinite(limit):
                    A.append(v)
                    z.append(limit)
        for sign, target in ((1, low), (-1, high)):
            res = linprog(sign * obj, A, z, bounds=[(L, U)] + [(None, None)] * n)
            assert res.success and abs(res.x[0] - target) < 1e-8
    return low, high


def parity(group):
    x, y, d, value = scores(group)
    base = (x[:, None] > S)
    plus = np.mean(base * (y[:, None] - S), axis=0)
    minus = np.mean(~base * (S - y[:, None]), axis=0)
    assert np.allclose(plus - minus + S, y.mean())
    assert np.allclose(np.where(S > 0, plus, minus), value.mean(0))
    return plus, minus, y.mean()


DESIGNS = {"baseline": (4., S > 0, S < 0),
           "plus": (4., True, False),
           "both": (4., True, True),
           "away": (4., abs(S) > 4, abs(S) > 4),
           "cheap": (1., True, True),
           "uncapped": (32., True, True)}


def compare(panel, lead):
    rows = [(parity(a), parity(b)) for _, a, b in groups(panel, lead)]
    print("lead, n", lead, len(rows))
    for t in [0, 1]:
        print("train" if not t else "test")
        for tag, (fee, plus, minus) in DESIGNS.items():
            table = []
            for i, pair in enumerate(rows):
                x, y, m = pair[t]
                lo, hi = interval(x, y, fee, plus, minus, validate=i < 3)
                assert lo <= m + 1e-9 and m <= hi + 1e-9
                interior = np.minimum.reduce([x, fee - x, y, fee - y])
                margin = np.where(plus & minus, interior, -np.inf)
                table.append([hi - lo, (margin > 1e-11).sum(), (margin > .25).sum(),
                              ((hi + lo)/2 - pair[1][2]) ** 2])
            width, count, strong, err = np.array(table).T
            print(f"{tag:9} exact={(width < 1e-10).sum():3} "
                  f"mean_width={width.mean():6.3f} median={np.median(width):6.3f} "
                  f"interior={(count>0).sum():3} strong={(strong>0).sum():3} "
                  f"jobs={int(count.sum()):4} strong_jobs={int(strong.sum()):4} "
                  f"midpoint_RMSE={np.sqrt(err.mean()):.4f}")


def discrepancy_check():
    # Check near-extremal alternative policies against the analytic distance
    # by enumerating the endpoints and all kinks of the piecewise linear objective.
    rng = np.random.Generator(np.random.PCG64(5529))
    s, p, q, f = rng.random((4, 100000))
    a = -(1-p)*s + f * (p*(1-s) + (1-p)*s)
    x, y = np.maximum(0., a), np.maximum(0., a - p + s)
    k = s + x - y
    h = np.minimum(x, np.maximum(k-q, 0)) + np.minimum(y, np.maximum(q-k, 0))
    low, high = -(1-q)*s, q*(1-s)
    tests = [low, high, x, q-s, q-s+y, s*0]
    v = np.clip(np.stack(tests), low, high)
    gap = np.abs(np.maximum(0, v) - x) + np.abs(np.maximum(0, v-q+s) - y)
    assert np.max(np.abs(h - gap.min(axis=0))) < 1e-12
    print("discrepancy profiles verified", len(p))


if __name__ == "__main__":
    discrepancy_check()
    src = load(sys.argv[1] if len(sys.argv) > 1 else None)
    for days in (4, 2):
        compare(src, days)
