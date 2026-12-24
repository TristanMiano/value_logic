"""Train voluntary buyers. python -B learn.py DEST [workers]"""
from pathlib import Path
import os

for _v in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[_v] = "1"

from concurrent.futures import ProcessPoolExecutor
import csv
import sys
import numpy as np
import torch
from torch import nn
from scipy.stats import t

torch.set_num_threads(1)
D = 8
N = 96
P = 24
T = (16, 128, 512)
K = (1, 2, 8)
WIDTH = (4, 16, 64)
Q = np.arange(9)/8
A = 1.5
DEN = A + Q**2
SLOPE = A*(1-Q)**2/DEN
BASE = 1/DEN - 1/(A+1)
PRICES = np.stack([1.*(Q < 1), 1-Q])/120
TARIFF = ('flat', 'share')
MASK = (np.arange(D)[None, :] < np.array(K)[:, None])
NTEST = 1024
SEED = 141425


def rng(j, *keys):
    return np.random.default_rng([SEED, j, *keys])


def units(g, shape):
    u = g.normal(size=(*shape, D))
    return u / np.linalg.norm(u, axis=-1, keepdims=True)


def data(g, n):
    x = units(g, (n,))*g.uniform(0., 1.6, (n, 1))
    th = units(g, (n,))
    b = (th[:, None] + (Q*(1-Q))[:, None]*x[:, None])/DEN[:, None]
    clean = Q[:, None]*(x[:, None]+b) - x[:, None]
    actual = 1 - ((b-th[:, None])**2 + .5*b*b + clean**2).sum(-1)
    return x, actual[:, :-1] - actual[:, -1:]


def known(x):
    return BASE[:-1] - (x*x).sum(-1, keepdims=True)*SLOPE[:-1]


def charge(y, p):
    y = np.concatenate([y, np.zeros_like(y[..., :1])], axis=-1)
    return y/16 - PRICES[p]


def decide(y, p):
    pro = charge(y, p)
    # Prefer larger q on an exact tie.
    return 8 - pro[..., ::-1].argmax(-1)


def cka(u, v):
    u, v = [a.astype(float)-a.mean(axis=0, dtype=float) for a in (u, v)]
    return np.square(u.T @ v).sum()/max(1e-16, np.linalg.norm(u.T@u)*np.linalg.norm(v.T@v))


def probe(u, y):
    h = NTEST//2
    u = u.astype(float)
    u -= u[:h].mean(axis=0)
    fit = u[:h]
    beta = np.linalg.solve(fit.T@fit + np.eye(fit.shape[1])*.001, fit.T@y[:h])
    err = u[h:]@beta + y[:h].mean() - y[h:]
    return 1 - np.mean(err**2)/y[h:].var()


def linear(x, y):
    def features(z):
        return np.stack([np.ones(z.shape[:-1]), (z*z).sum(-1)], axis=-1)
    b = np.linalg.lstsq(features(x), y, rcond=None)[0]
    return lambda z: features(z) @ b


class Fit:
    def __init__(self, model):
        self.weight = [p.detach().numpy().copy() for p in model.parameters()]

    def hidden(self, x):
        a, b, c, d = self.weight[:4]
        u = np.maximum(0., x.astype(np.float32) @ a.T + b)
        return u, np.maximum(0., u @ c.T + d)

    def __call__(self, x):
        u, v = self.hidden(x)
        e, f = self.weight[4:]
        return v @ e.T + f


def train(x, y, j, actor, width):
    seed = rng(j, 500+actor, width)
    torch.manual_seed(int(seed.integers(1 << 50)))
    net = nn.Sequential(nn.Linear(D, width), nn.ReLU(), nn.Linear(width, width),
                        nn.ReLU(), nn.Linear(width, 8))
    X, Y = (torch.from_numpy(a.astype(np.float32)) for a in (x, y))
    opt = torch.optim.AdamW(net.parameters(), lr=.004)
    out = {}
    for epoch in range(1, 25):
        for ix in torch.randperm(len(X)).split(256):
            loss = (net(X[ix]) - Y[ix]).square().mean()
            opt.zero_grad(set_to_none=True)
            loss.backward()
            opt.step()
        if epoch in (2, 24):
            out[f'w{width}-{epoch}'] = Fit(net)
    return out


def learners(j, i):
    x, y = data(rng(j, i), 12288)
    out = {'exact': known, 'radial': linear(x, y)}
    for w in WIDTH:
        out.update(train(x, y, j, i, w))
    out['never'] = lambda z: np.zeros_like(known(z))
    return out


def assess(j, tag, fits, test):
    baseline = known(test)
    distance = (test**2).sum(-1)
    extra = {}
    if tag.startswith('w'):
        for i, (u, v) in enumerate(zip(*(net.hidden(test) for net in fits)), start=1):
            extra[f'cka{i}'] = cka(u, v)
            extra[f'r2_{i}'] = .5*(probe(u, distance)+probe(v, distance))
    prediction = np.stack([fit(test) for fit in fits])
    out = []
    for p, tariff in enumerate(TARIFF):
        choice = decide(prediction, p)
        truth = charge(baseline, p)
        best = decide(baseline, p)
        actual = truth[np.arange(len(test)), choice]
        out.append(dict(group=j, method=tag, fee=tariff,
                        agree=(choice[0] == choice[1]).mean(),
                        error=(choice != best).mean(),
                        bought=(choice < 8).mean(),
                        wrong_pay=((choice < 8) & (best == 8)).mean(),
                        unaffordable=(actual < -1e-12).mean(),
                        net=actual.mean(),
                        regret=(truth.max(-1) - actual).mean(),
                        rmse=np.sqrt(np.mean((baseline-prediction)**2))/16, **extra))
    return out
# Vector axes in deployment are tariff, constraints, sign, paired history, feature.
def simulation(j):
    g = rng(j, 100)
    rot, r = np.linalg.qr(g.normal(size=(D, D)))
    rot *= np.sign(np.diag(r))
    th = units(g, (T[-1], P))
    x0 = np.zeros((2, len(K), 2, P, D))
    x0[:, :, 0, :, 0] = .8
    x0[:, :-1, 0, :, -1] = .6
    x0[:, :, 1] = -x0[:, :, 0]
    return x0, th, rot


def run(fit, block):
    init, shocks, rot = block
    x = init.copy()
    mask = MASK[None, :, None, None, :]
    fee = np.arange(2)[:, None, None, None]
    cum = np.zeros(x.shape[:-1])
    regret, payment, power, worse = [cum.copy() for _ in range(4)]
    buys = np.zeros(cum.shape, np.int32)
    snapshots = {}
    tickets = []
    for step, th in enumerate(shocks, start=1):
        e = x*mask
        sq = (e*e).sum(-1)
        signal = (e.reshape(-1, D) @ rot).reshape(x.shape)
        ids = decide(fit(signal.reshape(-1, D)).reshape(*sq.shape, 8), fee)
        q = Q[ids]
        cost = PRICES[fee, ids]
        true = (BASE[ids]-SLOPE[ids]*sq)/16-cost
        best = ((BASE - SLOPE*sq[..., None])/16 - PRICES[fee]).max(-1)
        regret += best - true
        worse += true < -1e-12
        cum += true
        payment += cost
        power += 1-q
        buys += (ids < 8)
        tickets.append(ids.astype('u1'))
        b = (th + (q*(1-q))[..., None]*e)/DEN[ids, None]
        x = x + q[..., None]*b - (1-q)[..., None]*e
        if step not in T:
            continue
        delta = (x*mask)**2
        sq = delta.sum(-1)
        # Equal weights over signs and histories. The paired gaps compare the same fit.
        active = (x[:, :, 0]-x[:, :, 1])*MASK[None, :, None, :]
        gap = np.linalg.norm(active, axis=-1)
        metrics = dict(close=sq < .25**2, exact=sq < 1e-14, ever=buys > 0,
                       protect=sq/16, costly=sq > .16+1e-13, paid=buys/step,
                       grant=power/step, fees=payment/step, gain=cum/step,
                       regret=regret/step, worse=worse/step,
                       founder=((x-init)**2).sum(-1)/16,
                       incoming=ids < 8, broke=(sq > 1.6**2))
        means = {key: arr.mean((-2, -1)) for key, arr in metrics.items()}
        means['gap'] = gap.mean(-1)
        means['free_gap'] = np.abs(x[:, :, 0, :, -1]-x[:, :, 1, :, -1]).mean(-1)
        means['free_gap'][:, -1] = 0.
        snapshots[step] = (x.copy(), means)
    return snapshots, np.stack(tickets)


def careers(j, tag, group, block):
    a, b = [run(fit, block) for fit in group]
    out = []
    for step in T:
        u, left = a[0][step]
        v, right = b[0][step]
        avg = {key: (left[key]+right[key])*.5 for key in left}
        avg['repeat_gap'] = np.linalg.norm(u-v, axis=-1).mean((-2, -1))
        avg['repeat_q'] = (a[1][:step] == b[1][:step]).mean((0, 3, 4))
        for p, tariff in enumerate(TARIFF):
            for k, dim in enumerate(K):
                out.append(dict(group=j, method=tag, fee=tariff, constraints=dim, date=step,
                                **{m: val[p, k] for m, val in avg.items()}))
    return out


def contrasts(tst, rows):
    def err(tag, key='regret'):
        return np.mean([row[key] for row in tst if row['method'] == tag])

    m = {(r['method'], r['fee'], r['constraints'], r['date']): r for r in rows}

    def z(k, name='close', tag='w64-24', tariff='flat', step=512):
        return m[tag, tariff, k, step][name]

    return [
        ('width_test', err('w4-24')-err('w64-24'), .0004),
        ('learning', err('w64-2')-err('w64-24'), .0001),
        ('agreement', err('w64-24', 'agree'), .70),
        ('distance', err('w64-24')-err('radial'), .00002),
        ('scope', z(1)-z(8), .48),
        ('scope_fitted', z(1, tag='radial')-z(8, tag='radial'), .65),
        ('price', z(8, tariff='share')-z(8), .30),
        ('resolution', z(1, 'exact', 'exact')-z(1, 'exact', 'exact', 'share'), .65),
        ('age', z(1)-z(1, step=16), .24),
        ('stake', z(1, 'protect')-z(1, 'protect', step=16), 0.),
        ('capacity', z(8, 'protect')-z(8, 'protect', tag='w4-24'), .12),
        ('preserve', z(1, 'free_gap'), .70),
    ]


def district(j):
    left, right = learners(j, 0), learners(j, 1)
    test = data(rng(j, 90), NTEST)[0]
    block = simulation(j)
    diagnostics = []
    histories = []
    for tag in left:
        group = [left[tag], right[tag]]
        diagnostics.extend(assess(j, tag, group, test))
        histories.extend(careers(j, tag, group, block))
    assert min(row['regret'] for row in diagnostics+histories) >= -1e-11
    print('district', j, flush=True)
    return diagnostics, histories, contrasts(diagnostics, histories)
def combine(panels):
    rows = []
    for sample in zip(*panels, strict=True):
        item = {}
        for key in sample[0]:
            if key == 'group':
                continue
            if key in ('method', 'constraints', 'date', 'fee'):
                assert all(d[key] == sample[0][key] for d in sample)
                item[key] = sample[0][key]
            else:
                a = np.array([d[key] for d in sample])
                assert np.isfinite(a).all()
                item[key] = a.mean()
        rows.append(item)
    return rows


def save(path, rows):
    keys = list(dict.fromkeys(key for row in rows for key in row))
    with path.open('w', encoding='utf8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=keys, lineterminator='\n')
        writer.writeheader()
        for row in rows:
            writer.writerow({k: f'{v:.11g}' if isinstance(v, (float, np.floating)) else v
                             for k, v in row.items()})


def write(root, results):
    root.mkdir(parents=True, exist_ok=True)
    diagnostics, histories, tests = zip(*results)
    units_table = [dict(group=j, **{key: z for key, z, cut in row}) for j, row in enumerate(tests)]
    save(root/'units.csv', units_table)
    save(root/'careers.csv', combine(histories))
    save(root/'evaluation.csv', combine(diagnostics))
    table = []
    n = len(tests)
    c = t.ppf(1-.025/len(tests[0]), n-1)
    for vals in zip(*tests, strict=True):
        name, _, cut = vals[0]
        z = np.array([v for m, v, k in vals])
        mean = z.mean()
        width = z.std(ddof=1)*c/np.sqrt(n)
        table.append(dict(test=name, value=mean, lower=mean-width, upper=mean+width,
                          target=cut, passed=int(mean-width > cut)))
    save(root/'tests.csv', table)


def main():
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    if workers == 1:
        results = [district(j) for j in range(N)]
    else:
        with ProcessPoolExecutor(workers) as pool:
            results = list(pool.map(district, range(N)))
    write(Path(sys.argv[1]), results)


if __name__ == '__main__':
    main()
