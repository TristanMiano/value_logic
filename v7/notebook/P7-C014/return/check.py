"""Recompute finite-contract outcomes by direct losses. python -B check.py [TABLES]"""
import learn as study
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.stats import t
import csv
import sys
from pathlib import Path


def read(p):
    with p.open(encoding='utf8') as f:
        return list(csv.DictReader(f))


def close(x, y, tol=1e-9):
    assert np.allclose(x, y, atol=tol, rtol=tol), (x, y)


def realized(e, th, q):
    # Weighted least squares via stacked residuals. Keep rows separate.
    mat = np.vstack((np.eye(8), np.sqrt(.5)*np.eye(8), q*np.eye(8)))
    rhs = np.concatenate((th, np.zeros(8), (1-q)*e))
    b = np.linalg.lstsq(mat, rhs, rcond=None)[0]
    gain = th@th - np.linalg.norm(mat@b-rhs)**2
    return gain, q*(e+b)


def verify_receipts():
    g = study.rng(0, 0)
    x, training = study.data(g, 12288)
    g = study.rng(0, 0)
    x2 = g.normal(size=x.shape)
    x2 /= np.linalg.norm(x2, axis=1)[:, None]
    x2 *= g.uniform(0, 1.6, size=(len(x2), 1))
    close(x, x2)
    for row in range(131):
        e = x[row]
        th = g.normal(size=8)
        th /= np.linalg.norm(th)
        u = np.array([realized(e, th, q)[0] for q in study.Q])
        v = np.array([realized(e, -th, q)[0] for q in study.Q])
        close(u[:-1]-u[-1], training[row])
        close(((u+v)[:-1]-(u+v)[-1])/2, study.known(e))
    assert (study.known(np.zeros(8)) > 0).all()


def verify_votes():
    for r in np.linspace(0., 8., 201):
        x = r*r
        def value(q):
            return (1-1.5*(1-q)**2*x)/(1.5+q*q)/16
        for j, pct in enumerate([lambda q: float(q < 1), lambda q: 1-q]):
            exact = np.array([value(q)-pct(q)/120 for q in study.Q])
            close(exact - value(1), study.charge(study.known(r*np.eye(8)[0]), j))
            q = minimize_scalar(lambda q:-value(q)+pct(q)/120,
                                method='bounded', bounds=(0, 1),
                                options={'xatol': 1e-12}).x
            if j == 0:
                buy = value(q)-1/120 > value(1)
                assert buy == (x < 16/75)
                if buy:
                    assert ((q*(1.5+q)*r+q)/(1.5+q*q) <= .924*r+1e-8)
            else:
                assert 0 < q < 1
                rho = q*(1.5+q)/(1.5+q*q)
                eta = q/(1.5+q*q)
                assert rho*r+eta > r
                if r >= .25:
                    assert (rho*r)**2+eta**2-x <= -1/150


def one_path():
    g = study.rng(0, 0)
    x, y = study.data(g, 12288)
    fit = study.train(x, y, 0, 0, 64)['w64-24']
    initial, shocks, rot = block = study.simulation(0)
    snap, ids = study.run(fit, block)
    for idx in [(0, 0, 0, 1), (1, 1, 1, 12), (1, 2, 0, 23)]:
        fee, constraints, sign, j = idx
        h = study.K[constraints]
        u = initial[idx].copy()
        for i, th in enumerate(shocks[:, j]):
            critic = u.copy()
            critic[:h] = 0
            e = u-critic
            pred = np.append(fit(e @ rot)/16, 0.) - study.PRICES[fee]
            decision = ids[i][idx]
            assert pred.max() - pred[decision] < 1e-7
            u = critic + realized(e, th, study.Q[decision])[1]
            if i+1 in snap:
                close(u, snap[i+1][0][idx])


def check_tables(root):
    raw = read(root/'units.csv')
    tests = read(root/'tests.csv')
    careers = read(root/'careers.csv')
    test = read(root/'evaluation.csv')
    assert [int(r['group']) for r in raw] == list(range(96))
    assert len(tests) == 12 and len(careers) == 162 and len(test) == 18
    from_tables = study.contrasts(
        [dict(r, regret=float(r['regret']), agree=float(r['agree'])) for r in test],
        [{k: v if k in ('method', 'fee') else int(v) if k in ('constraints', 'date')
          else float(v) for k, v in r.items()} for r in careers])
    for i, row in enumerate(tests):
        a = np.array([float(v[row['test']]) for v in raw])
        rad = t.isf(.05/24, 95)*a.std(ddof=1)/np.sqrt(96)
        close(a.mean(), from_tables[i][1])
        close(a.mean(), float(row['value']))
        close(a.mean()-rad, float(row['lower']))
        close(a.mean()+rad, float(row['upper']))
        assert int(row['passed']) == (a.mean()-rad > float(row['target']))
    for row in careers:
        if row['method'] == 'never':
            close(float(row['ever']), 0)
            close(float(row['gap']), 1.6)
        if row['method'] == 'exact':
            close(float(row['regret']), 0.)
            close(float(row['repeat_q']), 1.)
        assert float(row['regret']) >= -1e-12


if __name__ == '__main__':
    verify_receipts()
    verify_votes()
    one_path()
    check_tables(Path(sys.argv[1] if len(sys.argv) > 1 else 'tables'))
    print('verified offers, rights, three full neural trajectories and panel summaries')
