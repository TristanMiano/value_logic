"""Independent finite checks for later threshold questions and theory switching."""

from fractions import Fraction as F
from itertools import product

import numpy as np
from scipy.optimize import linprog


def nearest(threshold, cuts):
    return min(abs(threshold - c) for c in cuts)


def threshold_guarantees():
    for count in range(2, 10):
        k = count - 1
        h = F(1, 2*k+1)
        sites = [h*j for j in range(1, 2*k+1)]
        cuts = [[F(0), *sites[p::2], F(1)] for p in (0, 1)]
        # On each interval of the combined breakpoints the averaged loss is
        # affine. Its exact supremum is among these endpoints.
        breaks = {c for row in cuts for c in row}
        breaks |= {(a+b)/2 for row in cuts for a, b in zip(row, row[1:])}
        worst = max(sum(nearest(t, row) for row in cuts)/2 for t in breaks)
        assert worst == F(1, 4*count-2)
        assert all(sum(nearest(t, row) for t in sites)/len(sites) == worst for row in cuts)
    print("Two shared calibrations: exact worst risks for K=2..9 pass.")


def arbitrary_encoders(count):
    # Under the adversarial thresholds the uniform physical reading is in one
    # of 2K-1 equal-mass regions. Enumerate all maps from regions to messages
    # (modulo label renaming), including non-monotone and unused-message cases.
    n = 2*count-1
    losses = set()
    maps = 0
    for tail in product(range(count), repeat=n-1):
        mapping = (0, *tail)
        if any(val > 1+max(mapping[:i]) for i, val in enumerate(mapping) if i):
            continue
        maps += 1
        row = []
        for cut in range(1, n):
            error = 0
            for label in set(mapping):
                left = mapping[:cut].count(label)
                right = mapping[cut:].count(label)
                error += min(left, right)
            row.append(error)
        losses.add(tuple(row))
    risk = np.array(sorted(losses), dtype=float)/n
    # Optimize the adversary's probability weights, constrained by all codes.
    obj = np.r_[np.zeros(n-1), -1.]
    sol = linprog(obj, A_ub=np.c_[-risk, np.ones(len(risk))], b_ub=np.zeros(len(risk)),
                  A_eq=[np.r_[np.ones(n-1), 0.]], b_eq=[1])
    assert sol.success and abs(-sol.fun-1/(4*count-2)) < 1e-9
    print(f"K={count}: {maps} arbitrary finite partitions, {len(risk)} loss vectors; "
          f"game value {-sol.fun:.7f}")


def installed_cost(alpha, gamma, d, s, policy):
    # policy[state] says whether to switch, state=0 for matched, 1 for unmatched.
    row, cost = [], []
    for state, switch in enumerate(policy):
        unmatched = state ^ switch
        stay_match = alpha if unmatched else 1-alpha
        row.append((stay_match, 1-stay_match))
        cost.append(s*switch + d*unmatched)
    a, b = 1-gamma*row[0][0], -gamma*row[0][1]
    c, e = -gamma*row[1][0], 1-gamma*row[1][1]
    det = a*e-b*c
    return ((cost[0]*e-b*cost[1])/det, (a*cost[1]-c*cost[0])/det)


def switching():
    checked = 0
    for alpha, gamma in product((F(1, 5), F(1, 2), F(4, 5)), (F(1, 10), F(9, 10))):
        choice = 1/(1-gamma*(1-2*alpha))
        for s in (choice/2, choice, 2*choice):
            values = {p: installed_cost(alpha, gamma, 1, s, p)
                      for p in product((0, 1), repeat=2)}
            optimum = tuple(min(v[i] for v in values.values()) for i in range(2))
            actual = {p for p, v in values.items() if v == optimum}
            predicted = {(0, 1)} if s < choice else {(0, 0)}
            if s == choice:
                predicted.add((0, 1))
            assert actual == predicted
            checked += 1
    print(f"Discounted theory switching: all stationary policies on {checked} price/regime settings pass.")


if __name__ == "__main__":
    threshold_guarantees()
    for size in (2, 3, 4):
        arbitrary_encoders(size)
    switching()
