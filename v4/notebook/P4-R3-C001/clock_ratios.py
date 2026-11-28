"""Exact box consistency of published optical ratios. Widths are sensitivity units."""

from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations
from math import prod


@dataclass(frozen=True)
class Comparison:
    campaign: str
    numerator: str
    denominator: str
    value: F
    width: F


def reported(campaign, numerator, denominator, digits, parentheses):
    places = len(digits.split(".")[1])
    return Comparison(campaign, numerator, denominator, F(digits), F(parentheses, 10**places))


# BACON, Nature (2021), Results; Aeppli et al., arXiv:2512.21428v2, Eq. (1);
# Hou et al., arXiv:2610.34250v1 and v2, main-text ratio statements.
OLD = (
    reported("BACON21", "Al", "Yb", "2.162887127516663703", 13),
    reported("BACON21", "Yb", "Sr", "1.2075070393433378482", 82),
    reported("BACON21", "Al", "Sr", "2.611701431781463025", 21),
)
NEW = (
    reported("BACON26", "Al", "Yb", "2.1628871275166636674", 70),
    reported("BACON26", "Yb", "Sr", "1.2075070393433377230", 37),
    reported("BACON26", "Al", "Sr", "2.6117014317814627101", 58),
)
REMOTE_V1 = reported("Wuhan/Shanghai v1", "Yb", "Sr", "1.2075070393433377160", 26)
REMOTE = reported("Wuhan/Shanghai v2", "Yb", "Sr", "1.2075070393433377168", 25)


def network(rows, scale, varying=()):
    """Tight ratio bounds on a feasible network, None for an inconsistent box."""
    # Node values for species in 'varying' can differ by campaign. All others
    # have a common effective value, with no absolute frequency anchor.
    def node(row, name):
        return (name, row.campaign if name in varying else "")

    edges = []
    for r in rows:
        lo, hi = r.value - scale * r.width, r.value + scale * r.width
        assert lo > 0
        src, dst = node(r, r.denominator), node(r, r.numerator)
        edges.extend(((src, dst, hi), (dst, src, 1 / lo)))
    nodes = sorted({v for src, dst, _ in edges for v in (src, dst)})
    bound = {(n, n): F(1) for n in nodes}

    def tighten(i, j, candidate):
        if (i, j) not in bound or candidate < bound[i, j]:
            bound[i, j] = candidate

    for src, dst, hi in edges:
        tighten(src, dst, hi)
    for via in nodes:
        for src in nodes:
            if (src, via) in bound:
                for dst in nodes:
                    if (via, dst) in bound:
                        tighten(src, dst, bound[src, via] * bound[via, dst])
        if any(bound[n, n] < 1 for n in nodes):
            return None
    return bound


def minimum_scale(rows, varying=()):
    lo, hi = F(0), F(32)
    if network(rows, lo, varying) is not None:
        return F(0)
    assert network(rows, hi, varying) is not None
    for _ in range(62):
        mid = (lo + hi) / 2
        if network(rows, mid, varying) is None:
            lo = mid
        else:
            hi = mid
    assert network(rows, lo, varying) is None and network(rows, hi, varying) is not None
    return hi


def ps_per_day(operating, comparison, scale):
    """Max time error at constant fractional rate, conditional on comparison box."""
    endpoints = (comparison.value - scale * comparison.width,
                 comparison.value + scale * comparison.width)
    return max(abs(operating / endpoint - 1) for endpoint in endpoints) * 86400 * 10**12


def main():
    for rows in (OLD, NEW):
        a, b, c = rows
        closure = (a.value * b.value / c.value - 1) * 10**18
        width = minimum_scale(rows)
        assert width < F(3, 100)
        print(f"{a.campaign}: triangle residual {float(closure):.6f}e-18, "
              f"least width multiplier {float(width):.7f}")

    for x, y in zip(OLD, NEW):
        scale = abs(x.value - y.value) / (x.width + y.width)
        costs = [float(ps_per_day(x.value, y, F(k))) for k in (1, 2, 3)]
        print(f"{x.numerator}/{x.denominator}: common box at {float(scale):.6f}; "
              f"old setting, later envelope 1/2/3 widths: "
              + ", ".join(f"{c:.4f}" for c in costs) + " ps/day")
        assert all((c < 5) == (x.denominator == "Yb") and c < 12 for c in costs)
    print("Least width multiplier, effective species allowed to vary by era:")
    for size in range(4):
        for changing in combinations(("Al", "Yb", "Sr"), size):
            s = minimum_scale(OLD + NEW, changing)
            print(f"{','.join(changing) or 'none':>8}: {float(s):.7f}")
    assert network(OLD + NEW, F(2), ("Sr",)) is not None
    assert all(network(OLD + NEW, F(2), (other,)) is None for other in ("Al", "Yb"))

    print("Independent remote Yb/Sr comparison:")
    for r in (OLD[1], NEW[1]):
        scale = abs(r.value - REMOTE.value) / (r.width + REMOTE.width)
        error = ps_per_day(r.value, REMOTE, F(2))
        print(f"{r.campaign}: common box at {float(scale):.7f}; "
              f"old setting vs remote two-width box {float(error):.5f} ps/day")
    # The printed v2 boxes touch. The November revision is the same campaign,
    # so do not count the October estimate as a second independent measurement.
    assert network(NEW + (REMOTE_V1,), F(1)) is None
    assert network(NEW + (REMOTE,), F(1)) is not None
    assert abs(NEW[1].value - REMOTE.value) == NEW[1].width + REMOTE.width
    assert network(NEW + (REMOTE,), F(2)) is not None
    print(f"All seven reports: {float(minimum_scale(OLD + NEW + (REMOTE,))):.7f} widths")

    # Removing one edge makes the other two predict a range along the path.
    for row_set in (OLD, NEW):
        x, y, z = row_set
        path = network((x, y), F(1))
        src, dst = ("Sr", ""), ("Al", "")
        assert path[src, dst] == prod(r.value + r.width for r in (x, y))
        assert 1 / path[dst, src] == prod(r.value - r.width for r in (x, y))
        assert 1 / path[dst, src] <= z.value <= path[src, dst]


if __name__ == "__main__":
    main()
