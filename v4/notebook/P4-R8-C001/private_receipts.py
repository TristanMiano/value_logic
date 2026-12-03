"""Distribution of one beneficiary's value before and after learning its own file."""

import numpy as np

from funding_a_test import TestMarket


class ValueLaw:
    """Finite mixture of point masses and uniform intervals, with inclusive tail queries."""

    def __init__(self, low, high, mass):
        low, high, mass = (np.asarray(a, dtype=float) for a in (low, high, mass))
        assert np.all(high >= low) and np.all(mass >= 0) and abs(mass.sum() - 1) < 1e-10
        self.mean = float(np.dot(mass, (high + low) / 2))
        self.maximum = high.max()
        self.knots = np.unique(np.r_[low, high])
        atoms = high == low
        left_tail, right_tail, left_moment, right_moment = [], [], [], []
        for t in self.knots:
            # For a surviving uniform component, the remaining interval starts at bottom.
            bottom = np.clip(t, low[~atoms], high[~atoms])
            surviving = mass[~atoms] * (high[~atoms] - bottom) / (high[~atoms] - low[~atoms])
            prob = surviving.sum() + mass[atoms & (low > t)].sum()
            moment = np.dot(surviving, (high[~atoms] + bottom) / 2) + np.dot(
                mass[atoms & (low > t)], low[atoms & (low > t)])
            atom = mass[atoms & (low == t)].sum()
            right_tail.append(prob)
            right_moment.append(moment)
            left_tail.append(prob + atom)
            left_moment.append(moment + t * atom)
        self.lt, self.rt, self.lm, self.rm = map(
            np.asarray, (left_tail, right_tail, left_moment, right_moment))

    def tail(self, threshold):
        """P(V>=t) and E[V 1{V>=t}]. Linear mass / quadratic moment between knots."""
        t = np.asarray(threshold, dtype=float)
        if len(self.knots) == 1:
            keep = t <= self.knots[0]
            return keep.astype(float), keep * self.mean
        i = np.searchsorted(self.knots, t, side="right").clip(1, len(self.knots) - 1) - 1
        a, b = self.knots[i], self.knots[i+1]
        fraction = ((t-a) / (b-a)).clip(0, 1)
        spent = fraction * (self.rt[i] - self.lt[i+1])
        p = self.rt[i] - spent
        m = self.rm[i] - spent * (a + np.clip(t, a, b)) / 2
        p = np.where(t == a, self.lt[i], p)
        m = np.where(t == a, self.lm[i], m)
        return (np.where(t < self.knots[0], 1., np.where(t > self.maximum, 0., p)),
                np.where(t < self.knots[0], self.mean, np.where(t > self.maximum, 0., m)))


def combine(values, weights):
    levels, index = np.unique(np.round(values, 13), return_inverse=True)
    return levels, np.bincount(index.ravel(), weights=weights.ravel())


def laws(prior_mean=0., market=None):
    market = market if market is not None else TestMarket()
    h, x, _, _ = market.first(0, 19)
    cost = market.blind_best - market.gross(prior_mean)[h, x]
    f = market.future(prior_mean)[h, x]
    v = market.v[h, x]
    q = market.e[h, x] + prior_mean*v
    mass = market.mass[h, 0]
    change = (1-prior_mean**2) * v
    z, pz = combine(np.r_[0., change / q, -change / (1-q)],
                    np.r_[.5, mass * q / 2, mass * (1-q) / 2])
    assert abs(pz @ z) < 1e-12
    a, pa = combine(np.abs(market.v), np.broadcast_to(market.mass, market.v.shape) / market.g0.size)
    file_values = .5 * (pz @ z**2) * a**2
    blind = ValueLaw([f], [f], [1.])
    known_file = ValueLaw(file_values, file_values, pa)

    # For uniform strike and absolute file slope a, the nonzero premium is a*g(t)
    # with probability element a*dt. Reflection of the slope just reverses t.
    g = np.maximum(z[None, :] - z[:, None], 0) @ pz - np.maximum(-z, 0)
    g = g.clip(min=0)
    g[[0, -1]] = 0
    lo, hi = np.minimum(g[:-1], g[1:]), np.maximum(g[:-1], g[1:])
    active = a > 0
    w = (pa[active] * a[active])[:, None] * np.diff(z)[None, :]
    low = a[active, None] * lo
    high = a[active, None] * hi
    known_strike = ValueLaw(np.r_[0, low.ravel()], np.r_[0, high.ravel()],
                            np.r_[1 - w.sum(), w.ravel()])
    for law in (known_file, known_strike):
        assert abs(law.mean - f) < 2e-13
    return cost, (blind, known_file, known_strike)
