"""Setting-specific prices on parity and joint reports in two event-ready Bell runs."""
from csv import reader
from fractions import Fraction
from io import BytesIO, TextIOWrapper
from itertools import product
from zipfile import ZipFile

import numpy as np
from scipy.optimize import linprog, minimize
from scipy.stats import binom

from source_cache import read_source

ROOT = "https://data.4tu.nl/file/"
ARCHIVES = [
    ("delft_first.zip", "e8cf2991-3153-48ad-b67d-dfd7d7d97fd3/289c4850-6ed5-45a3-8b19-de8671f873a8",
     "c28eb0f075759aef620a0b2e00a70fd675ce712bc8214d11c103f5a3d29492c0"),
    ("delft_second.zip", "86781ed5-3d14-4ac1-89a9-5e5cddecd748/3ef090cd-4426-48e7-8e77-44d545491667",
     "876967e1cbe402b775d25392b773386325499b2343b18bf401d1825f2008a176"),
]


def tables(run):
    name, path, digest = ARCHIVES[run]
    counts = np.zeros((2, 4, 4), dtype=int)
    with ZipFile(BytesIO(read_source(name, ROOT + path, digest))) as archive:
        for member in (x for x in archive.namelist() if x.endswith(".txt")):
            if run == 0:
                starts, width = (5426350, 5425700), 52450
            else:
                starts = (5425300 if "new_detector" in member else 5426000, 5425100)
                width = 50000
            with TextIOWrapper(archive.open(member), encoding="ascii") as stream:
                for raw in reader(stream):
                    fields = list(map(int, raw[1:]))
                    t1, c1, t2, c2, a, b = fields[2:8]
                    plus = int(c1 == c2)
                    if plus and run == 0:
                        continue
                    w2 = (4000, 2500)[c2] if plus else width
                    if not (0 <= t1 - starts[c1] < width and
                            0 <= t2 - starts[c2] - 250000 < w2):
                        continue
                    if any(fields[12:14]) or any(0 < v <= 250 for v in fields[14:16]):
                        continue
                    x, y = [int(10620 < t <= 14320) for t in fields[10:12]]
                    # Apply the announced herald using only A's own setting.
                    x ^= a * plus
                    counts[plus, 2 * a + b, 2 * x + y] += 1
    return counts


def win_counts(counts):
    return np.array([sum(row[z] for z in range(4)
                         if (z // 2 ^ z % 2) == (i == 3)) for i, row in enumerate(counts)])


def response_matrix():
    cols = []
    for left0, left1, right0, right1 in product(range(2), repeat=4):
        left, right = (left0, left1), (right0, right1)
        mat = np.zeros((4, 4))
        for a, b in product(range(2), repeat=2):
            mat[2 * a + b, 2 * left[a] + right[b]] = 1
        cols.append(mat.flatten())
    return np.array(cols).T


def joint_distance(dist, weights):
    mat = response_matrix()
    # The final 16 variables each bound one absolute difference of probabilities.
    lhs = np.block([[mat, -np.eye(16)], [-mat, -np.eye(16)]])
    ans = linprog(np.r_[np.zeros(16), np.repeat(weights, 4) / 2],
                  A_ub=lhs, b_ub=np.r_[dist.flatten(), -dist.flatten()],
                  A_eq=[np.r_[np.ones(16), np.zeros(16)]], b_eq=[1])
    assert ans.success
    return ans.fun


def exceptional_budget(n, k, ordinary=.75):
    # A fixed cap on the number of rounds released before their settings are drawn.
    if k == 0:
        return 0
    return next(m for m in range(n) if binom.sf(k - m - 1, n - m, ordinary) >= .05)


def fitted_parities(counts):
    den, successes = counts.sum(axis=1), win_counts(counts)
    measured = successes / den
    def negative_log(q):
        return -(successes @ np.log(q) + (den - successes) @ np.log1p(-q)) / sum(den)
    # Enforce the complete parity polytope, including low-winning facets.
    forbidden = np.array([v for v in product(range(2), repeat=4) if sum(v) % 2 == 0])
    def slack(q):
        return np.abs(forbidden-q).sum(axis=1) - 1
    result = minimize(negative_log, np.full(4, .7), method="SLSQP",
                      bounds=[(.0001, .9999)] * 4, constraints={"type":"ineq", "fun":slack},
                      options={"ftol":1e-13, "maxiter":300})
    assert result.success and slack(result.x).min() > -1e-8
    return result.x, measured


def likelihood(name, q, counts):
    n, wins = counts.sum(axis=1), win_counts(counts)
    logloss = -(wins @ np.log(q) + (n-wins) @ np.log1p(-q))/sum(n)
    brier = (wins @ (1-q)**2 + (n-wins) @ q**2)/sum(n)
    print(name, np.round(q, 6), f"log-loss {logloss:.7f}, Brier {brier:.7f}")


def analyze():
    releases = [tables(i) for i in range(2)]
    first, second = [cube.sum(axis=0) for cube in releases]
    for label, table in (("first",first),("second-minus",releases[1][0]),
                         ("second-plus",releases[1][1]),("second normalized",second),
                         ("pooled normalized",first+second)):
        n, w = table.sum(axis=1), win_counts(table)
        rates = [Fraction(int(ai), int(bi)) for ai, bi in zip(w,n)]
        excess = max(Fraction(0), sum(rates) - 3)
        twirled = np.zeros((4,4))
        for i in range(4):
            for z in range(4):
                good = (z//2 ^ z%2) == (i==3)
                twirled[i,z] = float(rates[i] if good else 1-rates[i])/2
        raw = table / n[:,None]
        print(label, "wins/trials by setting", list(zip(w.tolist(), n.tolist())),
              "S", f"{float(2*sum(rates)-4):.6f}", "excess", f"{float(excess):.7f}")
        for weights in ((.25,)*4, (.1,.2,.3,.4)):
            expected = float(excess) * min(weights)
            assert abs(joint_distance(twirled, weights) - expected) < 1e-8
            print("  parity price", f"{expected:.7f}", "joint", f"{joint_distance(raw,weights):.7f}")
        # These intervals are illustrative fixed-horizon calculations; both sample sizes
        # and settings assumptions are needed for inferential use.
        w_tot, n_tot = int(sum(w)), int(sum(n))
        print("  fixed-n tail / least unexcluded exceptional budget",
              f"{binom.sf(w_tot-1,n_tot,.75):.6f}", exceptional_budget(n_tot,w_tot))
    assert (win_counts(first).sum(),first.sum(),win_counts(second).sum(),second.sum()) == (196,245,237,300)
    local, independent = fitted_parities(first)
    for name, q in (("symmetric table",np.full(4,.75)), ("ideal CHSH",np.full(4,np.cos(np.pi/8)**2)),
                    ("first-run mean",np.full(4,win_counts(first).sum()/first.sum())),
                    ("first-run local MLE",local), ("first-run context MLE",independent)):
        likelihood(name,q,second)


if __name__ == "__main__":
    analyze()
