"""Two offices can finance learning whether a game's records travel.

The first office holds an option on the second office's net return. It sees
the settlement of an outside lamp ticket only if it actually purchases it.
Universal titles isolate the information in the archived physical board.
"""

from collections import Counter
from fractions import Fraction as F
from functools import cache

import numpy as np

from workshop_records import (
    OUTSIDE, board_premium, files, lamp_counts, squared_mass, tariff,
)


COURSE = "everyone wins"
ALL = tuple(range(256))
BASE = squared_mass(ALL) / len(ALL)


@cache
def menu():
    counts = Counter()
    for h in files(COURSE):
        counts[board_premium(h)] += h.mass
    return tuple(counts.items())


def last_value(prior, price):
    return BASE + sum(mass * max(0, prior**2 * d - price) for d, mass in menu())


def trade_value(q):
    """Integral of (q-price)_+ against a fresh uniform price, including q > 1."""
    if q <= 0:
        return 0
    if q < 1:
        return q**2 / 2
    return q - F(1, 2)


@cache
def paired_forecasts(members):
    baseline = lamp_counts(ALL)
    counts = Counter(zip(lamp_counts(members).tolist(), baseline.tolist()))
    return tuple((F(a, len(members)), F(b, len(ALL)), n) for (a, b), n in counts.items())


@cache
def file_forecasts(h):
    """Distribution of old conditional forecasts before observing x or board."""
    counts = Counter()
    for _, group in h.boards:
        for linked, fresh, n in paired_forecasts(group):
            counts[linked, fresh] += len(group) * n
    denom = len(h.members) * len(OUTSIDE)
    return tuple((linked, fresh, F(n, denom)) for (linked, fresh), n in counts.items())


def posterior_values(prior, linked, fresh):
    """Two regimes; a physical ticket produces one observable binary outcome."""
    q = prior * linked + (1 - prior) * fresh
    yes = prior * linked / q if q else prior
    no = prior * (1 - linked) / (1 - q) if q < 1 else prior
    return q, yes, no


def compare(prior, cost, future_weight=F(1)):
    fallback = last_value(prior, cost)

    @cache
    def future(t):
        return last_value(t, cost)

    @cache
    def transaction(linked, fresh):
        q, yes, no = posterior_values(prior, linked, fresh)
        option = future_weight * (q * future(yes) + (1 - q) * future(no) - fallback)
        assert option >= 0
        return trade_value(q + option), trade_value(q), min(1, q + option) - q

    choices = []
    for h in files(COURSE):
        dynamic, static, extra_buys = 0, 0, 0
        for linked, fresh, prob in file_forecasts(h):
            full, myopic, extra = transaction(linked, fresh)
            dynamic += prob * full
            static += prob * myopic
            extra_buys += prob * extra
        myopic_edge = static - BASE - cost
        assert myopic_edge == prior**2 * board_premium(h) - cost
        choices.append((h.initial, h.mass, myopic_edge, dynamic - BASE - cost, extra_buys))

    one = sum(m for _, m, edge, _, _ in choices if edge > 0)
    two = sum(m for _, m, _, edge, _ in choices if edge > 0)
    gain = sum(m * max(0, edge) for _, m, _, edge, _ in choices)
    return one, two, gain, choices


def main():
    p = F(1, 2)
    for fee in (F(1, 100), F(3, 200), F(2, 125), F(1, 50)):
        one, two, gain, decisions = compare(p, fee)
        expected_one = tariff(COURSE, p, fee)[3]
        assert one == expected_one <= two
        print("price", fee, "first office saves (one vs two)", float(one), float(two),
              "extra first-office value over no first archive", round(float(gain), 7))
        switches = sorted((edge2, u, edge1, extra) for u, _, edge1, edge2, extra in decisions
                          if edge1 <= 0 < edge2)
        if switches:
            edge2, u, edge1, extra = switches[-1]
            print("  practice board", format(u, "07b")[::-1], "myopic and two-office margin",
                  round(float(edge1), 8), round(float(edge2), 8),
                  "extra ticket exercises after saving", round(float(extra), 7))
    one, two, gain, _ = compare(p, F(2, 125), F(0))
    assert one == two and gain == 0
    h = next(h for h in files(COURSE) if h.initial == int("0001011"[::-1], 2))
    members = dict(h.boards)[int("0101011"[::-1], 2)]
    x = OUTSIDE.tolist().index(int("011110000"[::-1], 2))
    a = F(int(lamp_counts(members)[x]), len(members))
    b = F(int(lamp_counts(ALL)[x]), 256)
    q, yes, no = posterior_values(p, a, b)
    assert (a, b, q, yes, no) == (F(7, 10), F(115, 256), F(1471, 2560), F(896, 1471), F(128, 363))
    assert b < F(55, 100) < q
    assert [tariff(COURSE, t, F(2, 125))[3] for t in (yes, no)] == [F(26, 35), 0]
    print("worked files at price .55", a, b, q, yes, no, "future archiving", F(26, 35), 0)


if __name__ == "__main__":
    main()
