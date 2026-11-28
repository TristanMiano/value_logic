"""Exact finite-horizon checks for the wrap-counter experiment (standard library)."""
from bisect import bisect_left, insort
from decimal import Decimal, localcontext
from fractions import Fraction as Q
from math import gcd

UNIT = [(Q(0), Q(0)), (Q(1), Q(0)), (Q(1), Q(1)), (Q(0), Q(1))]


def clip(vertices, tick, cut, sign):
    """Closed half-plane sign*(phase + tick*rate - cut) >= 0."""
    result = []
    for start, end in zip(vertices, vertices[1:] + vertices[:1]):
        a = sign * (start[0] + tick * start[1] - cut)
        b = sign * (end[0] + tick * end[1] - cut)
        if a * b < 0:
            t = a / (a - b)
            result.append(tuple(v + t * (w - v) for v, w in zip(start, end)))
        if b >= 0:
            result.append(end)
    return result


def area(vertices):
    return abs(sum((x * v - y * u for (x, y), (u, v) in
                    zip(vertices, vertices[1:] + vertices[:1])), Q(0))) / 2


def children(poly, tick, previous_sum):
    parts = [clip(poly, tick, previous_sum + 1, side) for side in (-1, 1)]
    return parts, [area(part) for part in parts]


def known_rate_risk(tick):
    farey = sorted({Q(p, q) for q in range(1, tick + 1) for p in range(q + 1)})
    return sum((Q(1, 2 * a.denominator * b.denominator *
                  (a.denominator + b.denominator)) for a, b in zip(farey, farey[1:])), Q(0))


def increments(phase, rate, n):
    counts = [int(phase + j * rate) for j in range(n + 1)]
    return "".join(str(b - a) for a, b in zip(counts, counts[1:]))


def horizon_check(limit=24):
    live = {"": (UNIT, 0, 0)}
    count_formula, totient_sum, total_risk = 1, 0, Q(0)
    for n in range(1, limit + 1):
        after, step_risk = {}, Q(0)
        for word, (poly, successes, mistakes) in live.items():
            parts, masses = children(poly, n, successes)
            step_risk += min(masses)
            guess = int(masses[1] > masses[0])
            for bit, (part, mass) in enumerate(zip(parts, masses)):
                if mass:
                    interior = [sum(point[i] for point in part) / len(part) for i in (0, 1)]
                    extension = word + str(bit)
                    assert increments(*interior, n) == extension
                    assert mass >= Q(1, 2 * n**3)
                    after[extension] = part, successes + bit, mistakes + int(guess != bit)
        live = after
        totient_sum += sum(gcd(j, n) == 1 for j in range(1, n + 1))
        count_formula += totient_sum
        assert len(live) == count_formula
        assert sum(area(poly) for poly, _, _ in live.values()) == 1
        total_risk += step_risk
        assert total_risk == sum(area(poly) * misses for poly, _, misses in live.values())
        assert step_risk >= known_rate_risk(n)
        if n in {1, 4, 8, 16, limit}:
            # At a prefix, minimize max(remaining mistakes + immediate wrong bit).
            worst = {word: 0 for word in live}
            while len(next(iter(worst))) > 0:
                previous = {}
                for parent in {key[:-1] for key in worst}:
                    a, b = (worst.get(parent + str(i), -2 * limit) for i in (0, 1))
                    previous[parent] = min(max(a, b + 1), max(a + 1, b))
                worst = previous
            print(n, len(live), f"{float(known_rate_risk(n)):.7f}",
                  f"{float(step_risk):.7f}", f"{float(total_risk):.7f}",
                  max(misses for _, _, misses in live.values()), worst[""])


def golden_check(n=6000):
    with localcontext() as ctx:
        ctx.prec = 75
        alpha = (Decimal(5).sqrt() - 1) / 2
        points = [Decimal(0), Decimal(1)]
        prev_f, f, k = 1, 1, 2
        total = Decimal(0)
        for j in range(1, n + 1):
            if j == f + prev_f:
                prev_f, f, k = f, j, k + 1
            h = Decimal(1) - ((j * alpha) % 1)
            i = bisect_left(points, h)
            left, right = h - points[i - 1], points[i] - h
            assert abs(min(left, right) - alpha**k) < Decimal("1e-65")
            assert abs(min(left, right) / (left + right) - alpha**2) < Decimal("1e-64")
            total += min(left, right)
            insort(points, h)
        print(f"golden: {n} successive splits, summed unconditional errors {total:.8f}")


def rational_check():
    for q in range(2, 25):
        for p in range(1, q):
            if gcd(p, q) != 1:
                continue
            rate = Q(p, q)
            # Boundaries and intervening open half-cells, with 0 belonging to its right cell.
            phases = [Q(j, 2 * q) for j in range(2 * q)]
            for n in (1, q - 1, q, 2 * q + 1):
                assert len({increments(x, rate, n) for x in phases}) == min(q, n + 1)


if __name__ == "__main__":
    rational_check()
    golden_check()
    print("n words risk-known risk-hidden accumulated-hidden worst-area horizon-minimax")
    horizon_check()
