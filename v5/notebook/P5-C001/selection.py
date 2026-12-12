"""Exact small experiments for the assignment and purchase results in P5-C001.

Run with standard Python. The transcript alphabet records tasks and outcomes.
A worker is a single fixed type over an episode, including its assigned jobs.
"""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod


HALF = F(1, 2)
NODES = {
    0: (F(0),),
    1: (F(1), F(-1)),
    2: (F(1), F(0), F(-1)),
    3: (F(1), HALF, -HALF, F(-1)),
}


def chebyshev(order, point):
    previous, current = F(1), point
    for _ in range(order):
        previous, current = current, 2 * point * current - previous
    return previous


def width(n, eta):
    exterior = 1 / (1 - 2 * eta)
    return 1 / (2 * (chebyshev(n, exterior) + chebyshev(n - 1, exterior)))


def lagrange(nodes, at, stop):
    return prod(((at - other) / (stop - other) for other in nodes if other != stop), start=F(1))


def extremal(n, eta, orientation):
    """Exact small-node law. Aggregate repeated triples without sharing latent signs."""
    mass = defaultdict(F)
    c = 1 / (1 - 2 * eta)
    for order in (n, n - 1):
        nodes = NODES[order]
        for node in nodes:
            weight = (lagrange(nodes, c, node) + (-1)**order * lagrange(nodes, -c, node)) / 2
            a_sign = orientation if weight > 0 else -orientation
            b_sign = a_sign * (-1)**order
            a_support = (F(0), F(1)) if a_sign == 1 else (HALF,)
            b_support = (F(0), F(1)) if b_sign == 1 else (HALF,)
            probability = 2 * width(n, eta) * abs(weight) / (len(a_support) * len(b_support))
            for a, b in product(a_support, b_support):
                mass[((1 - node / c) / 2, a, b)] += probability
    assert sum(mass.values()) == 1 and min(mass.values()) > 0
    assert all(eta <= q <= 1 - eta for q, _, _ in mass)
    return mass


def example():
    """Rebuild the four-job counterexample from the weights in the author's brief."""
    for fractions in [(1, 0, F(14, 625), 0), (0, F(63, 625), 0, F(2, 625))]:
        mass = {}
        for q, amount in zip([F(1, 20), F(1, 4), HALF, F(3, 4)], fractions):
            mass[(q, HALF, HALF)] = F(1 - amount) / 4
            for a in (F(1, 4), F(3, 4)):
                mass[(q, a, HALF)] = F(amount) / 8
        yield mass


def path_probabilities(mass, tasks):
    """All leaves, for one prescribed order of free, forced A and forced B steps."""
    law = defaultdict(F)
    for (q, a, b), weight in mass.items():
        choices = {
            "*": (q * a, q * (1 - a), (1 - q) * b, (1 - q) * (1 - b)),
            "A": (a, 1 - a),
            "B": (b, 1 - b),
        }
        for index, factors in enumerate(product(*(choices[step] for step in tasks))):
            law[index] += weight * prod(factors)
    assert sum(law.values()) == 1
    return tuple(law.values())


def contrast(mass):
    return sum(w * (a - b)**2 for (_, a, b), w in mass.items())


def bit_value(mass):
    """Price by integrating the four conditional ticket purchase problems directly."""
    by_arm = [path_probabilities(mass, forced) for forced in ("AA", "BB", "AB", "BA")]
    # Each cell contains (Y1,Y2) in order (1,1), (1,0), (0,1), (0,0).
    def profit(indices):
        cells = [sum(by_arm[i][j] for i in indices) / 4 for j in range(4)]
        return sum(cells[j]**2 / (2 * (cells[j] + cells[j+1]))
                   for j in (0, 2) if cells[j] + cells[j+1])
    return profit([0, 1]) + profit([2, 3]) - profit(range(4))


def check(k, eta, optional):
    n = k if optional else k - 1
    high, low = (extremal(n, eta, sign) for sign in (1, -1))
    for schedule in product("*AB", repeat=k):
        if schedule.count("*") == k - 1:
            assert path_probabilities(high, schedule) == path_probabilities(low, schedule)
    natural_match = path_probabilities(high, "*" * k) == path_probabilities(low, "*" * k)
    assert natural_match == optional
    assert path_probabilities(high, "AA") != path_probabilities(low, "AA")
    difference = width(n, eta)
    assert contrast(high) - contrast(low) == difference
    assert bit_value(high) - bit_value(low) == difference / 16
    for law in (low, high):
        assert bit_value(law) == contrast(law)**2 / 8
    return difference, high, low


def main():
    left, right = example()
    assert path_probabilities(left, "****") == path_probabilities(right, "****")
    longer = [a - b for a, b in zip(path_probabilities(left, "*****"),
                                     path_probabilities(right, "*****"))]
    assert sum(x != 0 for x in longer) == 832 and sum(map(abs, longer)) / 2 == F(441, 2560000)
    assert contrast(left) == F(639, 40000) and contrast(right) == F(13, 8000)
    print("Brief. Prices per million", [float(bit_value(p) * 10**6) for p in (left, right)])
    for eta in (F(1, 100), F(1, 20), F(1, 10), F(1, 4), F(49, 100)):
        for k, optional in ((2, False), (2, True), (3, False), (3, True), (4, False)):
            difference, high, low = check(k, eta, optional)
            if eta == F(1, 10):
                print(k, "optional" if optional else "compulsory", "width", difference,
                      "prices", float(bit_value(low)), float(bit_value(high)))
    print("25 matched pairs across five overlaps. Exact checks passed.")


if __name__ == "__main__":
    main()
