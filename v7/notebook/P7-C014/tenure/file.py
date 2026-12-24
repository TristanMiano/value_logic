"""Testing distant appointments. Run python -B file.py DEST [workers]."""
import csv
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import brentq
from scipy.stats import t

STEPS = (1, 9, 99, 999, 1000, 1001)
N = 64
GROUPS = 16
M = 128
FEES = (.005, .00648)
A = .90
D = .90
RHO = .75
BETA = D*A
G = (1+D)/2
SCALE = .018
LATE = np.array([.05, .50])[:, None]
ARMS = (('full', 0), ('fixed', 0), ('forward', 16), ('forward', 256), ('record', 16),
        ('balanced', 16), ('paths', 16), ('paths', 256), ('paths', 4096))


def odds(y):
    return np.minimum(1., y*y)


def coupled_counts(gen, n, p):
    # The same uniform offer would be accepted by both up to the smaller cutoff.
    low = np.minimum(p[0], p[1])
    high = np.maximum(p[0], p[1])
    both = gen.binomial(n, low)
    ratio = np.divide(high-low, 1-low, where=(low < 1), out=np.zeros_like(low))
    extra = gen.binomial(n-both, ratio.clip(0., 1.))
    return np.where(p[0] > p[1], [both+extra, both], [both, both+extra])


def sample(gen, n, y, m):
    active = np.full(y.shape[-1], m, dtype=int)
    value = np.zeros_like(y[0])
    discount = 1.
    for i in range(n-1, -1, -1):
        discount *= D
        active = gen.binomial(active, A)
        if not active.any():
            return value/m
        accepts = coupled_counts(gen, active, odds(y[i]))
        value += discount*(RHO/BETA*active - G*y[i]*accepts)
    # Last optional date after these common opportunities. No later active work.
    last = coupled_counts(gen, active, A*LATE)
    value += discount*D*(RHO/BETA)*last
    return value/m


def cohort(gen, kind, m, count=N, cap=STEPS[-1]):
    y = np.zeros((cap+1, 2, count))
    z = np.zeros_like(y)
    z[0] = y[0] = RHO*LATE
    fixed = brentq(lambda v: v-RHO-BETA*v*(1-G*odds(v)), 0., 2.)
    for j in range(1, cap+1):
        nxt = y[j-1]
        p = odds(nxt)
        z[j] = RHO + BETA*(z[j-1]-G*nxt*p)
        if kind == 'full':
            estimate = z[j]
        elif kind == 'fixed':
            estimate = fixed
        elif kind == 'paths':
            estimate = sample(gen, j, y, m)
        else:
            if kind == 'balanced':
                rate = np.floor(m*p + gen.random(count))/m
            else:
                rate = coupled_counts(gen, m, p)/m
            prior = z[j-1] if kind == 'record' else nxt
            estimate = RHO + BETA*(prior-G*nxt*rate)
        y[j] = np.clip(estimate, -2., 2.)
    return y, z


def retirement(gen, y, trials=M):
    n = y.shape[-1]
    active = np.ones((n, trials), dtype=bool)
    taste = np.zeros((2, n, trials))
    for i in range(len(y)-1, -1, -1):
        price = gen.random(active.shape)
        now = y[i, :, :, None]
        taste += SCALE*now*(price < odds(now))*active
        active &= gen.random(active.shape) < A
        if not active.any():
            break
    # Any extra date never produces an amendment.
    return (taste > .016).mean(-1), taste.mean(-1)


def payoff(y, z):
    p = odds(y)
    return p*(2*y*z-y*y-p/2)


def stats(gen, kind, m):
    y, z = cohort(gen, kind, m)
    out = {}
    for j in STEPS:
        u, v = y[j], z[j]
        p = odds(u)
        net = payoff(u, v)
        best = payoff(v.clip(-2., 2.), v)
        assert np.min(best-net) >= -1e-12
        out[j] = dict(buy=p, fixed=(p > FEES[0]/FEES[1]).astype(float),
                      loss=best-net, hurt=(net < 0).astype(float),
                      net=net, signed=u, error=np.abs(v-u),
                      ceiling=u*u, true=2*v*v.clip(-2., 2.)-v.clip(-2., 2.)**2)
    out[j]['private'], out[j]['taste'] = retirement(gen, y)
    return out


def block(i):
    print('start block', i, flush=True)
    return {kind+str(m): stats(np.random.default_rng([141426, i, j]), kind, m)
            for j, (kind, m) in enumerate(ARMS)}
def contrasts(report):
    def diff(kind, field='buy', j=1001):
        v = report[kind][j][field]
        return v[1]-v[0]

    def loss(kind):
        return report[kind][1001]['loss'].mean(0)

    return [
        ('forward16', diff('forward16'), -.06, .06),
        ('paths16', diff('paths16'), -.06, .06),
        ('forward256', diff('forward256'), .21, None),
        ('balanced', diff('balanced16'), .23, None),
        ('paths4096', diff('paths4096'), .19, None),
        ('even', diff('balanced16', j=1000), None, -.23),
        ('offer', diff('balanced16', 'fixed'), .77, None),
        ('later', diff('balanced16', 'private'), .05, None),
        ('later_paths', diff('paths16', 'private'), -.055, .055),
        ('trials', loss('paths16')-loss('paths256'), .003, None),
        ('loss', loss('forward16')-loss('balanced16'), .001, None),
        ('decrease', diff('forward16', j=1)-diff('forward16'), .15, None)
    ]


def write(root, name, table):
    names = list(dict.fromkeys(n for row in table for n in row))
    with (root/name).open('w', newline='', encoding='utf8') as f:
        writer = csv.DictWriter(f, fieldnames=names, lineterminator='\n')
        writer.writeheader()
        for row in table:
            writer.writerow({key: f'{v:.11g}' if isinstance(v, (np.floating, float)) else v
                             for key, v in row.items()})


def combine(blocks, root):
    root.mkdir(exist_ok=True, parents=True)
    report = {}
    table = []
    for name in blocks[0]:
        report[name] = {}
        for j in STEPS:
            vals = {key: np.concatenate([data[name][j][key] for data in blocks], axis=1)
                    for key in blocks[0][name][j]}
            report[name][j] = vals
            for i, q in enumerate(LATE[:, 0]):
                table.append(dict(method=name, remaining=j, chance=q,
                                  **{key: v[i].mean() for key, v in vals.items()}))
    write(root, 'calendar.csv', table)
    pre = contrasts(report)
    m = len(blocks)*N
    width = t.isf(.025/len(pre), m-1)
    tests = []
    rows = [dict(pair=i) for i in range(m)]
    for name, values, lo, hi in pre:
        x = values.mean()
        margin = width*values.std(ddof=1)/np.sqrt(m)
        good = bool((lo is None or x-margin > lo) and (hi is None or x+margin < hi))
        tests.append(dict(test=name, mean=x, lower=x-margin, upper=x+margin,
                          min_target=lo, max_target=hi, passed=int(good)))
        for i, u in enumerate(values):
            rows[i][name] = u
    write(root, 'checks.csv', tests)
    write(root, 'pairs.csv', rows)


if __name__ == '__main__':
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    if workers == 1:
        blocks = list(map(block, range(GROUPS)))
    else:
        with ProcessPoolExecutor(workers) as pool:
            blocks = list(pool.map(block, range(GROUPS)))
    combine(blocks, Path(sys.argv[1]))
