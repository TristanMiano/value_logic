"""Independent finite sums, example interventions and reported test arithmetic."""
import csv
from math import comb, fsum
from statistics import mean, stdev

from scipy.stats import t as student
from scipy.optimize import minimize_scalar

from strategic import RATE2
from strategic import (P, N, EARLY, FEE, ROOT, RATE, GRID, choices, bounds, profile, capacity)


def direct(r, c, x):
    def prob(n, k):
        return comb(n, k) * (r * x) ** k * (1 - r * x) ** (n - k)
    common = RATE / (r * N) * fsum(min(c, k) * prob(N, k) for k in range(N + 1))
    solo = RATE / P * fsum(min(1, c / (k + 1)) * prob(N - 1, k) for k in range(N))
    margin = RATE * fsum(prob(N - 1, k) for k in range(c))
    return common - P * x * x / 2, solo, margin - P * x


def compare(r, c):
    for j in range(0, 10001, 200):
        x = GRID[j]
        u, f, m = direct(r, c, x)
        a, b, y, z = capacity(r, c, x)
        assert max(abs(z-u), abs(y-P*x-m), abs(b-f), abs(a-P*x*f)) < 1e-12
        for d in (.05, .14):
            w, q, t, gain, old, pledge, option = choices(r, c, d)[j]
            _, v, _ = direct(r, c, t)
            keep = EARLY*u + (1-EARLY)*P*(x*v-x*x/2)
            edit = EARLY*u + (1-EARLY)*P*v*v/2 - RATE2*d*d
            assert abs(old-u) < 1e-12
            assert abs(max(keep, edit) - w) < 1e-12
            assert abs(w-keep-gain) < 1e-12
            assert abs(q*v+(1-q)*x-t) < 1e-12
            assert abs(option-max(old, pledge)) < 1e-12


def role(x):
    difference = []
    paying = []
    for c in (2, 10):
        lo, hi = [choices(.16, c, d)[round(1e4*x)] for d in (.05, .14)]
        difference.append(hi[0]-lo[0])
        paying.extend([lo[1], hi[1]])
        assert hi[6] <= lo[6]
    print('role', x, 'change by district', *difference, 'mean', mean(difference))
    return paying, difference


def examples():
    # Counterfactual records. Continuous responses. No new worlds.
    r, c = .16, 4
    s = bounds(r, c, .05)[0]
    for x in (.64, s):
        for signal in (.64, s):
            u = direct(r, c, x)[0]
            v = direct(r, c, signal)[1]
            pay = RATE2*(x-v)**2 > FEE
            choice = v if pay else x
            value = EARLY*u + (1-EARLY)*direct(r, c, choice)[0] - FEE*pay
            print('start', x, 'record', signal, 'choice', choice, 'income', value)
    # A stationary calculation for the missed adviser forecast, restricted to
    # the active revision region near the observed starting price.
    def active(x):
        u, v, _ = profile(.32, 4, x)
        assert RATE2*(x-v)**2 > FEE
        return EARLY*u+(1-EARLY)*profile(.32, 4, v)[0]-FEE
    peak = minimize_scalar(lambda x: -active(x), bounds=(.42, .58), method='bounded')
    print('advice', peak.x, profile(.32, 4, peak.x)[1])
    p, (low, high) = role(.5854)
    assert p == [1, 1, 1, 0]
    print('required chance of large district', (.0002-low)/(high-low))
    p, differences = role(.2874)
    assert p == [0, 0, 1, 1] and mean(differences) < -.0002
    p, differences = role(.26)
    assert p == [1, 0, 1, 1] and mean(differences) > .0002


def tables(prefix):
    def load(name):
        with (ROOT / 'tables' / (prefix+name+'.csv')).open(encoding='utf8') as f:
            return list(csv.DictReader(f))
    tests, units = load('tests'), load('units')
    n = len(units)
    assert n == len({u.get('key', u.get('seed')) for u in units})
    lim = student.ppf(1-.025/len(tests), n-1)
    for row in tests:
        assert int(row['n']) == n
        v = [float(u[row['test']]) for u in units]
        avg, half = mean(v), stdev(v) * lim / n**.5
        for key, number in [('mean', avg), ('low', avg-half), ('high', avg+half)]:
            assert abs(float(row[key])-number) < 1e-9  # units stored at 10 significant figures
        sign = 1 if row['direction'] == '>' else -1
        assert int(row['hit']) == int(sign * (avg-float(row['target'])) > half)
    print(n, 'worlds', sum(int(x['hit']) for x in tests), '/', len(tests))


if __name__ == '__main__':
    for rate in (.16, .32):
        for slots in (2, 4, 6, 10):
            compare(rate, slots)
    examples()
    for label in ('', 'strategic_', 'switch_'):
        tables(label)
