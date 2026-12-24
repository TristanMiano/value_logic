"""C014. Same concert offered to both, after learning on separate streams.
From this directory run python -B join.py OUT.csv. Retrospective, Codex (GPT-6).
"""
from pathlib import Path
from sys import argv

import numpy as np
import studio as s


def chosen(tag, u):
    cases = [s.measure(*c) for c in s.arm(tag, u)]
    # Reuse only arms verified to find the hidden pair in every world.
    assert all(c['hit'] for c in cases)
    a, b = [c['premium']/2 for c in cases]
    if tag == 'reverse':
        b = -b
    return a, b, int(all(c['win'] for c in cases))


def calc(data, label):
    a, b, ok = data.T
    both = (a > .1) & (b > .1)
    gap = 1.5 + (a-b)**2/6
    loss = (3+(a-b)**2)/32
    free = abs(a+b)/3
    rho = (a*b-.75)/np.sqrt((.75+a*a)*(.75+b*b))
    return [label, len(data), int(ok.sum()), int(both.sum()), int((gap>1.5).sum()),
            free.mean(), gap.mean(), (gap/8).mean(), loss.mean(), rho.mean(),
            (2*np.minimum(a,b)).mean()]


def run(dest):
    tags = ['main','costly','reverse','free','weak','strong']
    values = np.array([[chosen(tag, u) for tag in tags]
                       for u in map(s.records, range(s.J))])
    assert np.array_equal(values[:, 0, 2],
                          np.genfromtxt('units.csv', names=True, delimiter=',')['both'])
    rows = []
    for j, tag in enumerate(tags):
        v = values[:, j]
        rows.append(calc(v, tag))
        if tag == 'main':
            rows.append(calc(v[v[:, 2]==1], 'main_pass'))
    # Independent piecewise-linear integration over m at illustrative prices.
    for a, b, _ in values[::100].reshape(-1, 3):
        for h in (-1, 1):
            for cost in (0., -.03, .14):
                x = sorted([-1.5, 1.5, cost-a*h, b*h-cost])
                assert abs((x[2]-x[1])/3-abs((a+b)*h-2*cost)/3)<1.e-12
            t = np.linspace(-1.5, 1.5, 4097)
            raw = 2*t+(a-b)*h
            assert abs(np.trapezoid(abs(raw), t)/3-(1.5+(a-b)**2/6)) < 2.e-7
            assert abs(np.trapezoid(raw**2, t)/3-(3+(a-b)**2)) < 5.e-7
    s.write(dest, 'arm n passes bothpay larger free gap differ cost correlation common'.split(), rows)


if __name__ == '__main__':
    run(Path(argv[1]))
