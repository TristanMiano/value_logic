"""Small exact optimization for the parity review problem, P5-C004.

Prices and inverse signal sizes are arguments. Enumerate closed subsets,
including the empty one, of a small fixed set of masks.
"""
from functools import lru_cache
from itertools import combinations
import numpy as np


def binary_rank(masks):
    basis = {}
    for item in masks:
        a = int(item)
        while a and a.bit_length() in basis:
            a ^= basis[a.bit_length()]
        if a:
            basis[a.bit_length()] = a
    return len(basis)


def signs(k):
    D = 1 << k
    return np.array([[(-1) ** (a & i).bit_count() for i in range(D)]
                     for a in range(D)], dtype=float)


@lru_cache(maxsize=128)
def flats(masks):
    assert len(masks) <= 16 and len(set(masks)) == len(masks) and min(masks) > 0
    S, r = [], []
    for size in range(len(masks) + 1):
        for ib in combinations(masks, size):
            b = set(ib)
            z = binary_rank(b)
            if all(a in b or binary_rank([*ib, a]) > z for a in masks):
                S.append([int(a in b) for a in masks])
                r.append(z)
    return np.array(S), np.array(r)


def bill(masks, y):
    last = value = 0
    for z in np.unique(y):
        group = [a for a, w in zip(masks, y) if w >= z]
        value += (z - last) * binary_rank(group)
        last = z
    return value


def buy(masks, n, base, price, real=False):
    """Least winning flats, up to floating-point ties on boundary levels.

    For inactive uses an assigned but dependent label is free. Returned
    depths thus include free consequences even for some inactive questions.
    On an exact zero tie use a consistent small shift in price if necessary.
    """
    n = np.asarray(n, dtype=float)
    assert price > 0 and base > 1 and np.all(n >= 0) and len(n) == len(masks)
    S, r = flats(tuple(masks))
    left, right = np.zeros(len(n)), np.full(len(n), np.sqrt(n.sum() / price) + 2)
    for _ in range(62):
        z = (left + right) * .5
        d = base + z[None] - (0 if real else 1)
        if real:
            weight = n[:, None] / d / (d + n[:, None])
        else:
            weight = np.log1p(n[:, None] / d / (1 + d + n[:, None]))
        profits = S @ weight - r[:, None] * price
        # Faces are listed in order of increasing cardinality. In exact
        # arithmetic the family of maximizers is closed under intersection.
        inc = S[profits.argmax(axis=0), np.arange(len(n))].astype(bool)
        left = np.where(inc, z, left)
        right = np.where(inc, right, z)
    if real:
        return left
    return np.floor(left + 1e-9).astype(int)


def objective(masks, n, y, base, price):
    return price * bill(masks, y) + np.log1p(np.array(n) / (base + np.asarray(y))).sum()
