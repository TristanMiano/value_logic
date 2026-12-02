"""The observable W9 practice files and the law of a later lamp.

The rule numbers below are a theorist's enumeration. A custodian sees a public
file and, after paying, its signed board. A successor never receives a rule ID.
Run from any working directory with Python and NumPy.
"""

from dataclasses import dataclass
from fractions import Fraction as F
from functools import cache
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "P4-R9-C002"))
from workshop import PROBES, RULES, advance, best_test, dynamics, fee, jobs, partition, score


PRACTICE = np.array([u for u in range(128) if u.bit_count() == 3])
OUTSIDE = np.array([x for x in range(512) if x.bit_count() == 4])
CASES = len(RULES) * len(PRACTICE)


@cache
def lamps():
    return advance(OUTSIDE, 9, 3) & 1


@cache
def game(course):
    final = np.stack([advance((PRACTICE & ~1) | a, 7, 2) for a in (0, 1)], axis=2)
    if course == "everyone wins":
        return final, np.ones_like(final)
    return final, jobs(7, 3, 2)[course][0]


@cache
def player_test(course):
    _, titles = game(course)
    return best_test({p: score(p, (titles, 1)) for p in PROBES})


@dataclass(frozen=True)
class File:
    reading: int | None
    initial: int
    control: int
    title: int
    members: tuple
    boards: tuple  # pairs (signed board, compatible rules)

    @property
    def mass(self):
        return F(len(self.members), CASES)


def split(members, reports):
    return tuple((int(y), tuple(int(r) for r in members[reports == y]))
                 for y in np.unique(reports))


@cache
def files(course):
    probe = player_test(course)
    final, titles = game(course)
    result = []
    for group in partition(probe):
        reading = None if probe is None else int(dynamics(7)[group[0], int(probe[::-1], 2)])
        actions = titles[group].sum(axis=0).argmax(axis=1)
        for i, (initial, action) in enumerate(zip(PRACTICE, actions)):
            for title, coarse in split(group, titles[group, i, action]):
                members = np.array(coarse)
                boards = split(members, final[members, i, action])
                result.append(File(reading, int(initial), int(action), title, coarse, boards))
    assert sum(len(h.members) for h in result) == CASES
    return tuple(result)


@cache
def lamp_counts(members):
    return lamps()[list(members)].sum(axis=0)


@cache
def squared_mass(members):
    """Group mass times E_x[p_group(x)^2 / 2], in units of one rule."""
    counts = lamp_counts(members)
    return F(int(counts @ counts), 2 * len(OUTSIDE) * len(members))


@cache
def correct_mass(members):
    counts = lamp_counts(members)
    return F(int(np.maximum(counts, len(members) - counts).sum()), len(OUTSIDE))


def board_premium(h):
    return (sum(squared_mass(group) for _, group in h.boards)
            - squared_mass(h.members)) / len(h.members)


def total_value(course, mass_fn, detail):
    total = F(0)
    for h in files(course):
        if detail:
            total += sum(mass_fn(group) for _, group in h.boards)
        else:
            total += mass_fn(h.members)
    return total / CASES


@cache
def premiums(course):
    return tuple((h.mass, board_premium(h)) for h in files(course))


def tariff(course, transport, charge):
    """Same rule with probability transport, a fresh uniform rule otherwise."""
    coarse = total_value(course, squared_mass, False)
    baseline = squared_mass(tuple(range(256))) / 256
    title = baseline + transport**2 * (coarse - baseline)
    always_gain = F(0)
    selective_gain = F(0)
    share = F(0)
    for mass, d in premiums(course):
        net = transport**2 * d - charge
        always_gain += mass * net
        if net > 0:  # ties save the storage fee
            selective_gain += mass * net
            share += mass
    return title, title + always_gain, title + selective_gain, share


def main():
    for course in ("exactly three", "everyone wins"):
        probe = player_test(course)
        title = total_value(course, correct_mass, False)
        board = total_value(course, correct_mass, True)
        print(course, "test", probe, "test fee", fee(probe), "decision files", len(files(course)))
        print("  earlier outside accuracy, title and board", float(title), float(board))
        assert round(float(title), 5) == (0.91960 if course == "exactly three" else 0.56638)
        assert round(float(board), 5) == (0.97265 if course == "exactly three" else 0.77300)
        for transport in (F(0), F(1, 4), F(1, 2), F(3, 4), F(1)):
            for charge in (F(1, 100), F(1, 25)):
                values = tariff(course, transport, charge)
                assert values[2] >= max(values[:2])
                print(" ", transport, charge, *(round(float(x), 7) for x in values))
        d_values = [d for _, d in premiums(course)]
        print("  conditional board premium range", min(d_values), max(d_values))


if __name__ == "__main__":
    main()
