"""Identify a seven-socket ring from old escrow purchases and price a new delivery."""
from functools import lru_cache
from fractions import Fraction as F
from itertools import combinations, permutations
from math import comb
import argparse

import numpy as np

from recursive_prices import files, middle_laws, option_values


PAIRS = tuple(combinations(range(7), 2))


def ring_panel():
    roots = files("everyone wins")
    starts = [h.initial for h in roots]
    quotes = [option_values(middle_laws(h), F(1, 2), F(1, 25))[1] for h in roots]
    levels = sorted(set(quotes))
    color = {h: levels.index(v) for h, v in zip(starts, quotes)}
    archive, graphs, controls = [], [], []
    for g in permutations(range(7)):
        # g maps named sockets to coordinates. Reflection has the same graph and mark.
        if g.index(1) > g.index(6):
            continue
        ids = [sum(1 << g[i] for i in range(7) if h >> i & 1) for h in starts]
        archive.append([color[h] for h in ids])
        graphs.append([(g[i] - g[j]) % 7 in (1, 6) for i, j in PAIRS])
        controls.append(g.index(0))
    return starts, levels, np.array(archive, dtype=np.int8), np.array(graphs), np.array(controls)


def partition(row):
    first = {}
    return tuple(first.setdefault(int(v), len(first)) for v in row)


def compare(archive, graphs, controls):
    base = archive[0]
    equal = np.array([partition(r) == partition(base) for r in archive])
    print("unlabelled partition-compatible graphs, controls, adjacency counts",
          equal.sum(), set(controls[equal]), set(graphs[equal].sum(axis=0)))
    assert equal.sum() == 3 and all(graphs[equal].sum(axis=0) == 1)
    assert len(set(controls[equal])) == 1
    for level in range(1, 7):
        codes = archive >= level
        diff = np.count_nonzero(codes != codes[0], axis=1)
        eq = diff == 0
        print("rank threshold / bought / codewords / min distance / compatible rings",
              level, codes[0].sum(), len(np.unique(codes, axis=0)), min(diff[~eq]),
              len(np.unique(graphs[eq], axis=0)))
        if level == 4:
            assert min(diff[~eq]) == 8 and eq.sum() == 1


def with_errors(codes, graphs, error, trials, seed):
    """Condition on the canonical true setup. Socket symmetry leaves risk invariant."""
    rng = np.random.default_rng(seed)
    basis = codes.astype(np.float64)
    ones = basis.sum(axis=1)
    stats = []
    for start in range(0, trials, 100):
        size = min(100, trials - start)
        noisy = codes[0] ^ (rng.random((size, codes.shape[1])) < error)
        dist = np.rint(noisy.sum(axis=1)[:, None] + ones - 2 * (noisy @ basis.T)).astype(int)
        ties = dist == dist.min(axis=1, keepdims=True)
        correct = ties[:, 0] / ties.sum(axis=1)
        weight = (error / (1-error)) ** (dist - dist.min(axis=1, keepdims=True))
        post = (weight @ graphs) / weight.sum(axis=1, keepdims=True)
        bid = np.where(abs(post-.5) < 1e-12, .5, post > .5)
        income = (bid * (graphs[0]-.5)).mean(axis=1)
        stats.extend(zip(correct, income))
    stats = np.array(stats)
    return stats.mean(axis=0), stats.std(ddof=1, axis=0) / np.sqrt(trials)


def mask(column):
    return int.from_bytes(np.packbits(column, bitorder="little").tobytes(), "little")


def partial_archive(starts, codes, target, fee, depth):
    """Optimize cumulative return over the uniform bank in thousandths of a unit."""
    truth = mask(target)
    cols = [mask(c) for c in codes.T]
    @lru_cache(None)
    def visit(state, remaining):
        n = state.bit_count()
        yes = (state & truth).bit_count()
        value = max(0, 500 * (2*yes - n))
        best = (value, 0, -1)
        if remaining and 0 < yes < n:
            for h, col in zip(starts, cols):
                a = state & col
                if a == 0 or a == state:
                    continue
                va, ca, _ = visit(a, remaining-1)
                vb, cb, _ = visit(state ^ a, remaining-1)
                candidate = (va + vb - n*fee, -(ca+cb+n), h)
                if candidate[:2] > (best[0], -best[1]):
                    best = (candidate[0], -candidate[1], candidate[2])
        return best
    n = len(target)
    result, cost, first = visit((1 << n)-1, depth)
    return result/(1000*n), cost/n, first


def main():
    args = argparse.ArgumentParser()
    args.add_argument("--trials", type=int, default=3000)
    args = args.parse_args()
    starts, levels, archive, graphs, controls = ring_panel()
    assert len({(c, tuple(g)) for c, g in zip(controls, graphs)}) == 2520
    print("prices", [float(x) for x in levels])
    compare(archive, graphs, controls)
    codes = archive >= 4
    assert levels[3] < F(67, 1000) < levels[4]
    for e in (.02, .05, .10, .20):
        guarantee = sum(comb(35, i)*e**i*(1-e)**(35-i) for i in range(4))
        mean, se = with_errors(codes, graphs, e, args.trials, 208014)
        print("noise, bounded-distance guarantee, recovery (SE), delivery net (SE)",
              e, round(guarantee, 6), *[(round(m, 6), round(s, 6)) for m,s in zip(mean,se)])
    target = graphs[:, PAIRS.index((0, 1))]
    for fee in (0, 5, 15, 30):
        for depth in range(4):
            print("lookup fee, depth, return, average lookups, first mask",
                  fee/1000, depth, *partial_archive(starts, codes, target, fee, depth))


if __name__ == "__main__":
    main()
