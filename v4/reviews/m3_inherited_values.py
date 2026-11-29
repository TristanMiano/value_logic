"""Price a preference check, a matched reference, and fresh observations at M3.

Run with Python for the exact comparisons. Add --learn for the outcome-trained
table, which uses NumPy. Both runs print their results and leave no files.
"""

import argparse
from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product


# Rows correspond to outcomes 00, 01, 10, 11 on a new pair of rights.
LAWS = ((F(".24"), F(".26"), F(".26"), F(".24")),
        (F(".296"), F(".304"), F(".304"), F(".096")))
PREFERENCE, REFERENCE, CURRENT, SECOND = range(4)
CHECKS = (PREFERENCE, REFERENCE, CURRENT, SECOND)
LABELS = ("preference", "reference", "current", "second current")
BUY, PASS = "buy", "pass"
PRICE = F(".15")


def population(regime):
    """Joint masses of paid observations and a separate ticket settlement."""
    reverse_chance = {"known": F(0), "reversed": F(1),
                      "shared": F(1, 2), "independent": F(1, 2)}[regime]
    totals = defaultdict(lambda: [F(0), F(0)])
    for old, reverse in product(range(2), repeat=2):
        weight = (reverse_chance if reverse else 1 - reverse_chance) / 2
        current = LAWS[old ^ reverse]
        # The reference was known to be of type A in the old setting.
        reference = LAWS[reverse]
        if regime == "independent":
            reference = tuple((a + b) / 2 for a, b in zip(*LAWS))
        for ref, first, second in product(range(4), repeat=3):
            prob = weight * reference[ref] * current[first] * current[second]
            row = totals[old, ref, first, second]
            row[0] += prob
            row[1] += prob * current[3]
    assert sum(mass for mass, _ in totals.values()) == 1
    assert sum(hit for _, hit in totals.values()) == F(".168")
    return totals


@dataclass
class Plan:
    action: str | int
    branches: tuple = ()


def choose(table, price, fees, available=CHECKS, budget=2):
    """Maximize expected net payoff by backward induction on observable rows."""
    mass = sum(row[0] for row in table.values())
    hits = sum(row[1] for row in table.values())
    best_value = max(0, hits - price * mass)
    plan = Plan(BUY if hits > price * mass else PASS)
    if not budget or not mass:
        return best_value, plan

    for query in available:
        if query == SECOND and CURRENT in available:
            continue  # The two fresh reads must be requested in order.
        groups = [{} for _ in range(2 if query == PREFERENCE else 4)]
        for readings, row in table.items():
            groups[readings[query]][readings] = row
        remaining = tuple(q for q in available if q != query)
        choices = [choose(group, price, fees, remaining, budget - 1) for group in groups]
        value = sum(payoff for payoff, _ in choices) - fees[query] * mass
        if value > best_value:
            best_value = value
            plan = Plan(query, tuple(branch for _, branch in choices))
    return best_value, plan


def evaluate(plan, table, price, fees):
    """Score a fixed policy on a fresh population, charging only queries used."""
    total = F(0)
    for readings, (mass, hits) in table.items():
        step = plan
        while isinstance(step.action, int):
            total -= mass * fees[step.action]
            step = step.branches[readings[step.action]]
        if step.action == BUY:
            total += hits - mass * price
    return total


def audit_fees(preference, reference, current=".001"):
    return tuple(F(x) for x in (preference, reference, current, current))


def first_action(plan):
    return LABELS[plan.action] if isinstance(plan.action, int) else plan.action


def compare():
    fees = audit_fees(".001", ".0005")
    cheap_preference = audit_fees(".0002", ".0012")
    free = (F(0),) * 4
    for utility, law in zip((F(".60"), F(".75")), LAWS):
        assert sum(law) == 1
        assert utility * (law[1] + law[3]) == utility * (law[2] + law[3]) == F(".30")
        assert utility * (law[1] + law[2]) + law[3] == F(".552")
    for regime, costs, price, expected_action, expected_gain in (
        ("known", fees, PRICE, PREFERENCE, ".026"),
        ("reversed", fees, PRICE, PREFERENCE, ".026"),
        ("shared", fees, PRICE, REFERENCE, ".000412"),
        ("shared", cheap_preference, PRICE, PREFERENCE, ".00028"),
        ("independent", fees, PRICE, BUY, "0"),
        ("independent", fees, F(".168"), CURRENT, ".006794176"),
    ):
        table = population(regime)
        baseline, _ = choose(table, price, costs, budget=0)
        best, policy = choose(table, price, costs)
        assert evaluate(policy, table, price, costs) == best
        assert (policy.action, best - baseline) == (expected_action, F(expected_gain))
        print(regime, "price", price, "first", first_action(policy),
              "gain", best - baseline, f"({float(best - baseline):.6f})")

    for regime, gross in (("known", ".027"), ("shared", ".00108"), ("independent", "0")):
        table = population(regime)
        baseline, _ = choose(table, PRICE, free, budget=0)
        assert choose(table, PRICE, free)[0] - baseline == F(gross)
        assert choose(table, PRICE, free, (CURRENT, SECOND))[0] == baseline
        if regime == "shared":
            assert choose(table, PRICE, free, budget=1)[0] == baseline
            _, ref_first = choose(table, PRICE, fees)
            _, pref_first = choose(table, PRICE, cheap_preference)
            assert [p.action for p in ref_first.branches] == [BUY, BUY, BUY, PREFERENCE]
            assert [p.action for p in pref_first.branches] == [BUY, REFERENCE]
            assert [p.action for p in ref_first.branches[3].branches] == [BUY, PASS]
            assert [p.action for p in pref_first.branches[1].branches] == [BUY, BUY, BUY, PASS]
            changed = population("independent")
            assert evaluate(ref_first, changed, PRICE, fees) - baseline == F("-.00218")


def learn():
    import numpy as np

    fees = audit_fees(".001", ".0005")
    shared = population("shared")
    independent = population("independent")
    baseline = choose(shared, PRICE, fees, budget=0)[0]
    rows = sorted(shared)
    # A multinomial count table is exactly the histogram of n complete,
    # independently settled handoffs. Training sees the gamble choice and
    # physical outcomes. The mapping and optimal actions have no labels.
    # At use time the plan can inspect only its paid columns.
    probabilities = []
    for key in rows:
        mass, hits = shared[key]
        probabilities.extend((float(mass - hits), float(hits)))
    for size in (4096, 1048576):
        for seed in (431, 1733, 5119):
            counts = np.random.default_rng(seed).multinomial(size, probabilities)
            training = {key: (int(miss + hit), int(hit)) for key, (miss, hit)
                        in zip(rows, counts.reshape(-1, 2))}
            _, plan = choose(training, PRICE, fees)
            usual = evaluate(plan, shared, PRICE, fees) - baseline
            shifted = evaluate(plan, independent, PRICE, fees) - baseline
            print(size, seed, first_action(plan), f"shared {float(usual):+.6f}",
                  f"unannounced reassignment {float(shifted):+.6f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--learn", action="store_true", help="also fit the empirical policies")
    options = parser.parse_args()
    compare()
    if options.learn:
        learn()
