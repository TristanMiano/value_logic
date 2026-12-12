"""Aggregate held-out task study, P5-C001. Codex (GPT-6.3 Astra).
Run python item_tasks.py [ability.csv] [repetitions]. No person-level output.
"""
import csv
from functools import lru_cache
import hashlib
import io
from itertools import combinations
from math import comb
import os
from pathlib import Path
import sys
from urllib.request import urlopen

os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
import numpy as np

URL = "https://cran.r-universe.dev/psychTools/data/ability/csv"
HASH = "da31aed20d358321431402eaa93ff33d11e62f9670de570e526f9f15dfbe534a"
OFF = ~np.eye(16, dtype=bool)
I, J = np.triu_indices(16, 1)
BITS = (1 << np.arange(16)).astype(np.uint16)
START = 55123


def data(path=None):
    if path:
        raw = Path(path).read_bytes()
    else:
        with urlopen(URL, timeout=40) as r:
            raw = r.read()
    if hashlib.sha256(raw).hexdigest() != HASH:
        raise ValueError("CSV differs from the specified study")
    records = csv.reader(io.StringIO(raw.decode()))
    names = next(records)
    rows = [r for r in records if all(v in ("0", "1") for v in r)]
    rng = np.random.Generator(np.random.PCG64(START))
    values = np.array(rows, dtype=float)
    assert values.shape == (1248, 16)
    x = rng.permutation(values)
    order = rng.permutation(16)
    kinds = [names[i].split(".")[0] for i in order]
    _, reference = np.unique(kinds, return_inverse=True)
    assert (np.bincount(reference) == 4).all()
    x = x[:, order]
    return x[:832], x[832:], reference, kinds


def difference(rows):
    return rows[::2] - rows[1::2]


def empirical(rows):
    # Independent draws with replacement from the given rows, no n/(n-1).
    x = rows - rows.mean(0)
    matrix = 2 * (x.T @ x) / len(rows)
    np.fill_diagonal(matrix, 0.)
    return matrix


def link(diff, length, rng):
    """Within-mask correlations recovered from a tie flag and a change bit.
    A random orientation and common judgment can be simulated by any sign
    sequence because the desired statistic is invariant to both.
    """
    n = len(diff)
    groups = np.argsort(rng.random((n, 16)), axis=1).reshape(n, 16 // length, length)
    d = np.take_along_axis(diff, groups.reshape(n, 16), axis=1).reshape(groups.shape)
    desk = rng.choice([-1., 1.], size=(n, 16 // length, 1))
    role = rng.choice([-1., 1.], size=d.shape)
    receipt = np.where(d == 0, 0., role * (1 - 2 * (role*d != desk)))
    assert np.array_equal(receipt, d * desk)
    # Same products as seeing the old recommendations directly in each block.
    pos = (16 * groups[..., :, None] + groups[..., None, :]).ravel()
    counts = np.bincount(pos, minlength=256).reshape(16,16)
    products = (receipt[..., :, None] * receipt[..., None, :]).ravel()
    sums = np.bincount(pos, weights=products, minlength=256).reshape(16,16)
    K = sums / np.maximum(1, counts)
    np.fill_diagonal(K, 0.)
    return K, counts


def masks(items):
    head, *tail = items
    for a, b, c in combinations(tail, 3):
        yield (1 << head) | (1 << a) | (1 << b) | (1 << c)


def remaining(mask):
    return [i for i in range(16) if not (mask >> i) & 1]


@lru_cache(None)
def tail(taken):
    a = np.fromiter(masks(remaining(taken)), dtype=np.uint16)
    return np.column_stack([a, a ^ np.uint16(65535 ^ taken)])


@lru_cache(None)
def partitions():
    """One orientation of every partition, by least remaining item."""
    size = comb(15,3)*comb(11,3)*comb(7,3)
    choices = np.empty((size, 4), dtype=np.uint16)
    n = 0
    for a in masks(range(16)):
        for b in masks(remaining(a)):
            lines = tail(a | b)
            end = n + len(lines)
            choices[n:end, :2] = [a, b]
            choices[n:end, 2:] = lines
            n = end
    assert n == len(choices) == 2627625 and (np.bitwise_or.reduce(choices,axis=1) == 65535).all()
    return choices


def labels(row):
    have = (row[:, None] & BITS) > 0
    assert (have.sum(1) == 4).all() and (have.sum(0) == 1).all()
    return np.argmax(have, axis=0)


def pooled(matrix, groups):
    code = groups[:, None] * 16 + groups[None, :]
    counts = np.bincount(code[OFF], minlength=256)
    sums = np.bincount(code[OFF], weights=matrix[OFF], minlength=256)
    out = (sums / np.maximum(1,counts))[code]
    np.fill_diagonal(out, 0.)
    return np.clip(out, -.5, .5)


def unnormalized_objective(sums, size):
    excess = np.maximum(0, np.abs(sums) - size/2)
    return (sums*sums - excess*excess) / size


def solve(matrix, extra=False):
    """Optimize income and, separately, association within groups.
    Diagonal-block sums use 12 ordered pairs. Cross-block sums use 32
    ordered pairs in both directions. All diagonal cells are omitted.
    """
    assert np.array_equal(matrix, matrix.T) and np.array_equal(np.diag(matrix), np.zeros(16))
    membership = ((np.arange(65536)[:, None] & BITS) > 0).astype(float)
    score = np.sum((membership @ matrix) * membership, axis=1)
    profit = unnormalized_objective(score, 12)
    parts = partitions()
    out = np.empty((3 if extra else 2,len(parts)))
    for start in range(0, len(parts), 65536):
        chunk = parts[start:start+65536]
        per = score[chunk]
        gains = profit[chunk].sum(1)
        for i, j in combinations(range(4),2):
            cross = score[chunk[:,i] | chunk[:,j]] - per[:,i] - per[:,j]
            gains += unnormalized_objective(cross, 32)
        out[0,start:start+len(chunk)] = gains
        out[1,start:start+len(chunk)] = per.sum(1)
        if extra:
            # Endow the buyer with control over assignment. A random
            # precedent in the same class becomes the inherited judgment.
            k = per / 12
            v = np.clip(.5-k, 0., 1.)
            out[2,start:start+len(chunk)] = (k + v*(.5-k-v/2)).mean(1)
    solutions, ties = [], []
    for ix, values in enumerate(out):
        chosen = np.flatnonzero(values >= values.max() - 1e-11)
        group = labels(parts[chosen[0]])
        p = pooled(matrix, group)
        direct = (2*matrix*p - p*p).sum() if ix == 0 else matrix[group[:,None] == group].sum()
        if ix == 2:
            w = OFF & (group[:, None] == group)
            v = .5-p
            direct = (matrix + v*(.5-matrix-v/2))[w].mean()
        assert np.isclose(direct, values.max(), atol=1e-10)
        solutions.append(group)
        ties.append(len(chosen))
    return solutions, ties


@lru_cache(None)
def null_counts():
    # Counts of matching within-family pairs for uniform random balanced partitions.
    n = np.zeros(65536, dtype=int)
    for family in [0x000f, 0x00f0, 0x0f00, 0xf000]:
        cnt = np.fromiter(((i & family).bit_count() for i in range(65536)), dtype=int)
        n += cnt*(cnt-1)//2
    hist = np.bincount(n[partitions()].sum(1), minlength=25)
    assert hist[-1] == 1 and np.isclose(np.average(np.arange(25), weights=hist), 4.8)
    return hist


def agreement(groups, ref):
    a = ((groups[I] == groups[J]) & (ref[I] == ref[J])).sum()
    return (a - 4.8) / 19.2, null_counts()[a:].sum() / len(partitions())


def cost(fit, true, mask=OFF):
    return 500*np.mean((fit[mask] - true[mask])**2)


def analyze(diff, test, ref, length, rng):
    train, counts = link(diff, length, rng)
    if length == 16:
        assert np.allclose(train[OFF], (diff.T @ diff / len(diff))[OFF])
    (prices, direct), ties = solve(train)
    methods = {"pool":np.zeros(16,dtype=int), "prices":prices, "direct":direct,
               "families":ref, "pairs":np.arange(16)}
    fits = {k:pooled(train,v) for k,v in methods.items()}
    costs = {k:cost(fit,test) for k,fit in fits.items()}
    metrics = [*costs.values(), *[agreement(g,ref)[0] for g in (prices,direct)],
               counts[OFF].min()]
    return np.array(metrics), fits, methods, ties


def main(path=None, reps=12):
    train, evaluation, ref, kinds = data(path)
    diff = difference(train)
    test = empirical(evaluation)
    rng = np.random.Generator(np.random.PCG64(192))
    full, fits, methods, ties = analyze(diff, test, ref, 16, rng)
    print("n complete", len(train), len(evaluation), "ties", ties)
    print("loss of ignoring all recurrence", cost(np.zeros_like(test), test))
    print("order: pool, prices, direct, families, pairs, ARIs, minimum count")
    print("full", np.round(full, 6))
    for key in ("prices", "direct"):
        g = methods[key]
        print(key, "ARI and permutation tail", agreement(g,ref))
        print([[kinds[i] for i in range(16) if g[i]==c] for c in range(4)])
    print("gain in test, excluding each of the 4 families in alphabetical order")
    for name in ("prices", "direct", "families", "pairs"):
        ratios = []
        for c in range(4):
            mask = OFF & (ref[:, None] != c) & (ref[None, :] != c)
            ratios.append(cost(fits["pool"], test, mask) - cost(fits[name], test, mask))
        print(name, np.round(ratios, 5))
    boot = np.random.Generator(np.random.PCG64(193))
    values = []
    for _ in range(2000):
        selected = boot.integers(len(evaluation), size=len(evaluation))
        scores = empirical(evaluation[selected])
        values.append([cost(fits["pool"],scores) - cost(fit,scores) for fit in fits.values()])
    print("resampled test differences p05,50,95", np.percentile(values,[5,50,95],axis=0).round(5))
    for length in (8, 2):
        curves = []
        for _ in range(reps):
            record = analyze(diff, test, ref, length, rng)
            curves.append(record[0])
        curves = np.stack(curves)
        print("b", length, "mean", curves.mean(0).round(5), flush=True)
        gain = curves[:,0] - curves[:,1]
        print("gain min, median, max, se", np.round([min(gain), np.median(gain), max(gain),
                                                     np.std(gain,ddof=1)/np.sqrt(reps)], 5))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv)>1 else None,
         int(sys.argv[2]) if len(sys.argv)>2 else 12)
