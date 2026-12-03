"""Competing accounts of a workshop inferred from signed physical evidence.

An offset list is a candidate account, not an oracle label per appointment.
Candidate likelihoods integrate out the unobserved Boolean update table.
"""

from dataclasses import dataclass
from functools import cache
from itertools import combinations

import numpy as np

from translating_workshop import reverse_at_zero
from workshop_records import OUTSIDE, PRACTICE, game, lamps


FAMILY = tuple(u for size in range(4) for u in combinations(range(-2, 3), size))
NATIVE = (-1, 0, 1)
ROUTES = ("aligned", "reversed", "fresh", "fresh reversed")
BETA, ETA = .01, .01  # independent record replacement and lamp flip
CAP = .06


@cache
def transition(offsets, width):
    """Row per possible Boolean rule table, columns are local ring states."""
    nrules = 1 << (1 << len(offsets))
    rules = np.arange(nrules, dtype=np.int32)[:, None]
    states = np.arange(1 << width, dtype=np.int32)
    table = np.zeros((nrules, len(states)), dtype=np.int32)
    for site in range(width):
        context = np.zeros_like(states)
        for offset in offsets:
            context = 2 * context + ((states >> ((site + offset) % width)) & 1)
        table |= ((rules >> context) & 1) << site
    return table


def after(offsets, width, starts, steps):
    table = transition(offsets, width)
    states = np.broadcast_to(starts, (len(table), len(starts)))
    indices = np.arange(len(table))[:, None]
    for _ in range(steps):
        states = table[indices, states]
    return states


@cache
def outside(width):
    return np.array([x for x in range(1 << width) if x.bit_count() == width // 2])


@cache
def mirror(width):
    xs = outside(width)
    return np.searchsorted(xs, [reverse_at_zero(int(x), width) for x in xs])


@cache
def hardware(offsets, width=9, steps=3):
    B = after(offsets, 7, PRACTICE & ~1, 2)
    Y = after(offsets, width, outside(width), steps) & 1
    return B, Y


def distributions(offsets, u, width=9, steps=3):
    """Distribution of board, outside cut, and joint mass of board and a lit lamp."""
    B, Y = hardware(offsets, width, steps)
    boards = B[:, u]
    n = len(boards)
    mass = (1 - BETA) * np.bincount(boards, minlength=128) / n + BETA / 128
    joint = np.zeros((128, Y.shape[1]), dtype=np.int32)
    np.add.at(joint, boards, Y)
    prior = Y.mean(axis=0)
    both = (1 - BETA) * joint / n + BETA * prior / 128
    joint_lit = (1 - 2 * ETA) * both + ETA * mass[:, None]
    marginal = (1 - 2 * ETA) * prior + ETA
    return mass, marginal, joint_lit


def routed(mass, marginal, joint, width, route):
    if route == "reversed" or route == "fresh reversed":
        flip = mirror(width)
        marginal = marginal[flip]
        joint = joint[:, flip]
    if route == "fresh" or route == "fresh reversed":
        joint = mass[:, None] * marginal
    elif route == "mixed":
        flip = mirror(width)
        joint = (joint + joint[:, flip]) / 2
        marginal = (marginal + marginal[flip]) / 2
    return marginal, joint


@dataclass
class Receipts:
    u: np.ndarray
    x: np.ndarray
    board: np.ndarray
    lamp: np.ndarray
    saved: np.ndarray
    sale: np.ndarray


def appointments(count, seed, offsets, route, levels, width=9, steps=3):
    """Public context and privately acquired fields. Unobserved fields are masked."""
    rng = np.random.default_rng(seed)
    B, Y = hardware(offsets, width, steps)
    true_rule = rng.integers(len(B), size=count)
    fresh_rule = rng.integers(len(B), size=count)
    u = rng.integers(len(PRACTICE), size=count)
    x = rng.choice(levels, size=count)
    flip = rng.random(count) < .5
    if route == "mixed":
        x_physical = np.where(flip, mirror(width)[x], x)
    else:
        x_physical = mirror(width)[x] if "reversed" in route else x
    r = fresh_rule if "fresh" in route else true_rule
    lamp = Y[r, x_physical].astype(bool) ^ (rng.random(count) < ETA)
    board = np.where(rng.random(count) < BETA, rng.integers(128, size=count), B[true_rule, u])
    saved = rng.random(count) < .5
    light_right = rng.random(count) < .5
    price = rng.random(count)
    cut = .25 + .5 * (outside(width)[x] & 1)
    sale = price < np.where(light_right, cut, 1 - cut)
    cash = (light_right == lamp) - price
    delivered = cash + price > .5
    signed = np.where(light_right, delivered, ~delivered)
    assert np.array_equal(signed[sale], lamp[sale])
    return Receipts(u, x, np.where(saved, board, -1), np.where(sale, signed, -1), saved, sale)


@cache
def split_levels():
    xs = outside(9)
    keys = np.minimum(xs, xs[mirror(9)])
    families = sorted(set(keys.tolist()))
    selected = set(np.random.default_rng(20261202).permutation(families)[::5])
    held = np.array([k in selected for k in keys])
    return np.flatnonzero(~held), np.flatnonzero(held)


def verify_physics():
    boards, future = hardware(NATIVE)
    assert np.array_equal(boards, game("everyone wins")[0][:, :, 0])
    assert np.array_equal(future, lamps())
    assert np.array_equal(outside(9), OUTSIDE)
    for width in (7, 9, 11):
        assert np.array_equal(mirror(width)[mirror(width)], np.arange(len(outside(width))))
    for u in (0, 20, 34):
        for offsets in FAMILY:
            m, b, joint = distributions(offsets, u)
            assert abs(m.sum() - 1) < 1e-12 and np.all(m > 0)
            assert np.allclose(joint.sum(axis=0), b, rtol=0, atol=1e-13)
            assert np.all(joint > 0) and np.all(joint < m[:, None])


if __name__ == "__main__":
    verify_physics()
    print("Native account reproduces signed W9 boards and lamps. 26 neighborhood families.")
