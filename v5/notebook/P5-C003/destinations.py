"""Exact constructions for Theorem 115 plus an independent LP stress test.

python destinations.py              Fraction arithmetic
python destinations.py --lp         also NumPy, SciPy
"""
from fractions import Fraction as F
from itertools import product
import sys


def radius(p, q, g):
    assert 1 <= p <= q and 0 < g < 1
    return max(F(0), 1/F(p) - g,
               (1-g)*(q-p*(q-1)*g)/(p*q-(q-p)*g))


def extremal(p, q, g):
    delta = 1/F(p) - 1/F(q)
    b = min(g, F(q, p*(q-1))) if q > 1 else g
    a = max(F(0), (b-delta)/(1-b*delta))

    def entry(s, i):
        if s == i:
            return F(1)
        if (s < p) == (i < p):
            return a*b
        return a if s < p else b

    n = p+q
    return [[entry(s, i) for i in range(n)] for s in range(n)]


def verify(p, q, g):
    h = extremal(p, q, g)
    n = p+q
    # Test the actual transition probabilities, including self-action.
    for s, i in product(range(n), repeat=2):
        assert 0 <= h[s][i] <= 1 and h[s][s] == 1
        if s == i:
            continue
        best = g*h[s][i]
        for t in range(n):
            if t == s:
                continue
            prob = h[s][t]*(1-g)/(g*(1-h[s][t]))
            assert 0 <= prob <= 1
            best = max(best, g*(prob*h[t][i] + (1-prob)*h[s][i]))
        assert best == h[s][i]
    x = [sum(col[:p])/p for col in zip(*h)]
    y = [sum(col[p:])/q for col in zip(*h)]
    margin = max(abs(l-r) for l, r in zip(x, y))
    assert margin == radius(p, q, g) >= radius(n//2, n-n//2, g)
    if not margin:
        s = p
        mix = min([F(1)] + [(1-g)*h[s][i]/(g*(v-h[s][i]))
                             for i, v in enumerate(x) if v > h[s][i] and i != s])
        assert mix > 0 and (p*(q-1)*g != q or mix == 1)
        for i in range(n):
            a = (1-mix)*h[s][i]+mix*x[i]
            b = (1-mix)*h[s][i]+mix*y[i]
            assert a == b and (i == s or g*a <= h[s][i])
    return not margin


def exact():
    count = ambiguous = 0
    for n in range(2, 14):
        for p in range(1, n//2+1):
            q = n-p
            points = {F(j, 8) for j in range(1, 8)}
            for boundary in [1/F(p)-1/F(q), F(q, p*max(1, q-1))]:
                for d in [-1, 0, 1]:
                    g = boundary+F(d, 10000)
                    if 0 < g < 1:
                        points.add(g)
            for g in sorted(points):
                ambiguous += verify(p, q, g)
                count += 1
        print(n, radius(n//2, n-n//2, F(1, 4)))
    print(count, "networks with exact certificate,", ambiguous, "two-kernel collisions")


def stress():
    import numpy as np
    from scipy.optimize import linprog
    rng = np.random.default_rng(115)
    count = 0
    for n in range(2, 9):
        for g in [.17, .35, .49995, .5, .73, .9]:
            m = n//2
            networks = [np.asarray(extremal(m, n-m, F(str(g))), dtype=float)]
            for _ in range(2):
                h = g*rng.random((n, n))
                np.fill_diagonal(h, 1)
                # Optimal directed routes, by closing all two-part routes.
                for k in range(n):
                    h = np.maximum(h, h[:, k, None]*h[None, k, :])
                networks.append(h)
            for j, h in enumerate(networks):
                # The signed difference is a pair of arbitrary disjoint laws.
                # For every split solve the mix problem on both sides.
                H = np.vstack((h.T, -h.T))
                A = np.c_[H, -np.ones(2*n)]
                errors = []
                for mask in range(1, 2**(n-1)):
                    left = (mask >> np.arange(n)) & 1
                    bnd = [(0, 1) if bit else (-1, 0) for bit in left]+[(0, 1)]
                    z = linprog([0.]*n+[1.], A_ub=A, b_ub=np.zeros(2*n),
                                A_eq=[[*left, 0], [*(1-left), 0]],
                                b_eq=[1, -1], bounds=bnd, method="highs")
                    assert z.success
                    errors.append(z.fun)
                    count += 1
                lower = float(radius(m, n-m, F(str(g))))
                assert min(errors) >= lower-1e-7
                if j == 0:
                    assert abs(min(errors)-lower) <= 1e-7
    print(count, "fixed-table LPs checked")


if __name__ == "__main__":
    exact()
    if "--lp" in sys.argv:
        stress()
