"""Independent calculations for the frozen data and model, CPU NumPy."""
import csv
from pathlib import Path

import numpy as np
from scipy.stats import t as student

from studio import RAW, STAY, TAGS, arm, choose, evaluate, features, measure, records


def optimum(args):
    # Optimize the actual trial error plus installation costs by interpolation.
    # Evaluate all 78 signs and both authorities. Do not pick a feature first.
    m, f, s, price, expand = args
    clean = np.ones(f.shape[1])
    if expand:
        f = np.column_stack([f, s])
        clean = np.r_[clean, .75]
    cases = [(0., 0, STAY, 0.)]
    for scope in (0, 1):
        def score(b):
            base = (m - s)[:, None]
            work = np.mean(base**2 - (base - b * f)**2, axis=0)
            return (work - scope * clean * b**2) / 16 - b**2 / 32 - price * (1 - scope)

        l, c, r = score(-.70), score(0.), score(.70)
        b = (.35 * (l - r) / (l + r - 2 * c)).clip(-.70, .70)
        if expand:
            b[-1] = min(b[-1], 0.)
        benefit = score(b)
        i = int(np.argmax(benefit))
        cases.append((benefit[i], scope, RAW if i == 78 else i, b[i]))
    return max(cases, key=lambda x: x[0])


def regret(x, y):
    # Decide on the price interval between the two cutoffs. Integrate
    # realized payoff there at the midpoint, exactly for a linear payoff.
    assert np.max(abs(x)) <= 4 and np.max(abs(y)) <= 4
    mid = (x + y) / 2
    return np.mean(np.abs(x - mid) * np.abs(y - x) / 8)


def check(args, world, grid):
    got = measure(args, world)
    est, bind, field, b = optimum(args)
    np.testing.assert_allclose(choose(*args), [est, bind, field, b], atol=2e-12)
    price = args[3]
    h, bias, amp, side = world
    # All sound configurations, crossed with two exact quadrature nodes
    # each for earnings and noise (sufficient for degree two).
    m = np.array([-1., 1.])[None, :, None] * 1.5 / np.sqrt(3.)
    xi = np.array([-1., 1.])[None, None, :] * amp / np.sqrt(3.)
    g = grid[:, h, None, None]
    s = m - bias * g + xi
    z = grid[:, max(0, field), None, None]
    work = s + b * (s if field == RAW else z)
    current = np.broadcast_to(m + b * bind * (m if field == RAW else z),
                              (len(grid), 2, 1))
    actual = regret(m, s) - regret(m, work) - regret(m, current)
    actual -= b**2 / 32 + price * (1 - bind) * (field != STAY)
    np.testing.assert_allclose(got['gain'], actual, atol=2e-13)
    # Every matched comparison at fixed m. Erase only a sound adjustment.
    positive = (side * g).ravel() > 0
    guaranteed = (current[positive].min(axis=0) - current[~positive].max(axis=0)).min()
    protected = regret(current, m if field >= 0 else current)
    np.testing.assert_allclose(got['protect'], protected, atol=2e-13)
    assert (guaranteed > .20 and protected > .0006) == got['approved']
    assert regret(current, current) == 0.


def check_files():
    root = Path(__file__).resolve().parent
    units = np.genfromtxt(root / 'units.csv', delimiter=',', names=True)
    with (root / 'tests.csv').open(encoding='utf8') as src:
        rows = list(csv.DictReader(src))
    assert len(units) == 1536 and len(rows) == 11
    crit = student.ppf(1 - .025 / 11, len(units) - 1)
    for row in rows:
        x = units[row['name']]
        mu = x.mean()
        margin = x.std(ddof=1) * crit / np.sqrt(len(x))
        low = mu - margin if not np.all(x == 1.) else 2 * (.025 / 11)**(1 / len(x)) - 1
        np.testing.assert_allclose([float(row[h]) for h in ('mean', 'lower', 'upper')],
                                   [mu, low, mu + margin], rtol=0., atol=2e-9)
        assert int(row['pass']) == (low > float(row['margin']))
    fields = [evaluate(i) for i in range(len(units))]
    with (root / 'means.csv').open(encoding='utf8') as src:
        for row in csv.DictReader(src):
            tag = row.pop('arm')
            for key, value in row.items():
                x = [d[tag][key] for d in fields]
                assert abs(float(value) - np.mean(x)) < 2e-9
    print("Replayed means and checked 11 test intervals on 1536 worlds")


def check_renewals():
    import appeal

    root = Path(__file__).resolve().parent
    units = np.genfromtxt(root / 'votes.csv', delimiter=',', names=True)
    assert np.array_equal(units['world'], np.arange(100000, 101024))
    grid = np.arange(-70, 71) / 100.
    for ix in range(1024):
        k = 100000 + ix
        outcomes = appeal.run(k)
        ct, free, coarse, high = [outcomes[v] for v in appeal.CASES]
        assert not high['kept']
        assert ct['score'] + 1e-13 >= coarse['score']
        contrasts = (ct['both'], free['both'] - ct['both'], ct['capped'],
                     coarse['both'] - ct['both'], ct['gain'] - coarse['gain'])
        np.testing.assert_allclose(tuple(units[ix])[1:], contrasts, atol=1e-11)
        if ix >= 32:
            continue
        # Enumerate all 78 authorized features at every signed grid value.
        for args, world in arm('main', records(k)):
            m, f, s, fee, _ = args
            u = (2 * ((m - s) @ f / len(s))[:, None] * grid - 1.5 * grid**2) / 16
            veto = grid**2 / 16 > .0006
            benefit = np.maximum(u - fee, u - veto * (.0006 + grid**2 / 16))
            result = appeal.vote(args, world, 'grid')
            assert abs(benefit.max() - result['score']) < 1e-12
    with (root / 'boundaries.csv').open(encoding='utf8') as src:
        for row in csv.DictReader(src):
            x = units[row['name']]
            d = student.ppf(.995, len(x) - 1) * x.std(ddof=1) / np.sqrt(len(x))
            np.testing.assert_allclose([float(row[t]) for t in ('mean', 'lower', 'upper')],
                                       [x.mean(), x.mean() - d, x.mean() + d], atol=1e-9)
    print("Checked 1024 renewal worlds, 5 intervals and 64 full grid searches")


if __name__ == '__main__':
    z = 2 * ((np.arange(4096)[:, None] >> np.arange(12)) & 1) - 1
    grid = features(z)
    assert np.array_equal(grid.T @ grid, np.eye(78) * 4096)
    count = 0
    for k in range(32):
        for tag in TAGS:
            for args, world in arm(tag, records(k)):
                check(args, world, grid)
                count += 1
    print("Interpolated and integrated", count, "paired office configurations")
    check_files()
    check_renewals()
