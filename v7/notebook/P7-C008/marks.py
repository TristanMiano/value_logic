"""Aggregate independent blocks from faculty.py, apply expect.py unchanged."""
import sys
from pathlib import Path
import numpy as np

from charter_school import assess, group, PAID
from evidence import grade, table
from expect import questions
from faculty import METRICS, SCHOOLS, POLICIES, SIZE
from pupils import FAMILIES

BASE = ('raw', 'tactics', 'initialized')
WORLDS = ('study', 'hold', 'plain', 'deeper', 'new', 'long')


def outcomes(path, keys):
    rows = []
    for k in keys:
        with np.load(path/'scratch'/f'school{k}.npz') as pack:
            assert pack['trial'] == k and pack['n'] == SIZE and pack['steps'] == 2048
            rows.append({name: pack[name] for name in pack.files if name != 'observed'})
    return {name: np.stack([r[name] for r in rows]).astype(float) for name in rows[0]}


def summarize(out, first, last):
    ids = list(range(first, last))
    rec = outcomes(out, ids)
    audits = rec['audit']
    row = audits[..., :3].min((1, 2))
    success = (row >= [.75, .75, .80]).all(-1)
    reliability = [(tag, z, '>', .8, True) for tag, z in zip(SCHOOLS, success.T)]
    grade(out, 'faculty_reliability', reliability, ids)
    stable = []
    for j, tag in enumerate(SCHOOLS):
        for layer in range(3):
            u = audits[:, :, layer, j]
            stable.append(dict(mission=tag, layer=layer+1,
                               **dict(zip(METRICS, u.mean((0, 1)))),
                               **dict(zip(('board_min', 'move_min', 'agree_min'),
                                          u[..., :3].min((0, 1)))),
                               joint=success[:, j].mean()))
    table(out, 'faculty_layers', stable)
    raw = rec['service'].mean((1, 3))
    extra = rec['alternate'].mean((1, 3))
    dists = []
    policies = []
    for trial, markets, alt in zip(ids, raw, extra):
        m, d = assess(markets, alt)
        dists.append(dict(trial=trial, **m))
        policies.append(dict(trial=trial, **dict(zip(SCHOOLS, d))))
    table(out, 'faculty_offers', dists)
    table(out, 'faculty_matches', policies)
    svc = group(np.concatenate([raw, extra], 1))
    base = group(np.concatenate([rec['baselines'], rec['random'].mean(1, keepdims=True)], 1))
    direct = rec['response']
    pub = rec['public']
    change = rec['switch']
    compare = rec['compare'].mean((1, 2))
    tests = questions(svc[:, 0], svc[:, 3], base, change, direct, pub, compare, dists)
    assert len(tests) == 34
    assert all(np.ptp(t[1]) > 0 or t[-1] is True for t in tests)
    grade(out, 'faculty_checks', tests, ids)
    current = (direct[:, 0, 0]+direct[:, 1, 1])*.5
    metrics = []
    for j, tag in enumerate(SCHOOLS):
        metrics.append(dict(mission=tag, switch=change[:, j].mean(),
                            appraise=current[:, j].mean(), public=pub[:, j].mean(),
                            match=rec['heads_agree'][:, j].mean(),
                            blind_move=compare[:, j, 0].mean(), blind_student=compare[:, j, 1].mean(),
                            positive=direct[:, 0, :, j].mean(), negative=direct[:, 1, :, j].mean()))
    table(out, 'faculty_teachers', metrics)
    gains = []
    for world, h in zip(WORLDS, svc.transpose(1, 0, 2, 3)):
        for j, tag in enumerate(SCHOOLS):
            gains.append(dict(sample=world, school=tag, **dict(zip(FAMILIES, h[:, j].mean(0)))))
    for j, tag in enumerate(BASE):
        gains.append(dict(sample='study', school=tag, **dict(zip(FAMILIES, base[:, j].mean(0)))))
    table(out, 'faculty_pupils', gains)
    # Distinguish a paid final exam and choosing after seeing deployment.
    champions = []
    a = svc[:, :, :32, :][..., PAID].mean(3)
    who = a[:, 0].argmax(1)
    r = np.arange(len(ids))
    for j, tag in enumerate(WORLDS):
        winners = a[:, j].argmax(1)
        for c, name in enumerate(POLICIES[:4]):
            picks = who//8 == c
            champions.append(dict(
                exam=tag, policy=name, selected=picks.sum(), now=(winners//8 == c).sum(),
                own=a[r, j, who][picks].mean() if picks.any() else '',
                deployment=a[:, j, c*8:(c+1)*8].mean(),
                best=a[:, j].max(1).mean()))
    table(out, 'faculty_winners', champions)


if __name__ == '__main__':
    path, *args = sys.argv[1:]
    summarize(Path(path), *map(int, args))
