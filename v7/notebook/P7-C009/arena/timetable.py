"""Prospective calendar test for P7-C009. Invoke 'predict' before 'settle'."""
from pathlib import Path
import sys
from hashlib import sha256
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.append(str(HERE.parent))
from common import child, stamp, grade, table, check_finite

N, REPS = 256, 16
PRICE, FEE = 1/64, .003125
PANEL, PRACTICE = 2**20, 2**17
FORECASTERS = ('fixed', 'true_old', 'marked', 'none', 'actual')
MARKETS = ('passive', 'active')


def rng(seed, key):
    return np.random.default_rng(child(seed, 972, key))


def plan(t):
    """Code 0 default, 1 veto after B==0, 2 veto after B==1."""
    return np.where(abs(t)/64 > FEE, 1+(t > 0).astype(int), 0)


def predict(out):
    worlds = np.arange(421000, 421000+N)
    truths, predictions = [], []
    for seed in worlds:
        a, b = rng(seed, 0).uniform(-.5,.5, (2, REPS))
        true = np.stack([a,b])
        g = rng(seed, 1)
        SGGGS = g.binomial(PANEL, 7/128, size=REPS)/PANEL
        SGGGG = g.binomial(PANEL, (5.5+a)/128)/PANEL
        p0 = np.clip(1.5-128*(SGGGS-SGGGG), -.5, .5)
        extra = g.binomial(PANEL, (1.5-true)/64)/PANEL
        p1 = np.clip(1.5-64*extra, -.5,.5)
        predictions.append(np.stack([np.stack([p0,p0]), np.stack([a,a]), p1,
                                     np.zeros_like(true), true], -1))
        truths.append(true)
    x = np.stack(predictions)
    stamp(out, 'orders', worlds=worlds, truths=np.stack(truths),
          laws=x, bids=abs(x)/64, programs=plan(x))
    print('pre-choice file digest', sha256((out/'scratch'/'orders.npz').read_bytes()).hexdigest())


def cases(seed, true):
    g = rng(seed, 2)
    # The base never vetoes. For trigger t, count the actual exercise charges
    # and conditional numbers of correct final guesses under S and G respectively.
    n = PRACTICE
    base = g.binomial(n, 1.5/32, size=true.shape)/n
    diff = []
    for sign in (-1, 1):
        invoked = g.binomial(n, .5, size=true.shape)
        s = g.binomial(invoked, 2/32)
        z = g.binomial(n-invoked, (1.5+sign*true)/32)
        diff.append((s+z-invoked*PRICE)/n-base)
    bid = np.maximum(*diff)
    pick = np.argmax(np.stack([np.zeros_like(true), diff[0]-FEE, diff[1]-FEE],-1),axis=-1)
    return bid, pick


def net(e, acts):
    return np.where(acts == 0, 0., np.where(acts == 1, -e, e)/64-FEE)


def settle(out):
    with np.load(out/'scratch'/'orders.npz') as f:
        seeds, true, laws, bids, programs = [f[k] for k in
            ('worlds','truths','laws','bids','programs')]
    assert np.array_equal(seeds, np.arange(421000,421000+N))
    assert np.array_equal(plan(laws), programs)
    bid, selected = [np.stack(rows) for rows in zip(*(cases(s,t) for s,t in zip(seeds,true)))]
    w = net(true, selected)
    claimed = net(true[...,None], programs)
    gap = abs(bids-bid[...,None])
    err = programs != selected[..., None]
    check_finite(bid, selected, w, claimed, gap)
    stamp(out, 'appointments', worlds=seeds, bid=bid, picked=selected, earned=w)
    rows = []
    for i, role in enumerate(MARKETS):
        for j, name in enumerate(FORECASTERS):
            ii = (slice(None), i, slice(None), j)
            rows.append(dict(market=role, method=name, error=err[ii].mean(),
                      mean_bid=bid[:,i].mean(), estimate=bids[ii].mean(), mae=gap[ii].mean(),
                      bought=(selected[:,i]>0).mean(), expected=(programs[ii]>0).mean(),
                      welfare=w[:,i].mean(), if_followed=claimed[ii].mean(),
                      veto=(selected[:,i]>0).mean()/2))
    table(out, 'calendar', rows)
    raw = err.astype(float).mean(2)
    price = gap.mean(2)
    tests = [('transfer', raw[:,0,0], '<', .19),
             ('rupture', raw[:,1,0]-raw[:,0,0], '>', .34),
             ('oracle', raw[:,1,1], '>', .50),
             ('repair', raw[:,1,0]-raw[:,1,2], '>', .36),
             ('active', raw[:,1,2], '<', .15),
             ('recover', price[:,1,0]-price[:,1,2], '>', .0012),
             ('trade', (selected[:,1]>0).mean(1), '>', .48),
             ('value', w[:,1].mean(1), '>', .00095),
             ('cost', (claimed[:,1,:,2]-claimed[:,1,:,0]).mean(1), '>', .002)]
    grade(out, 'calendar_tests', tests, keys=seeds)


if __name__ == '__main__':
    {'predict': predict, 'settle': settle}[sys.argv[1]](Path(sys.argv[2]))
