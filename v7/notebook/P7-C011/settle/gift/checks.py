"""Check the optimized calculations against direct contingent-plan enumeration."""
import sys
from pathlib import Path
import numpy as np
import pandas as pd
from numba import njit
from renew import HERE, KEYS, SCORE, KINDS, FEE, EPS, QUOTE, DAY
from renew import succeeded, offers, prices, play, vary, deal, audit


@njit(cache=True)
def replay(key, j, pop, n):
    c, _ = deal(key, j, pop)
    np.random.seed(83610000 + key*256 + j)
    base = np.full(2, 3.)
    for _ in range(n):
        u = np.random.random(4)
        day = np.random.random((DAY, 9))
        offers(day)
        for r in range(8):
            pa = .75 if r % 4 >= 2 else .25
            pb = .75 if r % 2 else .25
            wa = succeeded(succeeded(0., pa, u[0]), pa, u[1])
            wb = succeeded(succeeded(0., pb, u[2]), pb, u[3])
            va, vb = prices(r < 4, base)
            for v in range(3):
                for exact in range(2):
                    for price in range(3):
                        a = va if price == 2 else (va + vb)/2 if price else -1.
                        b = vb if price == 2 else (va + vb)/2 if price else -1.
                        mode = 3 + exact if price else 5*exact
                        w = vary(c[v], day, wa, wb, pa, pb, 0, bool(exact), a, b)
                        z = play(c[v], day, wa, wb, pa, pb, a, b, mode)
                        # vary leaves the final price calculation outside the routine.
                        assert np.max(np.abs(w[1:] - z[1:9])) < 1.e-10


def value(a, b):
    # List each deterministic assignment of A or B to the eight roles.
    # Inputs have shape (world, seat, role).
    masks = np.arange(256)[:, None] >> np.arange(8) & 1
    assert a.shape == b.shape and a.shape[-1] == 8
    best = np.zeros(a.shape[:-1])
    for ix in range(0, len(a), 8):
        s = slice(ix, ix+8)
        p = np.where(masks, b[s, ..., None, :], a[s, ..., None, :])
        best[s] = p.mean(-1).max(-1)
    return best


def compare(z):
    x, y = z.max(-1).transpose(2, 0, 1, 3)
    a, b = z[..., 0].mean(-1).transpose(2, 0, 1)
    stay_a = value(x, y-FEE)
    stay_b = value(x-FEE, y)
    before = value(x + stay_a[..., None], y - FEE + stay_b[..., None])
    first = b - FEE + stay_b - np.maximum(a + stay_a, before-QUOTE)
    gift = b - FEE - np.maximum(a, stay_a-QUOTE)
    correct = x - FEE - y
    low = np.minimum(first, gift)[..., None]
    event = (np.minimum(low, correct) > EPS)
    assert np.all(first[gift > EPS] > EPS)
    # A forecast can route exactly or the buyer may decline it.
    cheaper = b - FEE - np.maximum(a, stay_a - .18)
    assert not np.any((cheaper[..., None] > EPS) & (correct > EPS))
    bids = []
    for u in (.80, .90, 1.):
        w = value(x-u, y) - np.maximum(a-u, b)
        bids.append(np.floor(1000*w))
    # A naive buyer taking literal quotes would understate measurement error.
    p = np.arange(9)
    yes = (100*p >= 8*(bids[1]-bids[2]-1)[..., None])
    yes &= (100*p <= 8*(bids[0]-bids[1]+1)[..., None])
    number = (correct > 0).sum(-1)
    ok = np.take_along_axis(yes, number[..., None], axis=-1)[..., 0]
    assert ok[gift > EPS].all()
    exact = (yes.sum(-1) == 1)
    return event, first, gift, correct, exact


def check(root):
    tables = HERE / 'tables'
    with np.load(root/'founders'/'flex.npz') as f:
        pops = f['cov']
    with np.load(root/'catalog.npz') as f:
        val = f['val']
        assert np.array_equal(f['keys'], KEYS)
    events = pd.read_csv(tables/'events.csv')
    by = pd.read_csv(tables/'worlds.csv')
    assert len(by) == len(KEYS)*4
    for m, office in enumerate(SCORE):
        for v, source in enumerate(KINDS, 1):
            block = by[(by.office == office) & (by.source == source)]
            assert np.array_equal(block.key, KEYS)
            z = np.take(val[..., m], [0, v], axis=3)
            mature, first, gift, correct, exact = compare(z[:, :, 2])
            assert np.array_equal(block.qualifying, mature.sum(axis=(1, 2)))
            assert np.array_equal(block.gift, (gift > EPS).sum(-1))
            assert np.array_equal(block.measured, (exact & mature.any(-1)).sum(-1))
            rows = events[(events.office == office) & (events.source == source)]
            actual = set(map(tuple, np.argwhere(mature)))
            expect = set(zip(rows.key-KEYS[0], rows.slot, rows.role))
            assert actual == expect and len(actual) == len(rows)
            for row in rows.itertuples():
                i, j, r = row.key-KEYS[0], row.slot, row.role
                assert abs(row.first-first[i, j]) < 1.e-8
                assert abs(row.shed-correct[i, j, r]) < 1.e-8
                assert abs(row.gift-gift[i, j]) < 1.e-8
            for level, n in enumerate(('4', '32')):
                early = compare(z[:, :, level])[0]
                assert np.array_equal(block['all'+n], early.sum((1, 2)))
                assert np.array_equal(block['wrong'+n], (early & ~mature).sum((1, 2)))
                assert np.array_equal(block['missed'+n], (mature & ~early).sum((1, 2)))
    print('All 256 contingent assignments at each evidence level agree on purchases.')
    for r in pd.read_csv(tables/'actions.csv').itertuples():
        replay(r.key, r.slot, pops[r.key-KEYS[0]], 128)
    print('All tickets of the three displayed cases match play modes 0, 3, 4, 5.')
    expanded = pd.read_csv(tables/'expanded.csv')
    rows = pd.read_csv(tables/'services.csv')
    ids = [(k, j, v) for k in KEYS for j in range(64) for v in (1, 2)]
    margins = set()
    totals = np.zeros((2, 2, 2), dtype=int)
    for i in range(0, len(ids), 1024):
        banks = np.load(root/('services_%05d.npy' % i))
        for (k, j, v), tab in zip(ids[i:i+1024], banks, strict=True):
            for m in range(2):
                for s in range(2):
                    net = tab[..., m]
                    # Reconstruct actual fees and offers at every information level.
                    out = net.copy()
                    out[:, :, [1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17]] -= .18
                    a = out[:, :, :6 if s else 3].mean(axis=1).max(-1)
                    ix = list(range(18)) if s else [0, 1, 2, 6, 7, 8]
                    x, y = out[:, :, ix].max(-1)
                    va = np.maximum(x, y-FEE).mean()
                    vb = np.maximum(y, x-FEE).mean()
                    first = a[1]-FEE+vb - max(a[0]+va, np.maximum(x+va, y-FEE+vb).mean()-QUOTE)
                    gift = a[1]-FEE - max(a[0], va-QUOTE)
                    hit = np.flatnonzero((min(first, gift) > EPS) & (x-FEE-y > EPS))
                    totals[m, v-1, s] += len(hit)
                    for role in hit:
                        assert audit(net, role, s == 0)[0]
                        if s:
                            margins.add((k, j, KINDS[v-1], SCORE[m], role))
    for row in expanded.itertuples():
        i, j = SCORE.index(row.office), KINDS.index(row.source)
        assert list(totals[i, j]) == [row.prefix, row.broad]
    again = pd.read_csv(tables/'renewed.csv')
    assert margins == set(zip(again.key, again.slot, again.source, again.office, again.role))
    assert expanded.stay_prefix.sum() == rows.prefix.sum()
    assert expanded.stay_broad.sum() == rows.broad.sum()
    print('Full re-optimization with temporary services matches the original and expanded screens.')


if __name__ == '__main__':
    check(Path(sys.argv[1]))
