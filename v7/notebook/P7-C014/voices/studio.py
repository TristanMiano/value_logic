"""P7-C014 • Codex (GPT-6). Private sales and authority. Usage: studio.py OUTDIR"""
from pathlib import Path
import csv
import itertools
import sys

import numpy as np
from scipy.stats import t as student

J = 1536
SOUNDS = 12
PAIRS = np.array(list(itertools.combinations(range(SOUNDS), 2)))
RAW, STAY = -1, -2


def features(z):
    return np.column_stack((z, z[:, PAIRS[:, 0]] * z[:, PAIRS[:, 1]]))


def records(k):
    r = np.random.default_rng([714611, k])
    h = SOUNDS + r.integers(len(PAIRS))
    strength = r.uniform(.25, .75)
    streams = []
    for side in (1, -1):
        m = side * r.uniform(-1.5, 1.5, 512)
        z = 2 * r.integers(0, 2, (512, SOUNDS)) - 1
        streams.append((m, features(z).astype(float), r.uniform(-1., 1., 512)))
    return h, strength, streams


def choose(m, f, s, price, expand):
    # All sign fields have second moment 1 on both jobs. For either scope
    # the optimized gain is strictly increasing in absolute sample moment.
    error = m - s
    cross = error @ f / len(m)
    j = int(np.argmax(abs(cross)))
    options = [(j, cross[j], 1., 1.)]
    if expand:
        options.append((RAW, error @ s / len(m), s @ s / len(m), .75))
    best = (0., 0, STAY, 0.)
    for bind in (0, 1):
        for index, t, v, clean in options:
            a = v + .5 + bind * clean
            b = min(0. if index == RAW else .70, max(-.70, t / a))
            gain = (2 * b * t - a * b**2) / 16 - (1 - bind) * price
            if gain > best[0]:
                best = (gain, bind, index, b)
    return best


def arm(tag, u):
    # first and second private producers on the same accounting law
    h, strength, streams = u
    short = tag in ('short', 'null16')
    amp = 1. if tag == 'louder' else .70
    expand = tag in ('expanded', 'louder')
    theta = dict(weak=.42, strong=.74, null16=0., null512=0.).get(tag, strength)
    price = dict(free=0., costly=.020).get(tag, .006)
    n = 16 if short else 512
    for k, (m, f, noise) in enumerate(streams):
        direction = -1 if k == 1 and tag == 'reverse' else 1
        bias = direction * theta
        s = m - bias * f[:, h] + amp * noise
        yield (m[:n], f[:n], s[:n], price, expand), (h, bias, amp, direction)


def measure(args, world):
    m, f, s, price, expand = args
    h, bias, amp, direction = world
    gain, bind, index, b = choose(*args)
    raw = index == RAW
    corrected = index >= 0
    hit = index == h
    # Population improvement is evaluated under the actual environment.
    residual = bias**2 + amp**2 / 3
    t = -residual if raw else bias * hit
    v = .75 + residual if raw else 1.
    w = .75 if raw else 1.
    actual = (2 * b * t - (v + .5 + bind * w) * b**2) / 16
    actual -= price * (index != STAY and not bind)
    clean = b if bind and corrected else 0.
    premium = 2 * clean * direction * hit
    protect = clean**2 / 16
    anysign = 2 * abs(clean) > .20 and protect > .0006
    approved = premium > .20 and protect > .0006
    won = approved and actual > 0.
    # An informed, unconstrained work-only licensee using the noisy receipt
    # can achieve mean posterior variance amp**2/3 - amp**3/9.
    oracle = (bias**2 + amp**3 / 9) / 16 - price
    return dict(bind=bind, split=int(not bind and index != STAY), raw=int(raw),
                hit=int(hit), anysign=int(anysign), approved=int(approved),
                win=int(won), beats_oracle=int(won and actual > oracle),
                premium=premium, protect=protect, estimated=gain, gain=actual)


TAGS = ('main', 'short', 'costly', 'reverse', 'weak', 'strong',
        'expanded', 'louder', 'null16', 'null512', 'free')


def evaluate(k):
    u = records(k)
    d = {}
    for tag in TAGS:
        left, right = [measure(*case) for case in arm(tag, u)]
        d[tag] = dict(**left, both=left['win'] * right['win'],
                      both_oracle=left['beats_oracle'] * right['beats_oracle'])
    assert d['free']['bind'] == 0 and d['free']['both'] == 0
    return d


def tests(x):
    def v(tag, field='both'):
        return np.array([d[tag][field] for d in x], dtype=float)
    return {
        'both': (.49, v('main')),
        'records': (.25, v('main') - v('short')),
        'net': (.003, v('main', 'gain')),
        'price': (.19, v('costly') - v('main')),
        'opposed': (.48, v('reverse')),
        'relinquish': (.90, v('weak', 'win') - v('strong', 'win')),
        'benefit': (.008, v('strong', 'gain') - v('weak', 'gain')),
        'expand': (.38, v('expanded')),
        'noise': (.30, v('expanded') - v('louder')),
        'mistake': (.24, v('null16', 'anysign') - v('null512', 'anysign')),
        'cost': (.0008, -v('null16', 'gain')),
    }


def write(path, head, rows):
    with path.open('w', encoding='utf-8', newline='') as out:
        w = csv.writer(out, lineterminator='\n')
        w.writerow(head)
        for row in rows:
            w.writerow([f'{q:.10g}' if isinstance(q, (np.floating, float)) else q
                        for q in row])


def run(dest):
    dest.mkdir(exist_ok=True, parents=True)
    data = [evaluate(k) for k in range(J)]
    t = tests(data)
    crit = student.isf(.025 / len(t), J - 1)
    keys = list(data[0]['main'])
    write(dest / 'means.csv', ['arm'] + keys,
          [[tag] + [np.mean([d[tag][k] for d in data]) for k in keys] for tag in TAGS])
    write(dest / 'units.csv', ['world', *t],
          [[i] + [x[i] for _, x in t.values()] for i in range(J)])
    rows = []
    for name, (margin, x) in t.items():
        mean = x.mean()
        span = crit * x.std(ddof=1) / np.sqrt(J)
        lower, upper = mean - span, mean + span
        if np.all(x == 1.):
            lower = 2 * (.025 / len(t))**(1 / J) - 1
        rows.append([name, margin, mean, lower, upper, int(lower > margin)])
    write(dest / 'tests.csv', 'name margin mean lower upper pass'.split(), rows)


if __name__ == '__main__':
    run(Path(sys.argv[1]))
