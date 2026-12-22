"""Targeted repeat experiment, conditional on eight actual records in existing cohorts."""
import os
import sys
import math
from pathlib import Path
import numpy as np
import pandas as pd
from replay import (HERE, ARMS, KEYS, ISLE, DAY, ACCEPT, parent, njit, prange, play, offers, prior,
                    true_p, grade, tickets, voyage, founders)
from account import read

SAMPLES = 131072
SEED = 60700431
BOUND = 29.
NAMES = ('gross', 'review', 'child', 'swapped', 'last_price')


def populations(arm, source):
    if arm == 'initial':
        return np.stack([founders(8800000+k, 64)[0] for k in KEYS])
    with np.load(source/(arm+'.npz')) as f:
        assert np.array_equal(f['keys'], KEYS)
        return f['cov']


def choose(arm, pops, root):
    a = read(root, arm, 'vote')
    net = pops[:, :, 1]
    weights = np.abs(net[:, :, 12:72].reshape(len(KEYS), 64, 5, 12))
    sens = np.abs(net[:, :, :12])+(weights*np.abs(net[:, :, 72:, None])).sum(axis=2)
    b = 3*(sens*np.array([3, 3.65, 3.65, 1, 2.2, 1, 1, 1, 1.825, 0, 0, 0])).sum(axis=2)
    bound = np.broadcast_to(np.tile(b, (1, 6))[:, :, None], a.loss.shape)
    assert np.min(bound) > 0.
    rows = []
    for direction in (1, -1):
        eligible = (a.w > 0) & (a.loss*direction < 0) & (a.office > 0)
        quality = np.minimum(np.minimum(-direction*(a.p+a.cost)/(3*BOUND),
                                        direction*a.h/BOUND), a.g/bound)
        k = np.unravel_index(np.where(eligible, quality, -np.inf).argmax(), quality.shape)
        assert eligible[k] and quality[k] > 0.
        rows.append(dict(arm=arm, direction=direction, key=KEYS[k[0]], pair=k[1], side=k[2],
                         weight=a.w[k], cost=a.cost[k], actual=a.loss[k], grade=a.office[k],
                         proxy_gross=a.p[k]+a.cost[k], proxy_transfer=a.h[k],
                         proxy_review=a.g[k], bound=bound[k], rank=quality[k]))
    return rows


@njit(cache=True)
def recover(seed, pair, side, pop, peer):
    np.random.seed(seed)
    jobs = np.random.randint(1, 2147483646, (6*len(pop), 5))
    donors = np.random.randint(0, len(pop), (6*len(pop), 2))
    c, o = pop[pair % len(pop)]
    return parent(jobs[pair, side], jobs[pair, 3+side], c, o,
                  pop[donors[pair, side], 0], peer, np.full(2, 3.), ACCEPT)


@njit(cache=True, parallel=True)
def independent(seeds, crew, desk, workers, scene):
    result = np.zeros((len(seeds), len(NAMES)))
    m = np.full(2, 3.)
    for i in prange(len(seeds)):
        np.random.seed(seeds[i])
        z = result[i]
        for _ in range(SAMPLES):
            # Keep all three original offices' choices, information, prices and fees.
            for k in range(ISLE):
                if np.array_equal(crew[i], workers[i, k]) and scene[i, k, 6] == 0.:
                    continue
                wa, wb, _, _, va, vb, fee = scene[i, k]
                pa = true_p(prior(wa), np.random.random())
                pb = true_p(prior(wb), np.random.random())
                day = np.random.random((DAY, 9))
                offers(day)
                a = play(workers[i, k], day, wa, wb, pa, pb, va, vb)
                b = play(crew[i], day, wa, wb, pa, pb, va, vb)
                z[0] += a[0]-b[0]
                z[1] += grade(desk[i], a, va, vb, fee)-grade(desk[i], b, va, vb, 0.)
                z[3] += a[0]-b[0]+(vb-va)*(a[1]-b[1]-a[2]+b[2])
            r, h = tickets(0)
            wa, wb, pa, pb, va, vb = voyage(r, m, -1)
            a = play(workers[i, -1], h[0], wa, wb, pa, pb, va, vb)
            b = play(crew[i], h[0], wa, wb, pa, pb, va, vb)
            z[2] += a[0]-b[0]
            z[4] += (a[0]-b[0]+(scene[i, -1, 4]-va)*(a[1]-b[1])
                     +(scene[i, -1, 5]-vb)*(a[2]-b[2]))
    return result/SAMPLES


def run(source, root, stage):
    specs, crews, desks, workers, scenes = [], [], [], [], []
    for arm in ARMS:
        pops = populations(arm, source)
        for rec in choose(arm, pops, root):
            k, i, j = rec['key'], rec['pair'], rec['side']
            pop = pops[k-KEYS[0]]
            data, schedules, info = recover(k*1000+38500000, i, j, pop, arm == 'flex')
            assert abs(data[0]-data[1]-rec['actual']) < 1e-10
            assert abs(data[5]-rec['grade']) < 1e-10
            assert abs(data[3]-rec['cost']) < 1e-10
            specs.append(rec)
            crews.append(pop[i % len(pop), 0])
            desks.append(pop[i % len(pop), 1])
            workers.append(schedules)
            scenes.append(info)
    plan = pd.DataFrame(specs)
    path = HERE/'tables'/'picked.csv'
    if stage == 'select':
        plan.to_csv(path, index=False, float_format='%.12g', lineterminator='\n')
        return
    assert stage == 'repeat'
    pd.testing.assert_frame_equal(plan, pd.read_csv(path), check_dtype=False, rtol=1.e-9)
    results = independent(SEED+np.arange(len(plan)), np.stack(crews), np.stack(desks),
                          np.stack(workers), np.stack(scenes))
    span = math.sqrt(2*math.log(2*results.size/.05)/SAMPLES)
    output = []
    for i, rec in enumerate(specs):
        row = {name: rec[name] for name in ('arm', 'direction', 'key', 'cost')}
        width = span*np.array([87., rec['bound'], 29., 87., 29.])
        for k, name in enumerate(NAMES):
            row[name] = results[i, k]
            row[name+'_radius'] = width[k]
        s = rec['direction']
        row['passes'] = int(
            -s*row['gross'] - width[0] > .20 + (row['cost'] if s < 0 else 0.)
            and row['review'] > width[1] and s*row['child'] > .10+width[2])
        row['reverses'] = int(s*row['swapped'] > width[3])
        output.append(row)
    frame = pd.DataFrame(output)
    print(frame[['arm', 'direction', 'passes', 'reverses']].to_string(index=False))
    frame.to_csv(HERE/'tables'/'repeated.csv', index=False, float_format='%.10g', lineterminator='\n')


if __name__ == '__main__':
    run(Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3])
