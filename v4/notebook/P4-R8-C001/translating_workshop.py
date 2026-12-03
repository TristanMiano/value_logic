"""Physical calibration of a relative handedness in two workshops.

All quoted second moments and policy comparisons are exact rational sums.
The sole cross-office reference is the option to buy a signed orientation mark.
"""

from fractions import Fraction as F
from functools import cache

import numpy as np

from workshop_records import OUTSIDE, board_premium, files, lamp_counts, lamps


def reverse_at_zero(x, width):
    return sum(((x >> (-j % width)) & 1) << j for j in range(width))


def mirror_rule(r):
    return sum(((r >> (4 * (j & 1) + (j & 2) + (j >> 2))) & 1) << j for j in range(8))


@cache
def mirror_indices():
    index = {int(x): i for i, x in enumerate(OUTSIDE)}
    return np.array([index[reverse_at_zero(int(x), 9)] for x in OUTSIDE])


def moments(h):
    """Averaged square of even/odd forecast changes, for one pre-board file."""
    mirror = mirror_indices()
    counts = lamp_counts(h.members)
    assert np.array_equal(counts, counts[mirror])  # automatic titles only
    n = len(h.members)
    even, odd = F(0), F(0)
    for _, group in h.boards:
        m = len(group)
        full = lamp_counts(group)
        # Common denominator is 2*m*n. Keep exact integer numerators.
        sym = (full + full[mirror]) * n - 2 * counts * m
        anti = (full - full[mirror]) * n
        assert int(sym @ anti) == 0
        unit = F(m, n * len(OUTSIDE) * (2 * m * n)**2)
        even += int(sym @ sym) * unit
        odd += int(anti @ anti) * unit
    assert (even + odd) / 2 == board_premium(h)
    return even, odd


def archive_policy(parts, share, average_sign, board_fee, mark_fee):
    returns, counts = F(0), [0, 0, 0]
    for even, odd in parts:
        board = share**2 * (even + average_sign**2 * odd) / 2
        mark = share**2 * (1 - average_sign**2) * odd / 2
        options = (0, board - board_fee, board + mark - board_fee - mark_fee)
        chosen = max(range(3), key=options.__getitem__)
        returns += options[chosen]
        counts[chosen] += 1
    return float(returns / len(parts)), counts


def main():
    full = lamps()
    mirror = mirror_indices()
    rules = np.array([mirror_rule(r) for r in range(256)])
    assert np.array_equal(full[rules], full[:, mirror])
    print("self-mirror rules, central-job mirror equivalents",
          np.sum(rules == np.arange(256)), np.sum(np.all(full == full[rules], axis=1)))
    print("outside starts invariant under reflection", np.sum(mirror == np.arange(len(mirror))))
    roots = files("everyone wins")
    parts = [moments(h) for h in roots]
    even, odd = (sum(col) / len(parts) for col in zip(*parts))
    print("even and odd mean squares", float(even), float(odd), "fraction of full premium from axes",
          float(odd / (even + odd)))
    print("pre-board files with nonzero orientation demand", sum(v > 0 for _, v in parts))
    print("price of perfect marker after free custody, before board and outside",
          float(odd / 2), "range", *(float(fn(v / 2 for _, v in parts)) for fn in (min, max)))
    for shared in (F(1), F(1, 2)):
        for board_fee, mark_fee in ((F(1, 25), F(1, 200)), (F(1, 25), F(1, 100)),
                                    (F(1, 100), F(1, 1000)), (F(3, 100), F(18, 1000))):
            value, choice = archive_policy(parts, shared, F(0), board_fee, mark_fee)
            print("share/fees", shared, board_fee, mark_fee, "value", round(value, 7), "choices", choice)
    h = next(h for h in roots if h.initial == int("0001011"[::-1], 2))
    board = int("0101011"[::-1], 2)
    group = dict(h.boards)[board]
    j = int(np.where(OUTSIDE == int("011110000"[::-1], 2))[0][0])
    qs = [F(int(lamp_counts(g)[i]), len(g)) for g, i in
          ((group, j), (group, mirror[j]), (h.members, j))]
    print("worked file: native, mirrored and independent lamp", *qs)
    assert qs[0] == F(7, 10)


if __name__ == "__main__":
    main()
