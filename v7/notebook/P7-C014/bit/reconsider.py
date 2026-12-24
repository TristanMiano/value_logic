"""Retain the size of a negative judgment vs learning a decision directly."""
import sys
from pathlib import Path
import numpy as np
from numba import njit, prange, set_num_threads

from market import (W, A, SIG, DISC, BET, FLIP, C, evaluate, future, record,
                    save, learn)

L, E = .94, .10


@njit(parallel=True)
def signed(seeds, initial, one_sided, route):
    n, epochs = seeds.shape[:2]
    paths = np.empty((n, epochs, 2))
    m = (L + A * A) * W * SIG / (A * (1 - DISC) * BET)
    for k in prange(n):
        estimate = initial[k].copy()
        p = initial[k].copy()
        for t in range(epochs):
            for i in range(2):
                b = future(i, p, 192, m, E, route, False, seeds[k, t, i])
                if one_sided:
                    b = min(1., b)
                estimate[i] += .12 * (b - estimate[i])
                paths[k, t, i] = min(1., max(0., estimate[i]))
            p = paths[k, t].copy()
    return paths


def recover(p):
    out = np.empty((len(p), 512, 2))
    for k, initial in enumerate(p):
        current = initial.copy()
        for t in range(512):
            v, bid, _ = evaluate(current, L, E, FLIP)
            current += .12 * (bid.clip(0, 1) - current)
            out[k, t] = current
    return out


def tests():
    rng = np.random.default_rng(14712)
    seeds = rng.integers(2**32, size=(128, 512, 2), dtype=np.uint32)
    more = rng.integers(2**32, size=(128, 3584, 2), dtype=np.uint32)
    initial = np.full((128, 2), .15)
    base = learn(seeds, initial, 192, 512, .12, L, E, FLIP, False, False)
    for name in ['base', 'signed', 'negative', 'trials', 'long', 'exact']:
        if name == 'base':
            path = base
        elif name in ('signed', 'negative'):
            path = signed(seeds, initial, name == 'negative', FLIP)
        elif name == 'trials':
            path = learn(seeds, initial, 1536, 512, .12, L, E, FLIP, False, False)
        elif name == 'long':
            path = learn(more, base[:, -1], 192, 3584, .12, L, E, FLIP, False, False)
        else:
            path = recover(base[:, -128:].mean(axis=1))
        print(name, flush=True)
        yield from record(path, name, L, E, FLIP)


def summary(filename):
    import pandas as pd
    d = pd.read_csv(filename)
    d['lower'] = d[['p0', 'p1']].min(axis=1)
    d['before'] = (d.price_high + d.price_low) / 2
    d['support'] = (d.price_low > .02).astype(float)
    control = L ** 2 / (2 * (SIG + 2 * C))
    for name, g in d.groupby('name', sort=False):
        print(name, 'mean low cutoff, gap, regret, premium low, premium initial')
        print(g[['lower', 'gap', 'regret', 'price_low', 'before']].mean().values)
        print('paid initial, paid low, both, beat commitment, stable',
              (g.before > .02).sum(), g.support.sum(),
              ((g.price_low > .02) & (g.reset > .02)).sum(),
              (g.before + (L * SIG / (SIG + C)) ** 2 / (2 * SIG) > control).sum(),
              g.stable.sum())
    for stat in ['lower', 'support']:
        cols = d.pivot(index='school', columns='name', values=stat)
        for name in ['base', 'negative', 'trials']:
            x = cols.signed - cols[name]
            print(stat, 'signed minus', name, x.mean(), x.sem())


if __name__ == '__main__':
    set_num_threads(int(sys.argv[2]) if len(sys.argv) > 2 else 8)
    path = Path(sys.argv[1])
    save(path, tests())
    summary(path)
