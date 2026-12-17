"""Separate timing, endpoints, the vocabulary and the learned predictor."""
from pathlib import Path
import numpy as np
import sys
from prizes import BASIS, schedules
from curriculum import difference, operator, train, unit, section, trial
from search import get
from search_grade import data, principal

LEAD = BASIS.index('margin')
SWING = BASIS.index('swing')
PASS = BASIS.index('passes')
LAST = BASIS.index('finish')
TEMPO = BASIS.index('tempo')


def rules(work):
    packs = data(work)
    return {name: principal(np.stack([f[name+'w'][:, 0] for f in packs]))
            for name in ('broad','process','space')}


def projections(source, choices, reg=0.):
    # regress the proposed reward on chosen columns, without seeing any test games
    a = source[:, choices]
    return np.linalg.lstsq(a, source, rcond=1.e-6)[0]


def cheaper(q, w, allowed):
    beta = np.zeros_like(w)
    beta[allowed] = projections(q, allowed)@w
    return beta


def part_rules(w, q, scale):
    by = {'actual': w, 'margin': np.eye(len(w))[1], 'swing': np.eye(len(w))[SWING]}
    for label, take in [('timing', [SWING]), ('pass', [PASS]), ('triple', [PASS,TEMPO,LAST]),
                        ('path', list(range(15,22))), ('result', list(range(15))),
                        ('tactical', list(range(22,32)))]:
        erase = w.copy()
        erase[take] = 0
        by['omit_'+label] = erase
    for label, keep in [('pass', np.delete(np.arange(len(w)), PASS)),
                        ('path', np.delete(np.arange(len(w)), np.arange(15,22))),
                        ('timing', np.delete(np.arange(len(w)), SWING)),
                        ('terminal', np.arange(15)), ('now', np.arange(22,32))]:
        by['rebuild_'+label] = cheaper(q, w, keep)
    # Substitute signed placement and last-turn counts for signed passes.
    equiv = w.copy()
    equiv[TEMPO] -= equiv[PASS]*scale[TEMPO]/scale[PASS]
    equiv[LAST] += .5*equiv[PASS]*scale[LAST]/scale[PASS]
    equiv[15] = 0
    by['recode'] = equiv
    assert np.max(abs(q@w-q@equiv)) < .00001
    return by


def project_clock(dest, scale, n):
    with np.load(dest/'a.npz') as a, np.load(dest/'probe.npz') as b:
        # Condition on the horizon actually reached, omitting actions after passing.
        z = a['z']
        m = (z != 0).sum((-2, -1))-(a['x'] != 0).sum((-2, -1))[:, None, None]
        ell = z.sum((-1,-2))
        bell = (ell*m).mean(2)
        assert np.array_equal(z.sum((-1,-2)), a['x'].sum((-1,-2))[:, None, None]+
                              a['t'][...,3]+2*a['t'][...,4])
    return bell


def perform(work, n, k):
    dest = Path(work)/'paired'/str(n)/str(k)
    bank = get(work, 'paired', n, k)
    series = dict(np.load(dest/'sample.npz'))
    q = difference(series['ba'])/bank['scale']
    y = bank['target']
    # A different later market excludes direct use of swing and all exact
    # representations of passes via last mover or the signed placement count.
    price = schedules(n, k, 12, trial=6593)
    with np.load(dest/'a.npz') as a, np.load(dest/'probe.npz') as p:
        t = a['t'][:4096].reshape(-1,8).astype(float)
        assert series['dropped'] == 0
        tests = p['t'][:len(y)]
        assert abs(t[:,0]+t[:,3]-(1+t[:,5])/2).max() == 0
        v = (tests-t.mean(0))/t.std(0)
        original = np.tanh(v@price['sequences']).mean(2)
        assert np.max(np.abs(difference(original)-y[:,48:60])) < .00002
        masked = []
        for cols in ([7], [0,3,5,7], [0,3,4,5,7]):
            mask = np.ones(8)
            mask[cols] = 0
            w = mask[:,None]*price['sequences']
            w = w/np.linalg.norm(w, axis=0)
            masked.append(difference(np.tanh(v@w).mean(2)))
    y = np.hstack([y[:,:96], *masked])
    # New timing label from horizon times margin. Project swing on this
    # label and signed margin in the teaching sample.
    clock = project_clock(dest, bank['scale'], n)
    timing = difference(clock[..., None])
    total = np.column_stack([q[:,1], timing])
    par = np.linalg.lstsq(total, q[:, SWING], rcond=None)[0]
    from motifs import local
    from curriculum import whiten
    u = local(series['ya'])
    features = difference(u)/whiten(u)
    extra = difference(local(series['y']))/whiten(u)@operator(features, timing, .03)
    augmented = np.column_stack([bank['signal'], extra])
    decisions, names = [], []
    for name, w in rules(work).items():
        parts = part_rules(w.astype(float), q, bank['scale'])
        terms = {tag: np.r_[rule, 0] for tag,rule in parts.items()}
        projected = np.zeros(33)
        projected[1], projected[32] = par
        terms['endpoint_only'] = projected
        terms['timing_residual'] = terms['swing']-projected
        terms['replace_swing'] = terms['actual']-w[SWING]*terms['timing_residual']
        terms['residual_swing'] = terms['actual']-w[SWING]*projected
        v = np.stack(list(terms.values()))
        aligned = augmented@v.T
        teacher = np.sign(aligned[:, :1])
        agreement = (.5+.5*(np.sign(aligned)*teacher)).mean(0)
        cosine = unit(aligned.T) @ unit(aligned.T[:1]).T
        later = section(augmented, y, range(11))
        prize, orientations = trial(v, later, jobs=True)
        mean = prize.reshape(len(terms), -1, 12).mean(-1)
        baseline = mean[:, :8].mean(1)
        sharp = mean[:,4]
        response = np.column_stack([agreement, cosine, baseline, sharp, mean[:,8:]])
        decisions.append(response)
        names.append(list(terms))
    np.savez(dest/'surgery.npz', values=decisions, labels=names[0],
             fraction=1-np.sum((total@par-q[:,SWING])**2)/(q[:,SWING]**2).sum())


def summarize(work):
    from summary import interval, table
    rows = []
    for n in [8,12]:
        files = [dict(np.load(Path(work)/'paired'/str(n)/str(k)/'surgery.npz'))
                 for k in range(40,72)]
        v = np.stack([f['values'] for f in files])
        print(n, 'explained swing', np.mean([f['fraction'] for f in files]))
        for i, key in enumerate(['broad','process','space']):
            for j, label in enumerate(files[0]['labels']):
                score = v[:,i,j].mean(0)
                field = 3 if i==1 else 2
                rows.append(dict(nboard=n, market=key, intervention=label,
                                 match=score[0], cosine=score[1], overall=score[2],
                                 path=score[3], no_clock=score[4], fewer=score[5],
                                 unsigned=score[6],
                                 **interval(v[:,i,j,field]-v[:,i,0,field])))
    table(work, 'surgery', rows)


if __name__ == '__main__':
    work, *jobs = sys.argv[1:]
    if jobs:
        for job in jobs:
            n, k = divmod(int(job), 1000)
            perform(work, n, k)
    else:
        summarize(work)
