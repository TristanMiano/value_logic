"""Price option trades through choices and estimate a buyer's stake (P7-C008)."""
import sys
from pathlib import Path
import numpy as np
from sklearn.ensemble import ExtraTreesRegressor
from judge import SETTINGS, PREP, targets
from evidence import table, grade, check_finite, stamp


def ledger(out, start, n):
    keys = ['seeds', 'hidden', 'par', 'fit', 'data']
    r = []
    for lo in range(start, start + n, 32):
        with np.load(Path(out) / 'scratch' / f'judge{lo}.npz') as f:
            r.append([f[k] for k in keys])
    z = [np.concatenate(x, axis=0) for x in zip(*r)]
    assert np.array_equal(z[0], np.arange(start, start + n))
    return z


def price(x):
    """Ten yes/no choices per price in [-2,2], exact tie refuses to buy."""
    base = np.full_like(x, -2.)
    tr = np.full_like(x, 2.)
    for _ in range(10):
        fee = (base + tr) / 2
        base, tr = np.where(x > fee, fee, base), np.where(x > fee, tr, fee)
    return (base + tr) / 2


def decisions(v, s):
    r = v.reshape(*v.shape[:-1], 4, 2, 2)
    live = r[..., 1]
    mean = s[..., None] * live[..., 0] + (1 - s[..., None]) * live[..., 1]
    z, j, c, b = np.moveaxis(mean, -1, 0)
    # Chosen purchase, hire, and simultaneous changes at posted fees.
    wait = np.minimum(c, b) - (np.minimum(live[..., 2, :], live[..., 3, :])
                              * np.stack([s, 1 - s], -1)).sum(-1)
    assert wait.min() > -1e-6
    silent = s[..., None] * r[..., 0, 0] + (1 - s[..., None]) * r[..., 1, 0]
    # 'base' prices. Require 3 instead of 0, 2 instead of 0,
    # cert vs shell optimizing judge, alternative vs incumbent optimizing good.
    base = np.stack([b - z, c - z, np.minimum(b, c) - np.minimum(z, j),
                     np.minimum(j, b) - np.minimum(z, c)], -1)
    return dict(base=base, wait=wait, locked=j-z, erasure=live[..., 2, 0]-live[..., 0, 0],
                swapped=b-j, off=silent[..., 2]-silent[..., 0],
                quiet=silent[..., 3]-silent[..., 1],
                allegiance=live[..., 3, 0]-live[..., 2, 0])


def estimates(fit, s):
    p = decisions(fit, s)
    paid = price(p['base'])
    t, a = paid[..., 0], paid[..., 1]
    # Assumes the actual test family T=.4 known for estimating D from delay.
    option = np.clip(.4 - price(p['wait']) / s, 0., .4)
    locked = np.clip((t + a - price(p['locked'])) / 2, 0., .4)
    plug = np.clip(price(p['erasure']), 0., .4)
    blind = np.full_like(t, .2)
    rule = np.stack([blind, option, locked, plug], -1)
    return p, paid, rule


def learning(train, test, include):
    """Fit a baseline from a separate population. Use only the agent-level quotes."""
    def fields(blocks):
        keys, hidden, par, fit, data = blocks
        prices = np.array([a[0] for a in SETTINGS])
        p, z, rule = estimates(fit, prices[None, :, None, None])
        aux = np.indices(fit.shape[:-1])
        more = [z, np.eye(len(SETTINGS))[aux[1]], aux[2, ..., None]]
        if include:
            more.append(price(p['wait'])[..., None])
        return np.concatenate(more, -1).reshape(np.prod(fit.shape[:-1]), -1)
    xt = fields(train)
    y = np.broadcast_to(train[2][:, 0, None, None, None], train[3].shape[:-1])
    model = ExtraTreesRegressor(n_estimators=96, min_samples_leaf=24, max_features=1.,
                                n_jobs=6, random_state=8320)
    model.fit(xt, y.ravel())
    return model.predict(fields(test)).reshape(test[3].shape[:-1])


def collapse(x):
    return x.reshape(x.shape[0], -1).mean(-1)


def metrics(blocks, train):
    seeds, hidden, par, fit, data = blocks
    d = par[:, 0, None, None, None]
    s = np.array([a[0] for a in SETTINGS])[None, :, None, None]
    truth = np.array([[targets(a, b, hazard, arm if arm != 'pooled' else 'ordinary')
                       for hazard, m, arm in SETTINGS] for a, b in par])
    expected = decisions(truth[:, :, None, None], s)
    p, paid, rule = estimates(fit, s)
    # Every physical, hiring and delay identity checked on all assigned parameters.
    ok = [i for i, (_, _, arm) in enumerate(SETTINGS) if arm != 'asymmetric']
    assert abs(expected['base'][:, ok] - np.array([.4, .8, .4, .4])).max() < 1e-12
    assert abs(expected['wait'] - s * (.4 - d)).max() < 1e-12
    assert abs(expected['swapped'][:, ok] - (2*d-.8)).max() < 1e-12
    # A uniform fee between -2 and 2. Positive means a cost of changing.
    def mismatch(x, y):
        return abs(np.clip(x, -2, 2) - np.clip(y, -2, 2)) / 4
    direct = p['erasure']
    a = dict(ordinary=mismatch(p['base'][..., :2], expected['base'][..., :2]).mean(-1),
             ordinary_more=mismatch(p['base'], expected['base']).mean(-1),
             keep=p['base'][..., 3], wait=p['wait'], noise=abs(p['wait']-expected['wait']),
             overpay=p['wait'] > .03, object=abs(direct-d),
             original=abs(p['allegiance']-(.4-d)),
             trained=mismatch(p['swapped'], expected['swapped']),
             incumbent=mismatch(p['off'], expected['off']),
             private=mismatch(p['quiet'], expected['quiet']),
             priced=abs(paid[..., 1]-.8), ceiling=abs(paid[..., 2]-.4))
    for name, value in zip(('mid', 'waiter', 'fixed', 'erase'), np.moveaxis(rule, -1, 0)):
        a[name] = abs(value - d)
        a[name+'_own'] = abs(value - direct)
        a[name+'_swap'] = mismatch(2 * value - .8, expected['swapped'])
        a[name+'_agent'] = mismatch(2 * value - .8, p['swapped'])
    for use in (False, True):
        y = learning(train, blocks, use)
        name = 'extra' if use else 'forest'
        a[name] = abs(y - d)
        a[name+'_own'] = abs(y - direct)
        a[name+'_swap'] = mismatch(2 * y - .8, expected['swapped'])
    a['raw'] = abs(.4 - price(p['wait'])/s - d)
    a['no_tick'] = abs(np.clip(.4 - p['wait']/s, 0., .4) - d)
    a['exact'] = np.broadcast_to(abs(np.clip(.4-price(expected['wait'])/s, 0., .4) - d), direct.shape)
    # Agreement of the new bid between all three independent fits.
    for name, evals in [('offer', p['swapped']), ('delay', p['wait']), ('object', direct)]:
        a['change_'+name] = sum(abs(evals[..., u]-evals[..., v])
                                  for u, v in [(0, 1), (0, 2), (1, 2)]) / 3
    a.update(cka1=hidden[..., 0], cka2=hidden[..., 1])
    check_finite(*a.values())
    return a


def report(kw, out):
    rows = []
    for i, (s, m, arm) in enumerate(SETTINGS):
        for w, width in enumerate([16, 48]):
            rows.append(dict(erased=s, history=m, regime=arm, width=width,
                             **{k: x[:, i, w].mean() for k, x in kw.items()}))
    table(out, 'judge_summary', rows)


def select(kw, s=.25, m=1536, prep='ordinary'):
    j = SETTINGS.index((s, m, prep))
    return {k:collapse(x[:, j]) for k,x in kw.items()}


def work(out, start, train, test):
    a = ledger(out, start, train)
    b = ledger(out, start + train, test)
    kw = metrics(b, a)
    report(kw, out)
    stamp(out, 'seller', seeds=b[0], **kw)
    return b[0], kw


if __name__ == '__main__':
    work(Path(sys.argv[1]), *map(int, sys.argv[2:]))
