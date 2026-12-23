"""P7-C012 / Codex (GPT-6). Independent rational calculations for bounds.md."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
from math import lcm
from random import Random


def sides(p, q, b, c):
    pos, neg = [], []
    for u, v, stake in zip(p, q, b):
        if stake != c:
            (pos if stake > c else neg).append((u/v, v*abs(stake-c)))
    return sorted((pos, neg), key=lambda rows: sum(w for r, w in rows))


def center(p, q, b, c):
    small, large = sides(p, q, b, c)
    if not small:
        return Q(0)
    # Kinks are at ratios or ties between the distances of two ratios.
    breaks = {r for r, w in small+large}
    breaks.update((r+s)/2 for (r, _), (s, _) in combinations(large, 2))

    def value(t):
        total = sum(w*abs(r-t) for r, w in small)
        left = sum(w for r, w in small)
        for d, w in sorted(((abs(r-t), w) for r, w in large), reverse=True):
            use = min(left, w)
            total += use*d
            left -= use
        return total

    return min(map(value, breaks))


def exhaustive(p, q, b, c):
    """Small cases only. Allocate equal quanta with no use of the center."""
    small, large = sides(p, q, b, c)
    unit = lcm(*(w.denominator for r, w in small+large))
    claims = [r for r, w in small for _ in range(int(w*unit))]

    @lru_cache(None)
    def go(index, free):
        if index == len(claims):
            return Q(0)
        return max(abs(claims[index]-r) +
                   go(index+1, free[:k]+(free[k]-1,)+free[k+1:])
                   for k, (r, _) in enumerate(large) if free[k])

    return go(0, tuple(int(w*unit) for r, w in large))/unit


def envelope(delta, x, agree):
    y = 1-x
    return min(2*y*delta, y*delta+x*(1-delta)) if agree else min(
        2*y*delta, y*(delta+x), y)


def example(delta, x, agree):
    y, e = 1-x, Q(1, 10**11)
    if delta < x or agree:
        a = x if delta < x else delta+2*e
        q, b = [e, a-e, 1-a], [1, 1, 0]
        p = [e+delta, a-e-delta, 1-a]
    elif delta < y:
        d = delta+e
        left = x*(y-d)/(y-x)
        right = d-left
        q, b = [x-left, left, y-right, right], [1, 1, 0, 0]
        p = [x-left+delta, left*(1-delta/d), y-right, right*(1-delta/d)]
    else:
        p, q, b = [1-e, e], [1-e-delta, delta+e], [1, 0]
    assert min(p+q) > 0 and sum(p) == sum(q) == 1
    assert sum(abs(u-v) for u, v in zip(p, q)) == 2*delta
    if agree:
        assert sum((u-v)*z for u, v, z in zip(p, q, b)) == 0
    return envelope(delta, x, agree)-center(p, q, b, x)


if __name__ == "__main__":
    rng = Random(712103)

    def prior(n):
        values = [rng.randint(1, 2) for _ in range(n)]
        return [Q(v, sum(values)) for v in values]

    for j in range(120):
        n = 2 + j % 5
        p, q = prior(n), prior(n)
        b = [0, 1]+[Q(rng.randrange(4), 3) for _ in range(n-2)]
        c = Q(2+j % 3, 6)
        tv = sum(abs(u-v) for u, v in zip(p, q))/2
        h = center(p, q, b, c)
        assert h == exhaustive(p, q, b, c)
        assert h <= envelope(tv, min(c, 1-c), False)
    p, q = [Q(9, 20), Q(1, 20)]*2, [Q(1, 4)]*4
    assert center(p, q, [0, 0, 1, 1], Q(1, 2)) == Q(2, 5)
    gaps = [example(Q(d, 20), Q(k, 20), agree)
            for d, k, agree in product(range(1, 20), range(1, 11), [True, False])]
    assert 0 <= min(gaps) <= max(gaps) < Q(1, 10**8)
    print("120 exact assignments, four-state loss 2/5,", len(gaps),
          "envelope checks, maximum gap", float(max(gaps)))
