"""Enumerate all binary radius-one rules, courses and held-out operations."""

from fractions import Fraction as F
from functools import cache

import numpy as np


PROBES = (None, "0000000", "0001000", "0011100", "0101010", "0010111")
RULES = np.arange(256)


def fee(probe):
    return F(0) if probe is None else F(25 + 10 * probe.count("1"), 1000)


@cache
def dynamics(width):
    """Lookup table indexed by Wolfram rule number and the integer ring state."""
    table = np.zeros((256, 1 << width), dtype=np.int64)
    states = np.arange(1 << width)
    for pos in range(width):
        left = states >> ((pos - 1) % width) & 1
        center = states >> pos & 1
        right = states >> ((pos + 1) % width) & 1
        triple = 4 * left + 2 * center + right
        table |= ((RULES[:, None] >> triple & 1) << pos)
    return table


def advance(states, width, steps):
    board = np.broadcast_to(states, (256, len(states)))
    for _ in range(steps):
        board = dynamics(width)[RULES[:, None], board]
    return board


def reflection(word, width):
    bits = tuple(word >> i & 1 for i in range(width))
    return any(all(bits[i] == bits[(k - i) % width] for i in range(width)) for k in range(width))


@cache
def partition(probe):
    if probe is None:
        return (RULES,)
    # The displayed string lists cells from index zero upwards.
    start = int(probe[::-1], 2)
    receipt = dynamics(7)[:, start]
    return tuple(np.flatnonzero(receipt == value) for value in np.unique(receipt))


def jobs(width, lights, steps):
    initial = np.array([s for s in range(1 << width) if s.bit_count() == lights])
    board = np.stack([advance((initial & ~1) | action, width, steps) for action in (0, 1)], axis=2)
    counts = np.array([s.bit_count() for s in range(1 << width)])[board]
    if width == 7:
        reflective = np.array([reflection(s, width) for s in range(1 << width)])
        return {"center lit": (board & 1, 1),
                "neighbor differs": ((board ^ (board >> 1)) & 1, 1),
                "exactly three": (counts == 3, 1),
                "a reflection": (reflective[board], 1)}
    center = advance(initial, width, steps) & 1
    predictions = np.stack((center == 0, center == 1), axis=2)
    return {"suppress load": (width - counts, width), "keep quota": ((3 <= counts) & (counts <= 5), 1),
            "forecast lamp": (predictions, 1)}


def score(probe, job, fresh=False):
    """Optimize on the posterior of the practiced rule. Optionally deploy on a fresh uniform rule."""
    payoff, unit = job
    n_rules, n_levels, _ = payoff.shape
    denominator = n_rules * n_levels * unit
    numerator = 0
    pooled = payoff.sum(axis=0)
    for group in partition(probe):
        sums = payoff[group].sum(axis=0)
        choices = sums.argmax(axis=1)
        if fresh:
            numerator += len(group) * pooled[np.arange(n_levels), choices].sum()
        else:
            numerator += sums.max(axis=1).sum()
    return F(int(numerator), denominator * (n_rules if fresh else 1))


def best_test(values):
    return max(PROBES, key=lambda p: (values[p] - fee(p), -fee(p)))


def main():
    courses = jobs(7, 3, 2)
    outside = jobs(9, 4, 3)
    gains = {name: {probe: score(probe, job) for probe in PROBES} for name, job in outside.items()}
    print("probe, fee, disclosed rule bits, independent job gross scores")
    for p in PROBES:
        print(p, float(fee(p)), (len(partition(p))).bit_length()-1,
              *(round(float(gains[name][p]), 6) for name in outside))
        assert len({len(group) for group in partition(p)}) == 1
    for name, job in courses.items():
        values = {p: score(p, job) for p in PROBES}
        selected = best_test(values)
        print("course, test, base, gross, net", name, selected, float(values[None]),
              float(values[selected]), float(values[selected]-fee(selected)))
        assert values[selected] - fee(selected) >= values[None]
    print("external direct, passive random gross, direct net, blind reuse on a fresh rule")
    for name, job in outside.items():
        values = gains[name]
        selected = best_test(values)
        blind = {p: score(p, job, fresh=True) for p in PROBES}
        print(name, selected, float(sum(values[p] for p in PROBES[1:])/5),
              float(values[selected] - fee(selected)), [round(float(blind[p]), 6) for p in PROBES])
        assert all(v <= values[None] for v in blind.values())
        assert all(v >= values[None] for v in values.values())


if __name__ == "__main__":
    main()
