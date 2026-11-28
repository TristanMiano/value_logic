"""Exact dated payouts when different offices can choose different translation routes."""
from fractions import Fraction as F


def polynomial_with_roots(points):
    coef = [F(1)]
    for z in points:
        result = [F(0)] * (1 + len(coef))
        for i, v in enumerate(coef):
            result[i] -= z * v
            result[i + 1] += v
        coef = result
    return coef


def waiting_room(m, discounts):
    """Each root visit either settles (+1/0) or starts an excursion of k dates."""
    q = [F(1, m + 2)] * m
    r = zero = F(1, m + 2)
    coefficients = polynomial_with_roots(discounts)
    a = coefficients[0]
    b = [(h + a * qk) / r for h, qk in zip(coefficients[1:], q)]
    change = b + [a, -a - sum(b)]
    # Keep every transition strictly positive in both rules.
    size = min(p / (2 * abs(d)) for p, d in zip(q + [r, zero], change) if d)
    alt = [p + size * d for p, d in zip(q + [r, zero], change)]
    assert min(alt) > 0 and sum(alt) == 1
    return q + [r, zero], alt


def discounted(row, z):
    q, r = row[:-2], row[-2]
    return z * r / (1 - sum(p * z**k for k, p in enumerate(q, 1)))


def deadline_range(choices, horizon):
    """Exact-time payout ranges over all history-dependent route decisions."""
    m = len(choices[0]) - 2
    previous = None
    values = []
    for _ in range(horizon):
        root = []
        for j, extreme in enumerate((min, max)):
            options = [row[-2] if previous is None else
                       sum(a * b for a, b in zip(row[:-2], previous[j]))
                       for row in choices]
            root.append(extreme(options))
        later = [[F(0)] * (m - 1) if previous is None else prev[:-1]
                 for prev in (previous or ([], []))]
        previous = [[root[j]] + later[j] for j in range(2)]
        values.append(tuple(previous))
    return values


def main():
    for m in range(1, 11):
        rates = [F(i, m + 1) for i in range(1, m + 1)]
        ordinary, alternative = waiting_room(m, rates)
        for z in rates:
            assert discounted(ordinary, z) == discounted(alternative, z)
        for z in (F(1, 2 * m + 3), F(1)):
            assert discounted(ordinary, z) != discounted(alternative, z)
        # Every action agrees at each of the selected discount rates, so
        # substitution at multiple visits cannot be detected by those clients.
        # In the deadline example all offices agree for m dates before diverging.
        base = [F(0)] * m + [F(1, 2), F(1, 2)]
        detour = base.copy()
        detour[m - 1], detour[-1] = F(1, 2), F(0)
        limits = deadline_range([base, detour], m + 3)
        assert all(lo == hi for lo, hi in limits[:m])
        lo, hi = limits[m]
        assert hi[0] - lo[0] == F(1, 4)
    # Specific two-room example quoted in the note.
    base = [F(1, 4)] * 4
    alt = [F(x, 256) for x in (27, 99, 67, 63)]
    at = lambda z: (discounted(base, z), discounted(alt, z))
    assert at(F(1, 2))[0] == at(F(1, 2))[1]
    assert at(F(3, 4))[0] == at(F(3, 4))[1]
    assert at(F(1)) == (F(1, 2), F(67, 130))
    print("systems with a sharp deadline and discount witness", 10)
    print("two-room example, discounts 1/2, 3/4, 1",
          *(at(z) for z in (F(1, 2), F(3, 4), F(1))))


if __name__ == "__main__":
    main()
