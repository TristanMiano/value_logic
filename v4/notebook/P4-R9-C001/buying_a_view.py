"""Optimal short inspections with a fixed hidden pose and noisy sensory readout."""

from fractions import Fraction
from functools import cache
from itertools import combinations

import numpy as np

from seeing_patterns import poses


PAIR = ("000001010011","000010001011")


def inspect(words, error, cap=4):
    n = len(words[0])
    bits = np.stack([poses(w) for w in words])
    # For each subset, prior joint masses of every response vector and object label.
    exact = isinstance(error, Fraction)
    half = Fraction(1, 2) if exact else .5
    tolerance = 0 if exact else 1e-12
    mass = {(): np.array([[half, half]])}
    position = {}
    for k in range(1,cap+1):
        for subset in combinations(range(n),k):
            codes = (bits[:,:,subset]*(1 << np.arange(k))).sum(axis=2)
            counts = np.array([np.bincount(c,minlength=2**k) for c in codes]).T
            hist = counts * (half / bits.shape[1])
            if error:
                kernel = np.array([[error**((a^b).bit_count())*(1-error)**(k-(a^b).bit_count())
                                    for b in range(2**k)] for a in range(2**k)])
                hist = kernel @ hist
            mass[subset] = hist
    for subset in mass:
        if len(subset) == cap:
            continue
        for j in range(n):
            if j in subset:
                continue
            new = tuple(sorted(subset+(j,)))
            slot = new.index(j)
            # Insert a zero at the new bit position, preserving all old replies.
            old = np.arange(2**len(subset))
            lo = old % (1 << slot)
            first = (old-lo)*2 + lo
            position[subset,j] = new, first, first+(1 << slot)
    def evaluate(cost, reward):
        @cache
        def value(subset):
            weights = mass[subset].sum(axis=1)
            earned = reward*mass[subset].max(axis=1)
            reads = np.zeros_like(earned)
            if len(subset) < cap:
                for j in range(n):
                    if j in subset:
                        continue
                    more, a, b = position[subset,j]
                    future,extra = value(more)
                    candidate = future[a]+future[b] - cost*weights
                    take = candidate > earned+tolerance
                    earned[take] = candidate[take]
                    reads[take] = (weights + extra[a]+extra[b])[take]
            return earned,reads
        result,count=value(())
        fixed = max(reward*m.max(axis=1).sum()-cost*len(s) for s,m in mass.items())
        return result[0], count[0], fixed
    return evaluate


if __name__ == "__main__":
    for error in (Fraction(0), Fraction(1, 20), Fraction(1, 10), Fraction(1, 5)):
        reward = Fraction(2, 5)
        boundary = reward * (1 - 2 * error)**4 / 24
        value, _, fixed = inspect(PAIR, error)(boundary, reward)
        assert value == fixed == reward / 2
        print("exact error, fee per tile at break-even, optimal net", error, boundary, value)
    for error in (0,.05,.10,.20):
        policy=inspect(PAIR,error)
        for fee in (0,.005,.01,.02):
            value,count,flat=policy(fee,.40)
            fixed = .40*(.5+(1-2*error)**4/6)-4*fee
            assert abs(flat-max(.20,fixed)) < 1e-10
            print("noise, price, best net value, expected tiles, fixed-or-stop",
                  error,fee,round(value,6),round(count,4),round(max(.20,fixed),6))
        for cap in (1,2,3):
            value,_,_ = inspect(PAIR,error,cap)(0,.40)
            assert abs(value-.20) < 1e-10
    print("balanced pair at .10 sensory noise")
    policy = inspect(("000100111011","000101100111"),.1)
    for fee in (0,.005,.01,.02,.03,.04):
        print("price, optimal net, expected tiles, best predetermined sample",
              fee, *(round(v,6) for v in policy(fee,.40)))
