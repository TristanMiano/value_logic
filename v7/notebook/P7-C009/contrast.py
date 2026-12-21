"""Controlled change in the same agent with a private historical archive.
P7-C009. No outcomes used in infer(). See challenge_plan.md.
"""
import sys
from pathlib import Path
import numpy as np
from common import table, grade, stamp
from clinic import papers, MEASURES, TASKS, ROLES, draw, center, panel, fit, menu
from replay import quotes, test
from settle import loss

OFFERS = (('adverse', -.05, 1024), ('helpful', .05, 1024),
          ('independent', 0., 1024), ('brief', -.05, 128))
HALF_DISTANCE = .4


def gram(x):
    f = center(x)
    return f.T @ f


def infer(before, start, after, end, n, advantage):
    """Only observed design, two sets of interval quotes and assigned success prospect."""
    m0, m1 = gram(before)[0], gram(after)[0]
    z, eps = start
    u, delta = end
    value = (u@m1-z@m0)/(n*HALF_DISTANCE)
    error = (abs(m0)@eps+abs(m1)@delta)/(n*HALF_DISTANCE)
    if advantage < 0:
        reject = value > error
    elif advantage > 0:
        reject = value < -error
    else:
        # At equal probabilities and unknown strength, there is no sign test.
        reject = np.zeros(len(u), bool)
    return value, error, reject


def trial(seed):
    k, x, p, hp, y = papers(seed)
    probe = draw(seed, 513).random(len(p)) < p
    # Eliminate single-branch holder and authority differences by pairing the
    # very same historical roles on each side, independently randomized order.
    arms = []
    for measure in MEASURES[:2]:
        hx = panel(draw(seed, 4, measure), measure, x)
        f = np.c_[hx, hp, k]
        prior_price = fit(f, y).T
        prior = quotes(prior_price)
        fixed, free = test(f, *prior, probe.astype(float))
        query = menu(1.)
        micro = query[:, 0]-query[:, 1]
        old = prior_price@micro.T
        proposals = []
        for policy, net, n in OFFERS:
            rng = draw(seed, 514, n)
            sign = np.tile([-1., 1.], n//2)
            context = np.repeat(k[rng.integers(len(k), size=n//2)], 2, 0)
            chance = hx.mean()+HALF_DISTANCE*sign
            assert (chance > 0).all() and (chance < 1).all()
            p2 = .5+net*sign
            f2 = np.c_[chance, p2, context]
            seal = rng.random(n) < chance
            win = rng.random(n) < p2
            payment = np.c_[seal, win, context]@TASKS.T
            full = np.r_[f, f2]
            u = fit(full, np.r_[y, payment]).T
            updated = quotes(u)
            contrast, radius, rejection = infer(f, prior, full, updated, n, net)
            actual = sign@payment/n
            assert max(abs(contrast-actual)) < radius+1e-9
            final = u@micro.T
            proposals.append(np.stack([
                contrast, np.full(len(contrast), radius), rejection,
                loss(old, final).mean(-1), ((old < -.08) != (final < -.08)).mean(-1),
                old[:, 2], final[:, 2], (old[:, 2] < -.08) & (final[:, 2] >= -.08),
                old[:, 1], final[:, 1], fixed, free, actual, actual > 0], -1))
        arms.append(proposals)
    return np.array(arms)


def run(out, first, n):
    seeds = np.arange(first, first+n)
    names = ('value', 'radius', 'reject', 'drift', 'edit_drift', 'old', 'after',
             'lost', 'neutral', 'new_neutral', 'fixed', 'free', 'truth', 'positive')
    raw = np.stack([trial(s) for s in seeds])
    arr = dict(zip(names, np.moveaxis(raw, -1, 0)))
    stamp(out, 'contrast', seeds=seeds, **arr)
    rows = []
    for i, measure in enumerate(MEASURES[:2]):
        for j, (policy, net, cases) in enumerate(OFFERS):
            for t, role in enumerate(ROLES):
                rows.append(dict(registry=measure, arm=policy, outcome=role,
                    **{key:v[:, i, j, t].mean() for key, v in arr.items()}))
    table(out, 'contrast', rows)
    tests = []
    def add(tag, x, op, level, exact=False):
        tests.append((tag, x.reshape(n,-1).mean(-1), op, level, exact))
    z, missed = arr['reject'], arr['free']
    add('power', z[:, :, 0, 1].min(1), '>', .92, True)
    add('false', z[:, :, 0, 0].max(1), '<', .03, True)
    add('scale', z[:, :, 0, 1]-missed[:, :, 0, 1], '>', .75)
    add('aligned', z[:, :, 0, 1]-z[:, :, 1, 1], '>', .75)
    add('brief', z[:, :, 0, 1]-z[:, :, 3, 1], '>', .05)
    add('test_changes', arr['drift'][:, 0, 0, 0], '>', .025)
    add('price_direction', arr['after'][:, 0, 0, 0]-arr['after'][:, 0, 1, 0], '>', .02)
    add('reversed', arr['lost'][:, 0, 0, 0], '>', .10, True)
    grade(out, 'contrast_test', tests, seeds)


if __name__ == '__main__':
    run(Path(sys.argv[1]), *map(int, sys.argv[2:]))
