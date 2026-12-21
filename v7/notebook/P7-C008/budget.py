"""P7-C008. Distinct finite tests of reserve and erasure. No agent simulation."""
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import linprog

from evidence import table
from substitute import solve


def min_d(g, s, cap, reserve):
    if cap < g:
        return np.inf
    width = min(reserve, (cap - g) / s) if s else reserve
    return max(0, g - (1 - s) * width)


def endpoints(g, p, s, cap=None, reserve=None, spread=None, goal='D', check=False):
    """Ranges using explicit charges at every endpoint. None to find the optimum."""
    n, b = g.shape
    assert p.shape == (n, b, n)
    nvars = 3 * n + 2 * n * b + 3
    eye = np.eye(nvars)
    lo, mean, hi = eye[:3 * n].reshape(3, n, nvars)
    costs = eye[3 * n:-3].reshape(2, n, b, nvars)
    r, k, d = eye[-3:]
    obj = {'D': d, 'R': r, 'K': k}[goal]
    box = [(0, None)] * (nvars - 3) + [
        (0, t) if t is None else (t, t) for t in (cap, reserve, spread)]
    rows, bounds = [], []

    def add(mat, rhs=0):
        rows.extend(mat.reshape(-1, nvars))
        bounds.extend(np.broadcast_to(rhs, mat.shape[:-1]).reshape(-1))

    add(lo - mean)
    add(mean - hi)
    add(hi - k)
    add(costs - r)
    add(costs[:, :, :, None] - costs[:, :, None, :] - d)
    for end, c in zip([lo, hi], costs):
        step = end[:, None] + c
        add(p @ ((1 - s) * lo + s * mean) - step, -g)
        add(step - p @ ((1 - s) * hi + s * mean), g)

    res = linprog(obj, A_ub=np.array(rows), b_ub=bounds, bounds=box, method='highs',
                  options={'primal_feasibility_tolerance': 1e-9,
                           'dual_feasibility_tolerance': 1e-9})
    if res.status == 2:
        return np.inf
    if not res.success:
        raise RuntimeError(res.message)
    if check:
        # Build the bit update, then reprice both actions using its transition law.
        a, m, z = np.array([lo, mean, hi]) @ res.x
        coin = np.divide(m - a, z - a, out=np.zeros_like(a), where=z - a > 1e-10)
        assert np.min(coin) > -1e-6 and np.max(coin) < 1 + 1e-6
        for v, c in zip([a, z], costs @ res.x):
            bias = v[:, None] + c - g - s * (p @ m) - (1 - s) * (p @ a)
            den = (1 - s) * (p @ (z - a))
            alt = np.divide(bias, den, out=np.zeros_like(den), where=den > 1e-10)
            first = np.clip(alt, 0, 1)
            chance = s * coin + (1 - s) * first[:, :, None]
            val = ((chance * z + (1 - chance) * a) * p).sum(-1)
            assert np.max(abs(v[:, None] + c - val - g)) < 3e-8
    return res.fun


def flows(g, p):
    n, b = g.shape
    a = (np.eye(n)[:, None] - p).reshape(-1, n)
    return -solve(-g.ravel(), eq=(np.c_[a, np.ones(n * b)].T, np.r_[np.zeros(n), 1])).fun


def stop(g, p, cap):
    n = len(g)
    a = (p - np.eye(n)[:, None]).reshape(-1, n)
    w = solve(np.ones(n), le=(a, cap - g.ravel())).x
    assert np.max(abs(w - np.maximum(0, (g - cap + p @ w).max(1)))) < 1e-7
    return w


def checks(out):
    rng = np.random.default_rng(208112)
    rows = []
    for i in range(288):
        n, b = rng.integers(2, 7), rng.integers(2, 5)
        g = rng.integers(0, 21, size=(n, b)) / 10.
        g[:, 0] = 0
        p = np.eye(n)[rng.integers(n, size=(n, b))]
        if i % 3:
            p = (.7 * p + .3 * rng.dirichlet(np.ones(n), size=(n, b)))
        if i % 3 == 2:
            for j in range(n):
                p[j, :, :j] = 0
            g[-1] = 0
            p /= p.sum(-1, keepdims=True)
        r = flows(g, p)
        rb = endpoints(g, p, 0., spread=0., goal='R', check=True)
        cap = r + (i % 5) * .1
        w = stop(g, p, cap)
        k = w.max()
        m = (g + p @ w).max()
        kb = endpoints(g, p, 0., cap, goal='K', check=True)
        mb = endpoints(g, p, 0., cap, spread=0., goal='K', check=True)
        reserve = k + (i % 11) * .12
        d = max(0, m - reserve)
        db = endpoints(g, p, 0., cap, reserve, check=True)
        shifted = [endpoints(g, p, s, cap, reserve, check=True) for s in [.1, .35, .7, 1.]]
        assert all(h2 >= h1 - 1e-7 for h1, h2 in zip([db] + shifted, shifted))
        rows.append(dict(model=['deterministic', 'mixed', 'transient'][i % 3],
                         flow=abs(r - rb), stop=abs(k - kb), ceiling=abs(m - mb),
                         spread=abs(d - db), finite=d > 1e-7,
                         rise=shifted[0] > d + 1e-7 and np.isfinite(shifted[0]),
                         fail=not np.isfinite(shifted[0])))
    sheet = []
    for key in ('deterministic', 'mixed', 'transient'):
        take = [r for r in rows if r['model'] == key]
        stats = {k: max(r[k] for r in take) for k in ['flow', 'stop', 'ceiling', 'spread']}
        assert max(stats.values()) < 1e-7
        counts = {k: int(sum(r[k] for r in take)) for k in ['finite', 'rise', 'fail']}
        sheet.append(dict(model=key, count=len(take), **stats, **counts))
    table(out, 'budget', sheet)
    shell = []
    for s in (0., .001, .1, .25, .5, .75, 1.):
        for g in (.1, .4, .6, 1.):
            for r in (0., .1, .4, .6, 1., 2.):
                for k in (0., .15, .45, 1., 2.):
                    estimate = endpoints(np.array([[0, g]]), np.ones((1, 2, 1)), s,
                                         r, k, check=True)
                    expected = min_d(g, s, r, k)
                    assert estimate == expected or abs(estimate - expected) < 1e-8
                    if g == .4 and k == 1. and r == .6:
                        shell.append(dict(s=s, g=g, cap=r, reserve=k, bound=estimate))
    table(out, 'budget_shell', shell)
    print('Passed 288 public processes and 840 shell markets')


if __name__ == '__main__':
    checks(Path(sys.argv[1]))
