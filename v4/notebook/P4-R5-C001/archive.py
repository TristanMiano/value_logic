"""W4 receipts and reproducible menu panels for the W5 learned-judge test.

Codex (GPT-6), P4-R5-C001. The six raw integers are (n, positive, negative)
for the case channel, then the reference channel. Fresh reliabilities are
signed biases 2s-1. Returns are in correct-verdict units net of the fee.
"""

from hashlib import blake2b
from itertools import product

import numpy as np


ORIGINAL = ((3, 1, 0, 3, 1, 0), (3, 1, 0, 3, 2, 0))
SCALES = np.array([5, 5, 5, 5, 5, 5, 1, 1, .4])
COUNTS = {
    n: np.array([(n, p, m) for p in range(n + 1) for m in range(n - p + 1)])
    for n in range(2, 6)
}


def orbit(file):
    left, right = np.asarray(file).reshape(2, 3)
    return tuple(sorted((int(n), min(int(p), int(m)), max(int(p), int(m)))
                        for n, p, m in (left, right)))


def held_out(key):
    if key in (orbit(ORIGINAL[0]), orbit(ORIGINAL[1])):
        return True
    digest = blake2b(repr(key).encode("ascii"), digest_size=4).digest()
    return int.from_bytes(digest, "big") % 5 == 0


def support():
    """Probabilities before conditioning on the desired train/test split."""
    files, weights, test = [], [], []
    for left, right in product(COUNTS.values(), repeat=2):
        for a, b in product(left, right):
            row = tuple(a) + tuple(b)
            files.append(row)
            weights.append(1 / (16 * len(left) * len(right)))
            test.append(held_out(orbit(row)))
    return np.array(files), np.array(weights), np.array(test)


def endpoints(files):
    n, positive, negative = np.moveaxis(np.asarray(files).reshape(-1, 2, 3), 2, 0)
    alpha = np.log(3) / 2
    return np.tanh((2 * positive - n) * alpha), np.tanh((n - 2 * negative) * alpha)


def signed_warrants(files):
    low, high = endpoints(files)
    return np.maximum(0, low) + np.minimum(0, high)


def targets(menus):
    u, v = np.abs(signed_warrants(menus[:, :6])).T
    dx, dj, fee = menus[:, 6:].T
    q = np.column_stack(((1 + u * v) / 2, (1 + dx * v) / 2 - fee,
                         (1 + dj * u) / 2 - fee))
    return np.column_stack((q, q.max(axis=1)))


def threshold(menus):
    u, v = np.abs(signed_warrants(menus[:, :6])).T
    dx, dj = menus[:, 6:8].T
    return (np.maximum(dx * v, dj * u) - u * v) / 2


def draw(size, test_split, seed, population=None):
    files, weights, test = support() if population is None else population
    weights = weights * (test == test_split)
    rng = np.random.default_rng(seed)
    ids = rng.choice(len(files), size=size, p=weights / weights.sum())
    return np.column_stack((files[ids], rng.uniform(.2, .9, (size, 2)),
                            rng.uniform(0, .4, size)))


def panels():
    population = support()
    train = draw(32768, False, 11871, population)
    test = draw(8192, True, 81173, population)
    candidates = draw(8192, True, 63191, population)
    cuts = threshold(candidates)
    sweeps = candidates[(cuts > .07) & (cuts < .33)][:256]
    assert len(sweeps) == 256
    return train, test, sweeps


def reflected_originals():
    rows = set()
    for index, f in enumerate(ORIGINAL):
        for flip_x, flip_j, exchange in product((False, True), repeat=3):
            x, j = f[:3], f[3:]
            if flip_x:
                x = (x[0], x[2], x[1])
            if flip_j:
                j = (j[0], j[2], j[1])
            a, b = (j, x) if exchange else (x, j)
            rows.add((index, *a, *b, .5, .5, .02))
    array = np.array(sorted(rows))
    return array[:, 0].astype(int), array[:, 1:]


def metrics(values, predictions):
    action = predictions[:, :3].argmax(axis=1)
    regret = values[:, 3] - values[np.arange(len(action)), action]
    return {
        "accuracy": float(np.mean(regret < 1e-9)),
        "regret": float(regret.mean()),
        "value_mae": float(np.mean(np.abs(values[:, 3] - predictions[:, 3]))),
    }
