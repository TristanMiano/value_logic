"""P7-C014 • Codex (GPT-6). A founder who anticipates a real retention vote."""
from pathlib import Path
import sys

import numpy as np
from scipy.stats import t as student

from studio import arm, records, write

SIZE = 1024
CASES = ('standard', 'free', 'grid', 'high')


def grant(x, cost, grid):
    # Office bearing the authority may be required to restore the founder.
    # Evaluate the endpoints of each region and its interior critical point.
    limit = np.sqrt(16 * cost)
    if grid:
        options = np.arange(71) * .01
    else:
        options = np.array([0., limit, .70, min(x / 1.5, .70), min(x / 2.5, .70)])
    # Avoid a floating comparison of the square of an exact threshold.
    prices = np.column_stack([options, options, options])
    restore = options <= limit
    score = (2 * x * prices - 1.5 * prices**2) / 16
    score[:, 1] -= .006
    score[:, 2] -= cost + options**2 / 16
    score[~restore, 0] = -np.inf
    score[restore, 2] = -np.inf
    mode, i = divmod(int(score.T.argmax()), len(options))
    return mode, options[i], score[i, mode]


def vote(args, world, tag):
    m, matrix, s, license_price, _ = args
    t = (m - s) @ matrix / len(m)
    j = int(np.argmax(abs(t)))
    x = abs(t[j])
    cost = {'high': .001, 'free': 0.}.get(tag, .0006)
    grid = tag == 'grid'
    mode, b, score = grant(x, cost, grid)
    veto = mode == 2
    if not grid:
        low = (2.5 + np.sqrt(5)) * np.sqrt(16 * cost)
        high = np.sqrt(60 * (license_price - cost))
        assert veto == (low < x < high)
    else:
        # Verify the predicted cutoff for automatic reset with coarse settings.
        assert veto == (mode != 1 and b > .09)
    h, theta, _, side = world
    aligned = float(j == h and side * t[j] > 0.)
    paid = cost * veto + license_price * (mode == 1)
    benefit = (2 * b * abs(theta) * (j == h) * np.sign(t[j]) -
               (1.5 + veto) * b**2) / 16 - paid
    edge = np.floor(100 * np.sqrt(16 * cost)) * .01 if grid else np.sqrt(16 * cost)
    capped = mode == 0 and b == edge and x / 1.5 > edge
    return dict(kept=int(veto), split=int(mode == 1), capped=int(capped), gain=benefit,
                score=score, passed=int(veto and aligned and 2 * b > .20 and benefit > 0.))


def run(k):
    people = list(arm('main', records(k)))
    result = {}
    for tag in CASES:
        a, b = [vote(*p, tag) for p in people]
        result[tag] = dict(**a, both=a['passed'] * b['passed'])
    return result


def summarize(dest):
    dest.mkdir(exist_ok=True, parents=True)
    rows = [run(i) for i in range(100000, 100000 + SIZE)]
    def col(tag, key='both'):
        return np.array([d[tag][key] for d in rows])
    fields = list(rows[0]['standard'])
    write(dest / 'appeal.csv', ['arm', *fields],
          [[tag] + [col(tag, f).mean() for f in fields] for tag in CASES])
    data = {
        'both': (col('standard'), .09, .27),
        'cost': (col('free') - col('standard'), .35, np.inf),
        'cap': (col('standard', 'capped'), .32, np.inf),
        'grid': (col('grid') - col('standard'), .025, np.inf),
        'cost_grid': (col('standard', 'gain') - col('grid', 'gain'), .00004, np.inf)}
    write(dest / 'votes.csv', ['world', *data],
          [[100000 + i] + [v[0][i] for v in data.values()] for i in range(SIZE)])
    crit = student.isf(.025 / len(data), SIZE - 1)
    tests = []
    for name, (x, low, high) in data.items():
        mu = x.mean()
        margin = crit * x.std(ddof=1) / np.sqrt(SIZE)
        tests.append([name, mu, mu - margin, mu + margin,
                      int(mu - margin > low and mu + margin < high)])
    write(dest / 'boundaries.csv', ['name', 'mean', 'lower', 'upper', 'pass'], tests)


if __name__ == '__main__':
    summarize(Path(sys.argv[1]))
