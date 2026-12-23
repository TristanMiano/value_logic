"""One bounded claim, Codex (GPT-6), P7-C012. No data or trained agents.

The example uses exact rational arithmetic. A separate LP chooses a payout
for every leaf of a five-symbol tree, independent of the proposed form.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb
import warnings

import numpy as np
from scipy.optimize import linprog, OptimizeWarning


def prices(n, ratio, cap=F(1), equal_bills=False):
    if equal_bills:
        return 1, F(0), cap*(1-(1-ratio)**n)
    p = (1+ratio)/2
    a = [F(comb(n, k), 2**n) for k in range(n+1)]
    b = [comb(n, k)*p**k*(1-p)**(n-k) for k in range(n+1)]
    start = next(k for k in range(n+1) if b[k] > a[k])
    return start, cap*sum(a[start:]), cap*sum(b[start:])


X = np.linspace(-1, 1, 5)


def laws(cash_only, equal_bills, ratio):
    # Extremes of a probability simplex subject to one conditional mean
    # equality/inequality, or just a known zero difference.
    unit = np.eye(len(X))
    if equal_bills and not cash_only:
        return [unit[2]]
    mean = float(ratio) if cash_only else 0.
    rows = [unit[j] for j, x in enumerate(X)
            if x == mean or (cash_only and x > mean)]
    for i, j in combinations(range(len(X)), 2):
        if X[i] < mean < X[j]:
            weight = (X[j]-mean)/(X[j]-X[i])
            rows.append(weight*unit[i]+(1-weight)*unit[j])
    return rows


def direct_lp(n, ratio, equal_bills):
    """Maximize minimum cash price minus maximum calibrated price.

    Every interior node carries two price bounds. Each leaf carries one
    common payout. Impose every conditional distribution at each node.
    """
    k = len(X)
    inner = (k**n-1)//(k-1)
    length = 2*inner+k**n
    constraints = []
    obj = np.zeros(length)
    for cash in (False, True):
        def idx(j):
            return j+inner*cash if j < inner else inner+j
        sign = 1.-2.*cash
        obj[idx(0)] = sign
        dist = laws(cash, equal_bills, ratio)
        for node in range(inner):
            children = [idx(k*node+j+1) for j in range(k)]
            for probs in dist:
                row = np.zeros(length)
                row[idx(node)] = -sign
                row[children] = sign*probs
                constraints.append(row)
    sol = solve(obj, A_ub=constraints, b_ub=np.zeros(len(constraints)))
    return -sol.fun


def path_check():
    """Compare the formula with direct optimization over entire joint laws.

    Signals are match / mismatch only. Values inside the announced interval
    need not be disclosed. No independence or stationarity imposed.
    """
    M = 2.
    cases = [
        (0., 0., (.2, .3, -.1)),
        (.36, .36, (.45, .45)),
        (.31, .36, (.17, .44, .32)),
        (-.1, .1, (.11, -.72, 1.2, -.45)),
        (-.1, .1, (.0, .1, -.1)),
    ]
    for a, b, bids in cases:
        values = sorted(set([-M, a, b, M]))
        paths = np.array(list(product(values, repeat=len(bids))))
        match = (a <= paths) & (paths <= b)
        through = np.ones(len(paths), bool)
        eq = [through.astype(float)]
        survive = 1.
        for t, bid in enumerate(bids):
            eq.append(through*(paths[:, t]-bid))
            through &= match[:, t]
            survive *= 1-max(0., (bid-b)/(M-b), (a-bid)/(a+M))
        sol = solve((~through).astype(float), A_eq=eq, b_eq=[1.]+[0.]*len(bids))
        assert abs(sol.fun-(1-survive)) < 1e-9
    print("5 joint-law checks matched")
    m, fee, face, premium, M = map(F, (".36", ".45", "1.64", ".08", "2"))
    assert min(fee-premium-m, fee-premium+face-M) == F(".01")
    prob = 1-(1-(fee-m)/(M-m))**2
    assert F(".25")*prob > F(".025")
    print("minimum mismatch probability", float(prob))


def solve(obj, **kwargs):
    with warnings.catch_warnings():
        warnings.filterwarnings("ignore", message="Unrecognized options detected.*",
                                category=OptimizeWarning)
        sol = linprog(obj, bounds=(0, 1), method="highs", options={"threads": 1}, **kwargs)
    assert sol.success, sol.message
    return sol


def main():
    path_check()
    for ratio in (F(1, 10), F(1, 2), F(9, 10)):
        for equal in (False, True):
            for n in (1, 2, 3):
                _, lo, hi = prices(n, ratio, equal_bills=equal)
                assert abs(direct_lp(n, ratio, equal)-float(hi-lo)) < 1e-9
    print("18 conditional-law programs matched")
    for equal, first in ((True, 2), (False, 16)):
        for n in range(1, first+1):
            count, lo, hi = prices(n, F(1, 10), F(1, 4), equal)
            assert (hi-lo > F(4, 100)) == (n == first)
            if n in (1, first-1, first):
                print("equal bills" if equal else "equal means",
                      n, "trigger", count, "quotes", float(lo), float(hi),
                      "gap", float(hi-lo), "fee", float((hi+lo)/2))


if __name__ == "__main__":
    main()
