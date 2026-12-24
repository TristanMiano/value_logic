"""Independent dynamic and empirical checks for file.py. python -B check.py TABLES"""
import csv
from pathlib import Path
import sys
import numpy as np
from scipy.stats import t
import file as src


def close(x, y):
    assert np.allclose(x, y, rtol=2e-10, atol=2e-10), (x, y)


def read(path):
    with path.open(encoding='utf8') as f:
        return list(csv.DictReader(f))


def prices():
    # Direct comparison of changing by u now with leaving today's standard alone.
    # Evaluate all later delivery losses, including those after the last job.
    for i, (arm, k) in enumerate(src.ARMS):
        g = np.random.default_rng([141426, 0, i])
        y, z = src.cohort(g, arm, k)
        assert max(abs(y.ravel())) <= 2.
        expected = y*.018*np.minimum(1., y**2)
        for n in src.STEPS:
            # z is the true expected optimum against those successors, even if reports are wrong.
            direct = np.zeros_like(z[n])
            for h in range(1, n+1):
                active = .90**h
                direct += active*active*(1/3-19*expected[n-h])
            direct += .81**(n+1)*src.LATE/3
            close(direct/(20*.018), z[n])
        for n in [1, 9, 99]:
            off = np.zeros_like(z[n])
            u = .012
            delta = -2*u**2
            for h in range(1, n+2):
                active = .90**h * (src.LATE if h == n+1 else 1.)
                work = off - active/3
                if h <= n:
                    off += active*expected[n-h]
                delta = delta - .90**h * (2*u**2+2*u*(work+off))
            delta -= (2*u*u+4*u*off) * .9**(n+2)/.1
            close(delta, 2*u*.018*20*z[n]-20*u*u)
        if arm == 'full':
            close(y, z)
            close(y[-1, :, 0], [.7909024010360615, 1.0099358280508992])
    print('direct payment and continuation checks passed')


def verify(root):
    rows = read(root/'calendar.csv')
    assert len(rows) == 108
    table = {(r['method'], int(r['remaining']), float(r['chance'])): r for r in rows}
    lookup = {}
    for name, n, q in table:
        if q != .05:
            continue
        left, right = table[name, n, .05], table[name, n, .50]
        lookup.setdefault(name, {})[n] = {k: np.array([float(left[k]), float(right[k])])
                                           for k in ('buy', 'fixed', 'loss', 'private') if left[k]}
    pairs = read(root/'pairs.csv')
    checks = read(root/'checks.csv')
    assert len(pairs) == 1024 and len(checks) == 12
    for (name, a, lo, hi), obs in zip(src.contrasts(lookup), checks, strict=True):
        assert name == obs['test']
        v = np.array([float(p[name]) for p in pairs])
        d = t.ppf(1-.025/12, 1023)*v.std(ddof=1)/32
        close(v.mean(), a)
        close([a, a-d, a+d], [float(obs[k]) for k in ('mean', 'lower', 'upper')])
        assert int(obs['passed']) == ((lo is None or a-d > lo) and (hi is None or a+d < hi))
    print('independent pairs, all means and test criteria verified')


if __name__ == '__main__':
    prices()
    verify(Path(sys.argv[1] if len(sys.argv) > 1 else 'tables'))
