"""Rebuild Delta's original sibling pairs. Add only post-decision replays.

No new population or selection. Use the two unused parent-specific test seeds
from pairs.panel_h. Set NUMBA_CACHE_DIR outside the repository before launching.
"""
import os
import sys
import time
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from families import (njit, prange, DAY, ISLE, SIZE, ACCEPT, MONEY, RANDOM,
                      proposals, spend, menu, play, offers, voyage,
                      tickets, grade, prior, true_p, founders)

KEYS = np.arange(401, 529)
OFFICES = {'vote': ACCEPT, 'cash': MONEY, 'random': RANDOM}
ARMS = ('initial', 'joint', 'heir', 'flex')
FIELDS = ('live', 'lock', 'paid', 'cost', 'menu', 'office', 'duplicate',
          'same_end', 'same_a', 'same_b', 'new_a', 'new_b', 'grade_a', 'grade_b',
          'next_a', 'next_b', 'next_grade_a', 'next_grade_b', 'repairs',
          'first_a', 'first_b', 'second_a', 'second_b', 'market_a', 'market_b')
HALF = 8


@njit(cache=True)
def parent(seed, check, crew, office, donor, peer, market, ctrl):
    np.random.seed(seed)
    now = crew.copy()
    old = now.copy()
    moved = False
    workers = np.empty((ISLE, SIZE))
    scene = np.empty((ISLE, 7))
    data = np.zeros(len(FIELDS))
    for k in range(ISLE):
        r, h = tickets(2)
        wa, wb, pa, pb, va, vb = voyage(r, market, -1)
        y = proposals(now, crew, old, moved, donor, peer, 1.)
        draw = np.random.randint(3)
        j, _, _ = menu(y, office, r, h, market, .34, ctrl, 0, draw, 1.1)
        price = spend(r, .34) * (j > 0)
        workers[k] = y[j]
        scene[k] = np.array([wa, wb, pa, pb, va, vb, price])
        a = play(y[j], h[-1], wa, wb, pa, pb, va, vb, 0, 0., .62, 1.1)
        b = play(crew, h[-1], wa, wb, pa, pb, va, vb, 0, 0., .62, 1.1)
        c = a if j == 0 else play(now, h[-1], wa, wb, pa, pb, va, vb, 0, 0., .62, 1.1)
        data[0] += a[0]-price
        data[1] += b[0]
        data[2] += j > 0
        data[3] += price
        data[4] += grade(office, a, va, vb, price)-grade(office, c, va, vb, 0.)
        data[5] += grade(office, a, va, vb, price)-grade(office, b, va, vb, 0.)
        if j:
            data[6] += np.array_equal(now, y[j])
            old = now.copy()
            now = y[j].copy()
            moved = True
    data[7] = np.array_equal(crew, now)
    np.random.seed(check)
    # Pair every contract by address across offices even when a test is skipped.
    draws = np.random.random((ISLE, 2*HALF, DAY*9+2))
    # A ticket never affects choice of an office, menu or worker here.
    for k in range(ISLE):
        wa, wb, pa, pb, va, vb, price = scene[k]
        c = workers[k]
        same = np.array_equal(c, crew)
        if same and price == 0.:
            continue
        for t in range(2*HALF):
            block = t // HALF
            if same:
                data[8+block] -= price/HALF
            day = draws[k, t, :DAY*9].reshape((DAY, 9))
            offers(day)
            xa = true_p(prior(wa), draws[k, t, -2])
            xb = true_p(prior(wb), draws[k, t, -1])
            a = play(c, day, wa, wb, xa, xb, va, vb, 0, 0., .62, 1.1)
            b = a if same else play(crew, day, wa, wb, xa, xb, va, vb, 0, 0., .62, 1.1)
            amount = a[0]-price-b[0]
            data[10+block] += amount/HALF
            data[12+block] += (grade(office, a, va, vb, price)-grade(office, b, va, vb, 0.))/HALF
            if not same:
                if xa == pa and xb == pb:
                    data[8+block] += amount/HALF
                else:
                    a = play(c, day, wa, wb, pa, pb, va, vb, 0, 0., .62, 1.1)
                    b = play(crew, day, wa, wb, pa, pb, va, vb, 0, 0., .62, 1.1)
                    data[8+block] += (a[0]-price-b[0])/HALF
    return data, workers, scene


@njit(cache=True)
def sibling(seed, pop, ctrl, peer):
    n = len(pop)
    size = 6*n
    jets = np.empty((size, 2, len(FIELDS)))
    np.random.seed(seed)
    jobs = np.random.randint(1, 2147483646, (size, 5))
    others = np.random.randint(0, n, (size, 2))
    market = np.full(2, 3.)
    for i in range(size):
        crew, office = pop[i % n, 0], pop[i % n, 1]
        workers = np.empty((2, ISLE, SIZE))
        scene = np.empty((2, ISLE, 7))
        for j in range(2):
            donor = pop[others[i, j], 0]
            jets[i, j], workers[j], scene[j] = parent(jobs[i, j], jobs[i, 3+j], crew,
                                         office, donor, peer, market, ctrl)
        # Same sixteen assignments as pairs.panel_h, standard environment only.
        np.random.seed(jobs[i, 2])
        for t in range(2*HALF):
            r, show = tickets(0)
            wa, wb, pa, pb, va, vb = voyage(r, market, -1)
            base = play(crew, show[0], wa, wb, pa, pb, va, vb, 0, 0., .62, 1.1)
            for j in range(2):
                v = jets[i, j]
                a = base
                for k in range(ISLE):
                    c = workers[j, k]
                    if np.array_equal(c, crew):
                        a = base
                        continue
                    if k == 0 or not np.array_equal(c, workers[j, k-1]):
                        a = play(c, show[0], wa, wb, pa, pb, va, vb, 0, 0., .62, 1.1)
                    block = t//HALF
                    q = 19+2*k if k < 2 else 14
                    v[q+block] += (a[0]-base[0])/HALF
                    # Exact rescore for the same novice facing the parent's posted prices.
                    # No crew sees a price in mode 0, so the action path remains valid.
                    va0, vb0 = scene[j, k, 4], scene[j, k, 5]
                    gap = (va0-va)*(a[1]-base[1])+(vb0-vb)*(a[2]-base[2])
                    v[23+block] += gap/HALF
                    if k == ISLE-1:
                        v[16+block] += (grade(office, a, va, vb, 0.)-grade(office, base, va, vb, 0.))/HALF
                        v[18] += (a[7]-base[7])/(2*HALF)
    return jets


@njit(cache=True, parallel=True)
def group(seeds, pops, ctrl, peer):
    data = np.empty((len(seeds), 6*pops.shape[1], 2, len(FIELDS)))
    for q in prange(len(seeds)):
        data[q] = sibling(seeds[q], pops[q], ctrl, peer)
    return data


def run(source, out):
    start = time.monotonic()
    out.mkdir(parents=True, exist_ok=True)
    ref = pd.read_csv(HERE.parent/'tables'/'pair_units.csv')
    for arm in ARMS:
        if arm == 'initial':
            pop = np.stack([founders(8800000+k, 64)[0] for k in KEYS])
        else:
            with np.load(source/(arm+'.npz')) as f:
                assert np.array_equal(f['keys'], KEYS)
                pop = f['cov']
        for desk, ctrl in OFFICES.items():
            raw = group(KEYS*1000+38500000, pop, ctrl, arm == 'flex')
            assert np.isfinite(raw).all()
            data = dict(zip(FIELDS, np.moveaxis(raw, -1, 0)))
            ref0 = ref[(ref.arm == arm) & (ref.office == desk)].sort_values('key')
            assert np.array_equal(ref0.key, KEYS)
            assert ref0['empty'].sum() == 0
            add = lambda a: a.sum(axis=(1, 2))
            mean = lambda a: add(a)/a[0].size
            h = (data['next_a']+data['next_b'])/2
            weight = (data['live']-18).clip(min=0.)
            w = weight/add(weight)[:, None, None]
            wc = w.mean(axis=2, keepdims=True)
            old = (data['lock']-18).clip(min=0.)
            difference = weight-old
            mean_difference = difference.mean(axis=2, keepdims=True)
            names = dict(live=mean(data['live']-data['lock']), approval=mean(data['menu']),
                         paid=mean(data['paid']), own_same_cash=add(w*h), diff_same_cash=add((w-wc)*h),
                         caused_same_cash=add((difference-mean_difference)*h)/add(weight))
            for name, a in names.items():
                assert np.allclose(a, ref0[name].values, rtol=0., atol=1e-9), (arm, desk, name)
            print(round(time.monotonic()-start, 1), arm, desk, 'paired', flush=True)
            np.save(out/(arm+'_'+desk+'.npy'), raw)


if __name__ == '__main__':
    if not os.environ.get('NUMBA_CACHE_DIR'):
        raise RuntimeError('Set NUMBA_CACHE_DIR to a scratch directory.')
    run(Path(sys.argv[1]), Path(sys.argv[2]))
