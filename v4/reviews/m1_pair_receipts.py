"""Replay M1's paid pair-project comparison using the W6 and W7 programs."""

from collections import defaultdict
from fractions import Fraction
from itertools import product
from pathlib import Path
import sys

NOTEBOOK = Path(__file__).resolve().parents[1] / "notebook"
sys.path.insert(0, str(NOTEBOOK / "P4-R6-C001"))
sys.path.insert(0, str(NOTEBOOK / "P4-R7-C001"))

from goal_geometry import trade_payoff
from task_selection import FEE, LAYOUTS, probes


SKILLS = tuple(product((0, 1), repeat=2))
UNIFORM_PRICE = [(Fraction(0), Fraction(1), Fraction(1))]


def pair_probability(layout):
    """Chance that one new worker succeeds on both jobs 0 and 1."""
    successes = sum(bits[layout[0]] * bits[layout[1]] for bits in SKILLS)
    return Fraction(successes, len(SKILLS))


def receipts(depth):
    # Each layout and full sequence of probe workers is equally likely.
    # Mask the layout using only the report and stopping time visible to the buyer.
    by_report = defaultdict(list)
    for layout in LAYOUTS:
        chance = pair_probability(layout)
        for workers in product(SKILLS, repeat=depth):
            by_report[probes(layout, workers)].append(chance)

    cases = sum(map(len, by_report.values()))
    gross = Fraction(0)
    pairs = 0
    for (_, spent), chances in by_report.items():
        forecast = sum(chances) / len(chances)
        gross += sum(trade_payoff(p, forecast, UNIFORM_PRICE) for p in chances)
        pairs += spent * len(chances)
    return gross / cases, Fraction(pairs, cases)


def main():
    base, _ = receipts(0)
    same, different = map(pair_probability, LAYOUTS)
    perfect = sum(trade_payoff(p, p, UNIFORM_PRICE) for p in (same, different)) / 2
    opposite = (trade_payoff(same, different, UNIFORM_PRICE)
                + trade_payoff(different, same, UNIFORM_PRICE)) / 2
    assert perfect - opposite == Fraction(1, 32)
    assert perfect - base == Fraction(1, 128)
    print("Known layout, gain against opposite and pooled forecasts:", perfect - opposite, perfect - base)

    expected_pairs = (0, 1, Fraction(7, 4))
    expected_gain = (0, Fraction(1, 384), Fraction(3, 640))
    expected_net = (0, Fraction(-3, 640), Fraction(1, 640))
    print("Probe cap | mean pairs | gross gain per offer | net gain on 75 offers")
    for depth in range(3):
        gross, pairs = receipts(depth)
        gain = gross - base
        net = 75 * gain - FEE * pairs
        assert (pairs, gain, net) == (expected_pairs[depth], expected_gain[depth], expected_net[depth])
        print(depth, pairs, gain, net, sep=" | ")


if __name__ == "__main__":
    main()
