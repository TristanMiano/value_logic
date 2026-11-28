"""Robust one-fault inspection and two contracts for several faults."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb

import numpy as np
from scipy.optimize import linprog


def priority_values(weights, budget, contamination):
    """Exact guaranteed detection at each number of certain, prioritized inspections."""
    weights = sorted(weights, reverse=True)
    total = sum(weights)
    values = []
    for certain in range(budget + 1):
        floor = Q(budget - certain, len(weights) - certain)
        top_mass = Q(sum(weights[:certain]), total)
        nominal = top_mass + (1 - top_mass) * floor
        values.append((1 - contamination) * nominal + contamination * floor)
    return values


def unrestricted_game(weights, budget, contamination):
    """Enumerate all possible purchased subsets and every adverse failure position."""
    n = len(weights)
    subsets = list(combinations(range(n), budget))
    inspected = np.array([[i in choice for choice in subsets] for i in range(n)], dtype=float)
    nominal = np.array(weights) / sum(weights)
    eta = float(contamination)
    payoff = (1 - eta) * (nominal @ inspected)[None, :] + eta * inspected
    # Each row says that placing the contaminating mass here still pays at least the guarantee.
    constraints = np.column_stack((-payoff, np.ones(n)))
    prob_sum = np.r_[np.ones(len(subsets)), 0.]
    objective = np.r_[np.zeros(len(subsets)), -1.]
    fit = linprog(objective, A_ub=constraints, b_ub=np.zeros(n), A_eq=[prob_sum],
                  b_eq=[1.], bounds=(0., 1.), method="highs")
    assert fit.success, fit.message
    return -fit.fun


def unknown_cluster(n, budget, size):
    """Check the two uniform guarantees independently by listing purchases and faults."""
    choices = [set(s) for s in combinations(range(n), budget)]
    faults = [set(s) for s in combinations(range(n), size)]
    warning = 1 - Q(comb(n - size, budget), comb(n, budget))
    repair = Q(comb(budget, size), comb(n, size))
    for outbreak in faults:
        assert Q(sum(bool(outbreak & s) for s in choices), len(choices)) == warning
        assert Q(sum(outbreak <= s for s in choices), len(choices)) == repair
    return warning, repair


def main():
    compared = 0
    clusters = 0
    for n in range(2, 8):
        for budget in range(1, n):
            for weights in ([1]*n, list(range(1, n+1)), [2**i for i in range(n)]):
                for step in range(11):
                    eta = Q(step, 10)
                    values = priority_values(weights, budget, eta)
                    assert abs(float(max(values)) - unrestricted_game(weights, budget, eta)) < 1e-8
                    compared += 1
            for size in range(1, n+1):
                unknown_cluster(n, budget, size)
                clusters += 1
    print("one-fault comparisons to all audit policies", compared,
          "multi-fault uniform designs checked", clusters)
    weights = [7, 3, 2, 1, 1, 1]
    for eta in [Q(0), Q(7, 22), Q(1, 2), Q(9, 14), Q(1)]:
        values = priority_values(weights, 2, eta)
        print("contamination", eta, "optimal certain inspections",
              [i for i, v in enumerate(values) if v == max(values)], "guarantee", max(values))
    print("49 admitted, 5 inspections, 2 hidden faults, uniform warning and repair",
          1 - Q(comb(47, 5), comb(49, 5)), Q(comb(5, 2), comb(49, 2)))


if __name__ == "__main__":
    main()
