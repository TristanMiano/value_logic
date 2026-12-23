"""Independent equal-grid audit. Integer chord signs, then scalar strips."""
from itertools import product, combinations

import numpy as np


def mean_bounds(quote, grid, tick):
    assert np.allclose(np.diff(grid), grid[1]-grid[0], atol=1e-12, rtol=0)
    # Bounds in integer half-ticks. With equally spaced fees the sign of
    # each chord deficit is an integer comparison. No near-zero cutoff.
    n = len(grid)
    q = np.rint(quote/tick).astype("int32")
    l, u = np.maximum(0, 2*q-1), 2*q+1
    u[..., [0, -1]] = 0
    low = np.full(q.shape[:-1], grid[0])
    high = np.full_like(low, grid[-1])
    for j in range(1, n-1):
        d = np.arange(j, 0, -1, dtype="int32")[:, None]
        e = np.arange(1, n-j, dtype="int32")
        delta = ((d+e)*l[..., j, None, None] -
                 d*u[..., None, j+1:] - e*u[..., :j, None])
        active = np.nonzero(delta > 0)
        i, k = active[-2:]
        rhs = tick * delta[active]/2
        np.maximum.at(low, active[:-2], grid[i] + rhs/(k+1))
        np.minimum.at(high, active[:-2], grid[k+j+1] - rhs/(j-i))
    return low, high


def slope(s, cap):
    left, right = 0., cap
    for (x, a, b), (y, c, d) in combinations(s, 2):
        assert y > x
        left, right = max(left, (c-b)/(y-x)), min(right, (d-a)/(y-x))
    return left, right


def enclose(h, s, grid):
    """Project individual cells (mean, signed slope) without vectorized products."""
    pl, pu = slope(h, 1.)
    empty = (np.inf, -np.inf)
    if pl > pu+1e-9:
        return empty
    lower, upper = empty
    for signs in product([1, -1], repeat=3):
        signed = [(x, l, u) if t > 0 else (x, -u, -l)
                  for (x, l, u), t in zip(s, signs)]
        a, b = slope(signed, .5)
        if a > b + 1e-9:
            continue
        if a <= 1e-9:
            return grid[0], grid[-1]
        lo, hi = grid[0], grid[-1]
        for (_, x, y), (_, v, w) in zip(h, signed):
            corners = [r*p/d for r, p, d in product((v,w), (pl,pu), (a,b))]
            lo, hi = max(lo, x-max(corners)), min(hi, y-min(corners))
        if lo <= hi + 1e-9:
            lower, upper = min(lower, lo), max(upper, hi)
    return lower, upper


def ranges(b, q, grid, tick, tickets=None):
    l, u = mean_bounds(q, grid, tick)
    var = 2 * q.sum(-1)*(grid[1]-grid[0])
    err = (grid[1]-grid[0])**2/4 + (grid[-1]-grid[0])*tick
    sd = np.sqrt(np.maximum(0, var-err))
    sd_max = np.sqrt(var+err)
    if tickets is not None:
        lit, served, failed = tickets.transpose(1, 0, 2)
        b = b[:, 1:2] + served - failed
        err = np.array([.001, 0., .001])
        l = l - lit + served - err
        u = u - lit + served + err
        sd, sd_max = np.maximum(sd-err, 0), sd_max+err
    return np.array([enclose(sorted(zip(w, m, M)), sorted(zip(w, x, y)), grid)
                     for w, m, M, x, y in zip(b, l, u, sd, sd_max)])


def stats(h, limits):
    lo, hi = limits.T
    ok = lo < hi+1e-8
    cover = ok & (lo <= h+1e-7) & (hi >= h-1e-7)
    sale = ok & ((lo > .10+1e-7) | (hi < .10-1e-7))
    right = sale & ((lo > .1) == (h > .1))
    return dict(cover=cover.mean(), outside=(ok & ~cover).mean(),
                reject=(~ok).mean(), narrow=(ok & (hi-lo < .1)).mean(),
                width=np.where(ok, hi-lo, 2.60).mean(), sell=sale.mean(),
                right=right.mean(), wrong=(sale & ~right).mean())
