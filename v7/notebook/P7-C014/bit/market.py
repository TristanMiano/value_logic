"""A price for amending a standard when a light carries no instruction. P7-C014."""
from pathlib import Path
import argparse
import csv
import math

import numpy as np
from numba import njit, prange, set_num_threads

ALPHA = DISC = 0.9
BET = ALPHA * DISC
SIG = 1. - BET
W = .018
F = 2 * W * W / (1 - DISC)
A = .9
C = BET * (1 + DISC) * A ** 2
B = W * A
# Tuple gives intended next lamp at (refuse 0, refuse 1, accept 0, accept 1).
FLIP, LAST, REVERSE, HOLD = (0, 1, 1, 0), (0, 0, 1, 1), (1, 0, 0, 1), (0, 1, 0, 1)
CASES = dict(flip=FLIP, last=LAST, reverse=REVERSE, hold=HOLD, matched=FLIP, expire=FLIP)


@njit
def future(state, cutoff, n, m, err, route, expires, seed):
    """One paired-price experiment, mean willingness without a charge today."""
    np.random.seed(seed)
    total = 0.
    for _ in range(n):
        left = state   # refuse
        right = 2 + state  # amend
        x, y = 0., (0. if expires else B)
        gain = -2 * B * B
        discount = DISC
        while np.random.random() < ALPHA:
            # Same recording error, weather, price in both possible histories.
            error = int(np.random.random() < err)
            i = route[left] ^ error
            j = route[right] ^ error
            fee = np.random.random()
            take1, take2 = int(fee < cutoff[i]), int(fee < cutoff[j])
            left, right = i + 2 * take1, j + 2 * take2
            # First performance already adjusted. Common work bills cancel.
            gain += discount * ((x - m) ** 2 - (y - m) ** 2)
            x1, y1 = x + B * take1, y + B * take2
            gain += discount * (x1 ** 2 - y1 ** 2 + (take1 - take2) * (B * B + fee * F))
            if not expires:
                x, y = x1, y1
            discount *= DISC
        # Retirement with both performances clean forever.
        total += gain + 2 * discount * (x ** 2 - y ** 2) / (1 - DISC)
    return total / (n * F)


@njit(parallel=True)
def learn(seeds, initial, n, epochs, rate, gain, err, route, matched, expires):
    m = (gain + A * A) * W * SIG / (A * (1 - DISC) * BET)
    paths = np.empty((len(seeds), epochs, 2))
    for k in prange(len(seeds)):
        p = initial[k].copy()
        for t in range(epochs):
            for i in range(2):
                seed = seeds[k, t, 0 if matched else i]
                bid = future(i, p, n, m, err, route, expires, seed)
                paths[k, t, i] = p[i] + rate * (min(1., max(0., bid)) - p[i])
            p = paths[k, t].copy()
    return paths


def evaluate(p, gain, err, route, expires=False):
    """Exact values and price ceilings assuming all future holders use p."""
    lamp = np.asarray(route, dtype=float).reshape(2, 2)
    prob = err + (1 - 2 * err) * lamp
    u, v = np.stack((1. - prob, prob), axis=-1)
    wait = np.eye(2) - BET * (u + p[:, None] * (v - u))
    count = np.linalg.solve(wait, p)
    gross = gain - C * (v @ count) if not expires else np.full(2, -2 * B * B / F)
    value = np.linalg.solve(wait, p * (gross - p / 2))
    bid = gross + BET * (v - u) @ value
    return value, bid, count


def branch(gain, err):
    """Return higher and lower cutoff of separated solution when available."""
    r = 1. - 2 * err
    q = SIG * gain / (SIG + C)
    d = 1 - BET * r
    D = math.sqrt(C * r * d)
    if D <= d + 2 * BET * r * q:
        return np.array([q, q])
    mid = (D - d) / (2 * BET * r)
    diff = math.sqrt((mid - q) * (SIG + C) * D / (2 * BET * r * C))
    if diff < mid:
        return np.array([mid + diff, mid - diff])
    low, high = 0., 1.
    for _ in range(64):
        h = (low + high) / 2
        L = h * (1 + C * err / SIG / (d + BET * r * h) + BET * r * h / (2 * d))
        if L < gain:
            low = h
        else:
            high = h
    return np.array([h, 0.])


def record(paths, name, gain, err, route, tail=128):
    for i, path in enumerate(paths):
        p = path[-tail:].mean(axis=0)
        value, bid, count = evaluate(p, gain, err, route, name == 'expire')
        k = int(np.argmax(p))
        q = gain * SIG / (SIG + C) if name != 'expire' else 0.
        no_lamp = q * q / (2 * SIG)
        response = bid.clip(0, 1)
        regret = (response - p) * (bid - (response + p) / 2)
        earlier = path[-tail:-tail // 2].mean(axis=0)
        later = path[-tail // 2:].mean(axis=0)
        stable = (later[0] - later[1]) * (earlier[0] - earlier[1]) > 0
        yield dict(L=gain, error=err, name=name, school=i,
                   p0=p[0], p1=p[1], gap=abs(p[0] - p[1]),
                   price_high=value[k] - no_lamp, price_low=value[1-k] - no_lamp,
                   reset=value[k] - value[1-k], stable=int(stable),
                   regret=regret.mean(), discounted_changes=count.mean())


def study(seed=14701, schools=128, trials=192, epochs=512, rate=.12):
    seeds = np.random.default_rng(seed).integers(2**32, size=(schools, epochs, 2), dtype=np.uint32)
    initial = np.full((schools, 2), .15)
    for gain in [.6, .94, 1.20, 1.42, 1.50]:
        for err in [0., .05, .10, .25]:
            for name, route in CASES.items():
                if name != 'flip' and (gain, err) != (.94, .05):
                    continue
                paths = learn(seeds, initial, trials, epochs, rate, gain, err, route,
                              name == 'matched', name == 'expire')
                print(gain, err, name, flush=True)
                yield from record(paths, name, gain, err, route)


def save(dest, rows):
    first = next(rows)
    with dest.open("w", newline="", encoding="utf8") as out:
        writer = csv.DictWriter(out, first, lineterminator="\n")
        writer.writeheader()
        writer.writerow(first)
        writer.writerows(rows)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('output', type=Path)
    parser.add_argument('--threads', type=int, default=8)
    args = parser.parse_args()
    set_num_threads(args.threads)
    save(args.output, study())
