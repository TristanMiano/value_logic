"""Voluntarily retained W9 boards supply the evidence on which two schools reproduce.

All numbers use natural log units. The simulated schools update only from
settled, signed tickets. Hidden rule numbers drive the apparatus and are never
passed to the schools. Equal numbers in expectation of light and dark buyers
make a paid observation equally likely at every quoted probability.
"""

import argparse
from dataclasses import dataclass
from functools import cache

import numpy as np

from workshop_records import OUTSIDE, PRACTICE, board_premium, files, game, lamp_counts, lamps


ERROR = .1
MAX_FEE = .06
COURSE = "everyone wins"


def observed(probability):
    return ERROR + (1 - 2 * ERROR) * probability


def kl(a, b):
    return a * np.log(a / b) + (1 - a) * np.log((1 - a) / (1 - b))


@dataclass
class Market:
    ceiling: np.ndarray
    linked: np.ndarray
    fresh: np.ndarray
    physical_board: np.ndarray
    info_linked: np.ndarray
    info_fresh: np.ndarray


@cache
def market():
    readings = files(COURSE)
    linked = np.full((len(PRACTICE), 128, len(OUTSIDE)), np.nan)
    fresh = observed(lamps().mean(axis=0))
    maximum = np.zeros(len(PRACTICE))
    info1 = np.zeros(len(PRACTICE))
    info0 = np.zeros(len(PRACTICE))
    for u, h in enumerate(readings):
        assert PRACTICE[u] == h.initial and h.control == 0
        maximum[u] = (1 - 2 * ERROR)**2 * float(board_premium(h))
        for board, members in h.boards:
            a = observed(lamp_counts(members) / len(members))
            linked[u, board] = a
            mass = len(members) / 256
            info1[u] += mass * kl(a, fresh).mean()
            info0[u] += mass * kl(fresh, a).mean()
    assert maximum.max() < MAX_FEE
    return Market(maximum, linked, fresh, game(COURSE)[0][:, :, 0], info1, info0)


def rates():
    m = market()
    # Multiply by 1/2 for observing the outcome only on ticket purchases.
    k1 = np.mean(m.ceiling / MAX_FEE * m.info_linked) / 2
    k0 = np.mean(m.ceiling / MAX_FEE * m.info_fresh) / 2
    all1, all0 = m.info_linked.mean() / 2, m.info_fresh.mean() / 2
    return k1, k0, all1, all0


def society(truth, bonus, sponsor, n, horizon, seed):
    m = market()
    rng = np.random.default_rng(seed)
    odds = np.zeros(n)
    factual = np.zeros(n)
    sum_p2 = np.zeros(n)
    retained = np.zeros(n)
    settled = np.zeros(n)
    returns = np.zeros(n)
    for _ in range(horizon):
        p = np.exp(-np.logaddexp(0., -odds))
        sum_p2 += p**2
        u = rng.integers(len(PRACTICE), size=n)
        old = rng.integers(256, size=n)
        fee = rng.random(n) * MAX_FEE
        patron = rng.random(n) < sponsor
        keep = patron | (fee < p**2 * m.ceiling[u])
        x = rng.integers(len(OUTSIDE), size=n)
        replacement = rng.integers(256, size=n)
        true_rule = old if truth == 1 else replacement
        physical = lamps()[true_rule, x]
        y = physical ^ (rng.random(n) < ERROR)
        board = m.physical_board[old, u]
        a = m.linked[u, board, x]
        b = m.fresh[x]
        q = np.where(keep, b + p * (a - b), b)
        wants_light = rng.random(n) < .5
        price = rng.random(n)
        buy = price < np.where(wants_light, q, 1 - q)
        cash = np.where(buy, (wants_light == y) - price, 0)
        returns += cash - keep * fee
        read = keep & buy
        increment = np.zeros(n)
        increment[read] = np.where(y[read], np.log(a[read] / b[read]),
                                   np.log((1 - a[read]) / (1 - b[read])))
        factual += increment
        odds += bonus + increment
        retained += keep
        settled += read
    assert np.allclose(odds - factual, horizon * bonus, atol=1e-7)
    return {"linked_share_above_half": np.mean(odds > 0),
            "receipt_only_correct": np.mean((2 * truth - 1) * factual > 0)
                                    + .5 * np.mean(factual == 0),
            "mean_squares": sum_p2.mean() / horizon,
            "retained": retained.mean() / horizon,
            "signed_settlements": settled.mean() / horizon,
            "outside_net": returns.mean() / horizon}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--markets", type=int, default=256)
    parser.add_argument("--rounds", type=int, default=8192)
    args = parser.parse_args()
    k1, k0, a1, a0 = rates()
    print("physical evidence per round; voluntary coefficient and always-retain rate")
    print("linked", k1, a1, "fresh", k0, a0)
    sponsor = k1 / (4 * a1)
    print("minimum sponsor share for strict positive drift at all interior beliefs",
          sponsor, "(strict inequality gives a uniform margin)")
    for truth, bonus, patron in ((1, 0., 0.), (0, 0., 0.),
                                (1, -k1 / 4, 0.), (1, -k1 / 4, sponsor + .05),
                                (0, k0 / 4, 0.)):
        out = society(truth, bonus, patron, args.markets, args.rounds, 20261202)
        print(truth, round(bonus, 6), round(patron, 6), {k: round(float(v), 6) for k, v in out.items()})


if __name__ == "__main__":
    main()
