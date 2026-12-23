"""Exact checks of model.md in units k=1. Standard library, no sampling."""
from fractions import Fraction as Q
from itertools import combinations, product


def signal(q, a, b):
    """Joint masses (new, old) of each message under optimal disclosure."""
    if a == 1:
        return [(q, 1 - q)]
    t = min(Q(1), (a - 1) * b / a)
    if 0 < q < t:
        return [(q, q / t - q), (0, 1 - q / t)]
    return [(q, 1 - q)]


def exact(messages, a, b, p0=0, p1=1):
    """Pay out by actual reviewer and report, then subtract old fallback."""
    gain = -p0 * b
    for new, old in messages:
        if new + old:
            r = Q(new, new + old)
            work = r ** a
            report = (1 - work) * p0 + work * p1
            gain += report * (new * (b - 1) + old * b)
    return gain


def check():
    grid = [Q(i, 24) for i in range(25)]
    count = 0
    for a, b in product((1, 2, 3), (Q(1, 2), Q(3, 2), Q(3))):
        g = {r: r ** a * (b - r) for r in grid}
        for q in grid:
            messages = signal(q, a, b)
            assert tuple(map(sum, zip(*messages))) == (q, 1 - q)
            assert min(min(m) for m in messages) >= 0
            value = exact(messages, a, b)
            # Every kink in these examples lies on the posterior grid.
            best = max([g[q]] + [((v - q)*g[u] + (q - u)*g[v]) / (v - u)
                                 for u, v in combinations(grid, 2) if u < q < v])
            assert value == best
            assert exact(messages, a, b, Q(1, 10), Q(9, 10)) == (8*value - q) / 10
            count += 1
    print(count, "optimal signals checked against all two-posterior grid alternatives")


if __name__ == "__main__":
    q, b = Q(1, 2), Q(3, 2)
    for a, sealed, best in [(1, q, q), (2, Q(1, 4), Q(9, 32)), (3, Q(1, 8), Q(1, 4))]:
        assert exact([(q, 0), (0, 1 - q)], a, b) == Q(1, 4)
        assert exact([(q, 1 - q)], a, b) == sealed
        assert exact(signal(q, a, b), a, b) == best
    gain = exact(signal(q, 2, b), 2, b, Q(1, 10), Q(9, 10))
    assert gain == Q(175, 1000)
    assert gain - Q(10, 100) == Q(75, 1000)
    assert gain - Q(4, 100) == Q(135, 1000)
    check()
