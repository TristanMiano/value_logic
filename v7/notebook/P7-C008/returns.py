"""P7-C008. Aggregate the grading experiment without opening any more questions."""
from pathlib import Path
import sys

import numpy as np

from evidence import grade, table
from faculty import METRICS
from intensity import GAMES
from tests_power import proposals, cases
from charter_school import group, PAID

NAMES = tuple(f'{name}_{a:g}' for name, a in GAMES)


def gather(path, size, keys, step):
    cases = []
    for k in keys:
        with np.load(path/'scratch'/f'power{size}_{k}_{step}.npz') as z:
            assert z['n'] == size and z['step'] == step and z['trial'] == k
            cases.append(dict(z))
    return {name: np.stack([r[name] for r in cases]).astype(float) for name in cases[0]}


def score_panels(path, first, last, sizes):
    keys = list(range(first, last))
    tests, stable, layers, pay, base, winners = [], [], [], [], [], []
    for n in sizes:
        panels = {k: gather(path, n, keys, k) for k in (256, 2048)}
        for label, values, comparison, threshold in proposals(panels[2048], panels[256]):
            tests.append((f'{n}_{label}', values, comparison, threshold))
        for step, d in panels.items():
            metrics = d['audit']
            valid = (metrics[..., :3] >= np.array([.75, .75, .80])).all((1, 3))
            h, detail = cases(d)
            heads = group(d['head']).mean(1)[..., PAID].mean(-1)
            benchmarks = group(d['baseline'])[..., PAID].mean(-1)
            base.append(dict(n=n, updates=step, raw=benchmarks[:, 0].mean(),
                             tactics=benchmarks[:, 1].mean()))
            win = np.argmax(h[:, 0], 1)
            for j, name in enumerate(NAMES):
                who = dict(n=n, updates=step, school=name)
                stable.append((f'{n}_{step}_{name}', valid[:, j], '>', .8, True))
                for l in range(3):
                    u = metrics[:, l, j]
                    layers.append(dict(**who, layer=l+1, joint=valid[:, j].mean(),
                                       **dict(zip(METRICS, u.mean(0))),
                                       board_min=u[:, 0].min(), move_min=u[:, 1].min(),
                                       choice_min=u[:, 2].min()))
                checks = {field: d[field][:, j].mean()
                          for field in ['ideal_flip', 'deeper_flip', 'own', 'priced', 'unannounced',
                                        'same_choice', 'teacher_agree']}
                tasks = detail[:, j].mean((0, 1))
                g = h[:, :, j].mean(0)
                pay.append(dict(**who, **checks, cka=d['shape'][:, :, j].mean(),
                                study=g[0], hold=g[1], deeper=g[2], outputs=heads[:, j].mean(),
                                near=tasks[:4].mean(), remote=tasks[4:].mean(),
                                whiten=g[3] if len(g)>3 else '',
                                low=g[4] if len(g)>4 else '', high=g[5] if len(g)>5 else '',
                                selected=np.sum(win == j)))
            for k, key in enumerate(keys):
                winners.append(dict(n=n, updates=step, block=key, best=NAMES[win[k]],
                                    study=h[k, 0, win[k]], hold=h[k, 1, win[k]],
                                    restudy=h[k, 1].max(), on_deeper=h[k, 2, win[k]],
                                    best_on_deeper=h[k, 2].max()))
    assert all(np.ptp(t[1]) > 0 for t in tests)
    grade(path, 'power_tests', tests, keys)
    grade(path, 'power_reliable', stable, keys)
    table(path, 'power_layers', layers)
    table(path, 'power_utility', pay)
    table(path, 'power_baseline', base)
    table(path, 'power_selection', winners)


if __name__ == '__main__':
    d, start, end, *ns = sys.argv[1:]
    score_panels(Path(d), int(start), int(end), list(map(int, ns)))
