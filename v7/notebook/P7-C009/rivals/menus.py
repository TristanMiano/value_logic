"""Exact checks of both sides of the rank gap in menus.md. Codex (GPT-6)."""

from fractions import Fraction as Q
from itertools import combinations, permutations
from math import factorial, lcm, prod


def basis(nodes, x):
    return [prod(Q(j - x, j - i) for j in nodes if j != i) for i in nodes]


def optimum(n, k):
    """Return gap, difference of rank laws and positive nodes in support."""
    assert 0 <= k < n
    grid = range(1, n + 1)
    m, nodes = min((sum(map(abs, basis(s, 0))), s)
                   for s in combinations(grid, k + 1))
    weights = basis(nodes, 0)
    gap = Q(2, 1 + m)
    d = [gap] + [Q(0)] * n
    for j, w in zip(nodes, weights):
        d[j] = -gap * w
    assert sum(map(abs, d)) == 2
    for ell in range(k + 1):
        assert sum(v * j**ell for j, v in enumerate(d)) == 0
    # Independent upper certificate. Any representation evaluating this
    # polynomial at zero from the grid must have l1 norm at least m.
    def poly(x):
        return sum(v if w > 0 else -v for w, v in zip(weights, basis(nodes, x)))
    assert poly(0) == m
    assert max(abs(poly(x)) for x in grid) == 1
    return gap, d, nodes


def verify_paths(n):
    """Check all conjunctions up to length k by zeta transform.

    Bit i is the event that the lower label beat the higher label for
    that pair. Intersections involving the opposite outcomes follow by
    inclusion-exclusion. Every adaptive path gives such an intersection.
    """
    labels = range(n + 1)
    pairs = list(combinations(labels, 2))
    orders = []
    for rank in permutations(labels):
        mask = sum(1 << i for i, (a, b) in enumerate(pairs) if rank[a] < rank[b])
        orders.append((rank[0], mask))
    for k in range(n):
        gap, d, _ = optimum(n, k)
        if k == 1:
            assert gap == Q(n - 1, n)
        if k == n - 1:
            assert gap == Q(1, 2 ** (n - 1))
        den = lcm(*(v.denominator for v in d))
        masses = [int(v * den) for v in d]
        # There are n! equiprobable orders conditional on each rank of A.
        sums = [0] * (1 << len(pairs))
        for j, mask in orders:
            sums[mask] += masses[j]
        assert sum(map(abs, sums)) == 2 * den * factorial(n)
        for i in range(len(pairs)):
            bit = 1 << i
            for mask in range(len(sums)):
                if not (mask & bit):
                    sums[mask] += sums[mask | bit]
        assert all(v == 0 for mask, v in enumerate(sums) if mask.bit_count() <= k)
        # A larger budget should distinguish these particular lotteries.
        assert any(v for mask, v in enumerate(sums) if mask.bit_count() == k + 1)


if __name__ == "__main__":
    for n in range(1, 6):
        verify_paths(n)
    print("All order and path checks passed for 1 to 5 rivals.")
    for n in [5, 10, 20]:
        for k in range(n if n < 20 else 5):
            gap, diff, nodes = optimum(n, k)
            print(f"n={n:2d} k={k}: {str(gap):>8} ({float(gap):.5f}), nodes={nodes}")
            if (n, k) == (5, 2):
                print("signed masses J=0,...,5:", [str(x) for x in diff])
