"""Bounded binary storage offers recover some features without exact fee quotations."""

from fractions import Fraction as F
from itertools import combinations

from pricing_a_judge import QuotedArchive, dot, game_law


def storage_market(law, weight):
    mean = sum(mass * dot(weight, row) for row, mass in law.items())
    return sum(mass * (dot(weight, row) - mean)**2 / 2 for row, mass in law.items())


def bracket(trade, rounds):
    low, high = F(0), F(1, 8)
    for _ in range(rounds):
        asked = (high + low) / 2
        if trade(asked):
            low = asked
        else:
            high = asked
    return low, high


def measure(law, d, rounds):
    weights = [tuple(F(i == j) for i in range(d)) for j in range(d)]
    lo, hi = {}, {}
    for i in range(d):
        for j in range(i, d):
            w = tuple((a + b) / 2 for a, b in zip(weights[i], weights[j]))
            premium = storage_market(law, w)
            lo[i,j], hi[i,j] = bracket(lambda ask: ask < premium, rounds)
    cov = {}
    for i, j in combinations(range(d), 2):
        cov[i,j] = (4 * lo[i,j] - hi[i,i] - hi[j,j],
                    4 * hi[i,j] - lo[i,i] - lo[j,j])
    for i in range(d):
        cov[i,i] = 2 * lo[i,i], 2 * hi[i,i]
    return cov


def quote_from_certificate(cov, weights):
    bounds = []
    for side in (0, 1):
        value = sum(weights[i]**2 * cov[i,i][side] / 2 for i in range(len(weights)))
        value += sum(weights[i] * weights[j] * cov[i,j][side]
                     for i, j in combinations(range(len(weights)), 2))
        bounds.append(max(0, value))
    return bounds


def main():
    law, _ = game_law(int("0001011"[::-1], 2), int("011110000"[::-1], 2))
    cov = measure(law, 3, 8)
    print("48 binary offers give the three cross-effects",
          {key: [round(float(x), 6) for x in cov[key]] for key in combinations(range(3), 2)})
    w = (F(1, 2), F(3, 10), F(1, 5))
    low, high = quote_from_certificate(cov, w)
    value = storage_market(law, w)
    assert low <= value <= high
    print("new customer's storage price", *(round(float(x), 7) for x in (low, value, high)))

    # Each primitive is an independent fair bit. A receipt can reveal equality.
    pair = {(F(1, 2), F(1, 2)): F(1)}
    assert storage_market(pair, (F(1, 3), F(2, 3))) == 0
    parity = QuotedArchive({(F(0),): F(1, 2), (F(1, 2),): F(1, 2)})
    uninformative = QuotedArchive({(F(1, 4),): F(1)})
    assert parity.reservation((F(1),), F(1, 4)) == F(1, 8)
    assert uninformative.reservation((F(1),), F(1, 4)) == 0
    print("joint exercise at strike 1/4 gives a 1/8 premium to the equality receipt")


if __name__ == "__main__":
    main()
