"""Exact M2 comparison of receipts about the same worker and reassigned jobs."""

from collections import defaultdict
from fractions import Fraction
from itertools import product

from m1_pair_receipts import (
    FEE, LAYOUTS, SKILLS, UNIFORM_PRICE, pair_probability, receipts, trade_payoff,
)


HALF = Fraction(1, 2)
ROUTE_FEE = Fraction(1, 50)


def one_probe(retention, tagged):
    """Group physical cases by the receipt the successor actually obtains."""
    groups = defaultdict(lambda: defaultdict(Fraction))
    for layout, worker, replacement in product(LAYOUTS, SKILLS, SKILLS):
        chance = pair_probability(layout)
        for retained, route_mass in ((True, retention), (False, 1 - retention)):
            if not route_mass:
                continue
            second = worker if retained else replacement
            match = worker[layout[0]] == second[layout[1]]
            receipt = (retained if tagged else None, match)
            groups[receipt][chance] += route_mass / (len(LAYOUTS) * len(SKILLS)**2)
    assert sum(sum(row.values()) for row in groups.values()) == 1
    prior = sum(map(pair_probability, LAYOUTS)) / len(LAYOUTS)
    forecasts = {}
    gain = Fraction(0)
    for receipt, weights in groups.items():
        forecast = sum(chance * mass for chance, mass in weights.items()) / sum(weights.values())
        forecasts[receipt] = forecast
        for chance, mass in weights.items():
            gain += mass * (trade_payoff(chance, forecast, UNIFORM_PRICE)
                            - trade_payoff(chance, prior, UNIFORM_PRICE))
    return gain, forecasts


def capped_study(cap):
    """Gain per future offer and mean routing attempts, stopping at first verified mismatch."""
    false_match = HALF**cap
    # Only an all-match prefix can continue. At half retention it takes two
    # routing attempts on average for a new verified same-worker comparison.
    attempts = 2 * sum(((1 + HALF**j) / 2 for j in range(cap)), Fraction(0))
    gain = (1 - false_match) / (128 * (1 + false_match))
    return gain, attempts


def best_verified_cap(offers):
    cost = FEE + ROUTE_FEE
    # The shared layout alone requires 2*k attempts and has prior mass 1/2.
    # Even perfect information is worth only offers/128 against the prior.
    last_cap = int(Fraction(offers, 128) / cost)
    options = []
    for cap in range(last_cap + 1):
        gain, attempts = capped_study(cap)
        options.append((offers * gain - cost * attempts, cap))
    return max(options)


def main():
    assert tuple(map(pair_probability, LAYOUTS)) == (HALF, Fraction(1, 4))
    print("Paired fraction | routing disclosed | gain per offer | net on 200 offers")
    for retention, tagged in ((Fraction(1), False), (HALF, False), (HALF, True), (Fraction(0), False)):
        gain, forecasts = one_probe(retention, tagged)
        expected = retention / 384 if tagged else retention**2 / (128 * (4 - retention**2))
        assert gain == expected
        net = 200 * gain - FEE - (ROUTE_FEE if tagged else 0)
        print(retention, tagged, gain, net, sep=" | ")
        if retention == HALF and tagged:
            assert forecasts[True, True] == Fraction(5, 12)
            assert forecasts[True, False] == Fraction(1, 4)
            assert forecasts[False, True] == forecasts[False, False] == Fraction(3, 8)
        if retention == HALF and not tagged:
            assert forecasts[None, True] == Fraction(2, 5)
            assert forecasts[None, False] == Fraction(1, 3)

    # With half retention and symmetric tag errors, each reported route has
    # mass 1/2. Its conditional retention rate is either 1-error or error.
    for error in (Fraction(1, 20), Fraction(1, 10)):
        gains = [one_probe(r, tagged=False)[0] for r in (1 - error, error)]
        net = 200 * sum(gains) / 2 - FEE - ROUTE_FEE
        print("Known route error", error, "net gain on 200 offers", round(float(net), 5))

    prior_return, _ = receipts(0)
    for cap in range(6):
        gain, attempts = capped_study(cap)
        full_return, same_worker_comparisons = receipts(cap)
        assert gain == full_return - prior_return
        assert attempts == 2 * same_worker_comparisons
    print("Offers | best verified cap | net gain | false shared-layout verdict if distinct")
    for offers, expected_cap in ((200, 3), (600, 5)):
        net, cap = best_verified_cap(offers)
        assert cap == expected_cap
        print(offers, cap, net, HALF**cap, sep=" | ")


if __name__ == "__main__":
    main()
