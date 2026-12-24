"""Reanalyse the released calendar seeds. python -B bills.py DEST [workers]"""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sys
import numpy as np
import file as f


def credit(y, z):
    """Immediate expected net, maximum and all-holder expected gain, in multiples of F."""
    cash = f.payoff(y, z)
    better = f.payoff(z.clip(-2., 2.), z)
    total = np.tensordot(f.BETA**np.arange(len(y)), cash[::-1], axes=1)
    return cash[-1], better[-1], total


def direct(y):
    """Count all future performance errors for a founder with ideal zero."""
    n = len(y)-1
    b = f.SCALE*y
    p = np.minimum(y*y, 1.)
    x = np.zeros_like(p[0])  # average carried into an active date
    square = x.copy()
    gain = x.copy()
    for j in range(n+1):
        i = n-j
        t = f.A**j
        gain += f.D**j*((2./3)*t*x-square)
        # The active subset has seen all j earlier opportunities.
        square += t*(2*x+b[i])*p[i]*b[i]
        x += b[i]*p[i]
        gain -= f.D**j*(square+t*p[i]*(b[i]**2+f.FEES[1]*p[i]/2))
    # One possible additional work performance, then only clean terms.
    gain += f.BETA**(n+1)*f.LATE*(2./3)*x
    gain -= f.D**(n+1)*2*square/(1-f.D)
    return gain/f.FEES[1]


def block(i):
    out = {}
    for j, (kind, m) in enumerate(f.ARMS):
        g = np.random.default_rng([141426, i, j])
        y, z = f.cohort(g, kind, m)
        now, best, value = credit(y, z)
        assert np.allclose(direct(y), value, atol=1.e-11, rtol=1.e-11)
        later = f.payoff(z.clip(-2, 2), z)-f.payoff(y, z)
        out[kind+str(m)] = dict(first=now, total=value, private=best-now,
                                worst=later.max(axis=0), optimal=z[-1],
                                forecast=y[-1], buy=f.odds(y[-1]))
    return out


def summarize(blocks, root):
    rows = []
    for arm in blocks[0]:
        def concat(method, name):
            return np.concatenate([data[method][name] for data in blocks], axis=1)
        state = {k: concat(arm, k) for k in blocks[0][arm]}
        schedule = concat('full0', 'total')-state['total']
        state['schedule'] = schedule
        state['harm'] = schedule < -1.e-11
        state['harm_after'] = schedule-state['private'] < -1.e-11
        for j, chance in enumerate(f.LATE[:, 0]):
            row = {k: v[j].mean() for k, v in state.items()}
            diff = np.abs(state['buy'][1]-state['buy'][0])
            rows.append(dict(arm=arm, chance=chance, **row,
                             abs_gap=diff.mean(), large=(diff > .2).mean(),
                             se_private=state['private'][j].std(ddof=1)/32,
                             se_schedule=schedule[j].std(ddof=1)/32))
    root.mkdir(parents=True, exist_ok=True)
    f.write(root, 'accounts.csv', rows)


if __name__ == '__main__':
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    with ProcessPoolExecutor(workers) as pool:
        panels = list(pool.map(block, range(f.GROUPS)))
    summarize(panels, Path(sys.argv[1]))
