"""Infer the distribution of a judge's useful forecasts by pricing its archive.

The investigator receives baseline quotes and exact break-even storage fees.
It never gets the private receipt, its label, or a list of possible forecasts.
Denominator bounds are specified independently of the hidden answer.
"""

from collections import Counter
from fractions import Fraction as F
from functools import cache
from math import lcm

from workshop_records import advance, files


def dot(left, right):
    return sum(a * b for a, b in zip(left, right))


class QuotedArchive:
    """An archive broker; one lottery over real lamps is exercised per ticket."""

    def __init__(self, law):
        assert sum(law.values()) == 1
        self._law = law
        self._mean = tuple(sum(mass * row[j] for row, mass in law.items())
                           for j in range(len(next(iter(law)))))
        self.inquiries = 0

    def ordinary(self, weights):
        return dot(weights, self._mean)

    @cache
    def _project(self, weights):
        agg = Counter()
        for row, mass in self._law.items():
            agg[dot(row, weights)] += mass
        return agg

    def reservation(self, weights, strike):
        assert 0 <= strike <= 1 and all(w >= 0 for w in weights) and sum(weights) == 1
        self.inquiries += 1
        prior = self.ordinary(weights)
        total = sum(mass * max(0, q - strike) for q, mass in self._project(weights).items())
        return total - max(0, prior - strike)


def projected_law(broker, weights, group_bound):
    """Recover a scalar discrete law via intersections of *known support lines*."""
    mean = broker.ordinary(weights)
    denominator = group_bound * lcm(*(w.denominator for w in weights))

    @cache
    def call(k):
        if k < 0:
            return mean - k
        if k > 1:
            return F(0)
        return broker.reservation(weights, k) + max(0, mean - k)

    result = {}
    # A line is (slope, intercept); the outer two are known for all [0,1] rights.
    pending = [((F(-1), mean), (F(0), F(0)))]
    while pending:
        left, right = pending.pop()
        point = (left[1] - right[1]) / (right[0] - left[0])
        value = call(point)
        if value == left[0] * point + left[1]:
            result[point] = right[0] - left[0]
        else:
            # Distinct possible rational knots are at least this far from point.
            step = F(1, 2 * point.denominator * denominator)
            slope = (call(point + step) - value) / step
            assert left[0] < slope < right[0]
            middle = (slope, value - slope * point)
            pending.extend(((left, middle), (middle, right)))
    assert sum(result.values()) == 1
    return dict(sorted(result.items()))


def reconstruct(broker, dimension, group_bound):
    first = (F(1, dimension),) * dimension
    weights = first
    scalar = projected_law(broker, weights, group_bound)
    prefixes = {s: (s, ()) for s in scalar}
    counts = [len(scalar)]
    moves = []
    for j in range(dimension - 1):
        previous = sorted(scalar)
        gap = min((b - a for a, b in zip(previous, previous[1:])), default=F(1))
        delta = gap / 2
        weights = tuple((v + delta * (k == j)) / (1 + delta) for k, v in enumerate(weights))
        refined = projected_law(broker, weights, group_bound)
        next_prefixes = {}
        recovered_mass = Counter()
        for s, mass in refined.items():
            candidates = [t for t in previous if t <= s * (1 + delta) <= t + delta]
            assert len(candidates) == 1
            parent, = candidates
            s0, prefix = prefixes[parent]
            coordinate = (s * (1 + delta) - parent) / delta
            next_prefixes[s] = (s0, prefix + (coordinate,))
            recovered_mass[parent] += mass
        assert recovered_mass == scalar
        scalar, prefixes = refined, next_prefixes
        moves.append(delta)
        counts.append(len(scalar))

    answer = {}
    for s, mass in scalar.items():
        s0, prefix = prefixes[s]
        last = (s0 - dot(first, prefix)) / first[-1]
        answer[prefix + (last,)] = mass
    assert all(0 <= val <= 1 for row in answer for val in row)
    return answer, counts, moves


def game_law(initial, new_level):
    """A fixed public case; choice of a future central, clockwise or anticlockwise lamp."""
    import numpy as np

    h = next(h for h in files("everyone wins") if h.initial == initial)
    final = advance(np.array([new_level]), 9, 3)[:, 0]
    law = Counter()
    for _, group in h.boards:
        probabilities = tuple(F(int(((final[list(group)] >> pos) & 1).sum()), len(group))
                              for pos in (0, 1, 8))
        law[probabilities] += F(len(group), len(h.members))
    return law, len(h.boards)


def main():
    sym = ((F(1, 5), F(1, 5)), (F(4, 5), F(4, 5)))
    for rows in (sym, tuple((x, 1 - y) for x, y in sym)):
        law = {r: F(1, 2) for r in rows}
        broker = QuotedArchive(law)
        recovered, counts, moves = reconstruct(broker, 2, 5)
        assert recovered == law
        print("opposite couplings", counts, "break-even for a balanced ticket at .5",
              broker.reservation((F(1, 2), F(1, 2)), F(1, 2)))
    for old, new in (("0001011", "011110000"), ("1110000", "110011000"),
                     ("1010100", "101001010")):
        law, labels = game_law(int(old[::-1], 2), int(new[::-1], 2))
        broker = QuotedArchive(law)
        recovered, counts, moves = reconstruct(broker, 3, 256)
        assert recovered == law
        print("old and outside", old, new, "possible signed boards", labels,
              "forecast classes after portfolios", counts, "exact fee quotes", broker.inquiries,
              "tilts", [str(z) for z in moves])


if __name__ == "__main__":
    main()
