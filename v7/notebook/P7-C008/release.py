"""P7-C008. Direct integer checks. Bit i is a change in judgment i."""
from itertools import product
from pathlib import Path
import sys
import numpy as np

from evidence import table


def menus(n):
    x = np.arange(1 << n)
    z = (x[:, None] >> np.arange(n)) & 1
    d = np.abs(z[:, :, None] - z[:, None, :])
    return z, d[:, *np.triu_indices(n, 1)]


def responses(f, n):
    """Minimum subject to each possible compulsory subset, and largest response."""
    x = np.arange(1 << n)
    z = np.broadcast_to(x, f.shape)
    g = f
    for b in 1 << np.arange(n):
        alt = g[..., x | b]
        a = z[..., x | b]
        z = np.where(g < alt, z, np.where(alt < g, a, z | a))
        g = np.minimum(g, alt)
    assert np.array_equal(g, np.take_along_axis(f, z, axis=-1))
    return g, z


def lines(g, c, n, z=None):
    """P+cut on EVERY set. g has an extra dimension of n, c has 2**n."""
    if z is None:
        z, _ = menus(n)
    raw = np.where(z, g[..., None, :], -1).max(-1)
    p = raw - c
    p[..., 0] = 0
    for s in range(1, 1 << n):
        # Unique cut in half by requiring the bottom bit in the first block.
        anchor = s & -s
        k = s ^ anchor
        while k:
            p[..., s] = np.maximum(p[..., s], p[..., s ^ k] + p[..., k])
            k = (k - 1) & s
    return p + c


def inverse(g, c, z=None):
    """Allow noisy prices. A single query per vertex. Vectorized over worlds."""
    n = g.shape[-1]
    a = lines(g, c, n, z)
    bit = 1 << np.arange(n)
    index = ((g[..., None, :] <= g[..., :, None]) * bit).sum(axis=-1)
    p = a - c
    hi = np.take_along_axis(p, index, axis=-1)
    index2 = ((g[..., None, :] < g[..., :, None]) * bit).sum(axis=-1)
    lo = np.take_along_axis(p, index2, axis=-1)
    # Quoted levels can contain several vertices. hi-lo is the GROUP total.
    x = np.arange(1 << n)
    for b in bit:
        a = np.minimum(a, a[..., x | b])
    return a, hi - lo


def direct(h, c, z, i):
    """Pay the increments, check every simultaneous deviation."""
    n = z.shape[1]
    x = np.arange(1 << n)
    f = h @ z.T + c
    r = f[:, [1 << i]] - f[:, x | (1 << i)]
    m = r
    for b in 1 << np.arange(n):
        m = np.maximum(m, m[:, x & ~b])
    p = np.diff(m[:, (1 << np.arange(n + 1)) - 1], axis=1)
    assert (p >= 0).all() and (p[:, i] == 0).all()
    assert (p @ z.T >= r).all() and (p.sum(1) == r.max(1)).all()


def block(h, c, z):
    n = z.shape[1]
    x = 1 << np.arange(n)
    f = h @ z.T + c
    good = (f >= 0).all(axis=1)
    h, f = h[good], f[good]
    g, response = responses(f, n)
    price = g[:, x]
    inds, idx, size = np.unique(price, axis=0, return_index=True, return_inverse=True,
                                return_counts=True)[1:]
    take = inds[idx]
    assert (g == g[take]).all() and (response == response[take]).all()
    eq = price[:, :, None] == price[:, None, :]
    totals = (eq * h[:, None]).sum(2)
    assert np.array_equal(totals, totals[take])
    mask = (h >= 0).all(axis=1)
    return (len(h), len(inds), int((size > 1).sum()), int((size[idx] > 1).sum()),
            int((eq.sum(2) == 1).all(1).sum())), h, g, totals, mask


def check(out):
    z, d = menus(4)
    h = np.array(list(product(range(-1, 3), repeat=4)))
    graph = np.array(list(product(range(3), repeat=6))) @ d.T
    rng = np.random.default_rng(208117)
    # Non-pairwise. Sum of capped weighted counts, plus modular adjustments
    # absorbed into h. Includes asymmetric interests.
    typ = rng.integers(0, 3, (500, 5, 4))
    cap = rng.integers(1, 5, (500, 5, 1))
    teams = np.minimum(typ @ z.T, cap).sum(1)
    fields = ['feasible', 'tables', 'multiple_tables', 'ambiguous', 'all_distinct']
    rows = []
    for label, cset in [('graph', graph), ('team', teams)]:
        records = []
        for c in cset:
            stats, a, g, totals, mask = block(h, c, z)
            records.append(stats)
            if label == 'graph':
                recover, group = inverse(g[mask][:, [1, 2, 4, 8]], c, z)
                assert np.array_equal(recover, g[mask])
                assert np.array_equal(group, totals[mask])
            for i in range(4):
                direct(a, c, z, i)
        rows.append(dict(model=label, service_tables=len(cset), attempted=len(cset) * len(h),
                         **dict(zip(fields, np.sum(records, axis=0).tolist()))))
    table(out, 'release', rows)
    print(rows)


if __name__ == '__main__':
    check(Path(sys.argv[1]))
