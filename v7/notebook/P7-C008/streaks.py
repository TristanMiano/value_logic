"""P7-C008. Discounted test against unconstrained endpoint optimization."""
from pathlib import Path
import sys
import numpy as np

from budget import endpoints
from evidence import table


def discount(g, p, s, cap, k, tol=1e-10):
    d = 1 - s
    f = np.full(len(g), float(k))
    for i in range(100000):
        a = np.minimum(k, (cap - g + d * (p @ f)).min(1))
        if abs(a - f).max() <= s * tol:
            return a, np.maximum(0., (g - d * (p @ a)).max(1))
        f = a
    raise ArithmeticError('fixed point')


def weather(h, r=.4, g=.4, s=.25, k=2., high=.5):
    ph = high + np.array([1 - high, -high]) * h
    p = np.broadcast_to(np.stack([ph, 1 - ph], -1)[:, None], (2, 2, 2))
    return np.array([[0., g], [0., 0.]]), p, s, r, k


def checks(out):
    rng = np.random.default_rng(208114)
    missed = good = 0
    diff = 0.
    for i in range(360):
        n, b = rng.integers(2, 8), rng.integers(2, 5)
        p = rng.dirichlet(np.ones(n), size=(n, b))
        if i % 2:
            p[:] = p[:, :1]
        g = rng.uniform(size=(n, b))
        g[:, 0] = 0
        s = rng.uniform(.02, 1)
        r, k = rng.uniform(.45, 1.25), rng.uniform(.3, 4)
        f, spread = discount(g, p, s, r, k)
        val = endpoints(g, p, s, r, k, check=True)
        if f.min() < 0:
            assert not np.isfinite(val)
            missed += 1
        else:
            assert abs(spread.max() - val) < 2e-8
            diff = max(diff, abs(spread.max() - val))
            good += 1
    print('irreducible, feasible', good, 'infeasible', missed, 'worst difference', diff)
    sheet = []
    for h in [0, .3, .5, 2 / 3, .7, .8, .9, .95, .99, .9999]:
        config = weather(h)
        f, spread = discount(*config)
        bound = endpoints(*config, check=True)
        assert abs(bound - max(0, .2 / (1 - .75 * h) - .4)) < 1e-7
        assert abs(bound - spread[0]) < 1e-7 and spread[1] == 0
        sheet.append(dict(persistence=h, high=f[0], low=f[1], bound=bound))
    table(out, 'budget_streaks', sheet)


if __name__ == '__main__':
    checks(Path(sys.argv[1]))
