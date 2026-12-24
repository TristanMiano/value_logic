"""Compare the complete signed tastes in the SAME careers as learn.py.
Retrospective. Codex (GPT-6). From here python -B whole.py DEST 6
"""
from pathlib import Path
import sys
from concurrent.futures import ProcessPoolExecutor

import learn as m
import numpy as np


def scores(x, initial, fit):
    # x[refit, tariff, scope, side, paired path, feature]
    right = x[:, :, :, 1] if fit == 'same' else x[::-1, :, :, 1]
    gap = x[:, :, :, 0]-right
    active = gap*m.MASK[None, None, :, None, :]
    full = np.linalg.norm(gap, axis=-1)
    partial = np.linalg.norm(active, axis=-1)
    hidden = np.linalg.norm(gap-active, axis=-1)
    widths = np.linalg.norm(initial[:, :, 0]-initial[:, :, 1], axis=-1)
    joint = (full < widths-1.e-9) & (partial < 1.6-1.e-9)
    # Averaging over shared starting arms and paired refit labels.
    return dict(full=full, covered=partial, free=hidden, sq=full**2,
                covered_sq=partial**2, free_sq=hidden**2,
                opposed=(partial < 1.6-1.e-9) & (full > widths+1.e-9),
                both=joint, closer=full < widths-1.e-9,
                close=full < .25, loss=full > widths+1.e-9)


def district(j):
    block = m.simulation(j)
    fit = [m.learners(j, i) for i in (0, 1)]
    result = []
    for method in ('exact', 'never', 'radial', 'w4-24', 'w16-24', 'w64-24'):
        groups = [m.run(f[method], block)[0] for f in fit]
        for time in m.T:
            x = np.stack([g[time][0] for g in groups])
            for which in ('same', 'different'):
                z = scores(x, block[0], which)
                if which == 'same':
                    for i in range(2):
                        assert np.allclose(z['covered'][i].mean(-1), groups[i][time][1]['gap'])
                for p, fee in enumerate(m.TARIFF):
                    for k, n in enumerate(m.K):
                        row = {key: val[:, p, k].mean() for key, val in z.items()}
                        assert np.isclose(row['free_sq']+row['covered_sq'], row['sq'])
                        result.append(dict(method=method, fee=fee, constraints=n, date=time,
                                           fit=which, **row))
    return result


def run(dest, workers):
    with ProcessPoolExecutor(workers) as pool:
        rows = list(pool.map(district, range(m.N)))
    out = []
    for block in zip(*rows, strict=True):
        z = dict(block[0])
        for k in list(z)[5:]:
            y = np.array([r[k] for r in block])
            z[k] = y.mean()
            if k in ('full', 'opposed', 'sq', 'closer'):
                z[k+'_se'] = y.std(ddof=1)/np.sqrt(m.N)
        out.append(z)
    m.save(dest, out)
    import csv
    old = {}
    with Path('tables/careers.csv').open(encoding='utf8') as f:
        for row in csv.DictReader(f):
            key = (row['method'], row['fee'], int(row['constraints']), int(row['date']))
            old[key] = float(row['gap'])
    err = [abs(old[r['method'], r['fee'], r['constraints'], r['date']]-r['covered'])
           for r in out if r['fit']=='same']
    print('Old restricted gaps, maximum replay error', max(err))
    assert max(err) < 1.e-8


if __name__ == '__main__':
    run(Path(sys.argv[1]), int(sys.argv[2]))
