"""Primary, paired and held-out prices by independently trained school."""
from pathlib import Path
import sys
import numpy as np
import pandas as pd
from market import branch


def compare(filename):
    data = pd.read_csv(filename)
    data['before'] = .5 * (data.price_low + data.price_high)
    data['small'] = data[['p0', 'p1']].min(axis=1)
    assert not data.duplicated(['name','L','error','school']).any()
    print("design L e target gap se gap>.15 p0>p1 stable low regret before>.02 low>.02 both")
    for (name, L, e), d in data.groupby(['name', 'L', 'error'], sort=False):
        h, q = branch(L, e)
        target = h - q if name == 'flip' else 0.
        print(f"{name:8s} {L:.2f} {e:.2f} {target:.4f} {d.gap.mean():.4f} {d.gap.sem():.4f}",
              (d.gap > .15).sum(), (d.p0 > d.p1).sum(), d.stable.sum(),
              f"{d.small.mean():.4f} {d.regret.mean():.6f}",
              (d.before > .02).sum(), (d.price_low > .02).sum(),
              ((d.price_low > .02) & (d.reset > .02)).sum())
    for L in [.94, 1.42]:
        piv = data[(data.L == L) & (data.name == 'flip')].pivot(index='school',
                                                               columns='error', values='gap')
        for e in [0, .10, .25]:
            diff = piv[.05] - piv[e]
            print(L, e, 'paired mean gap difference, se:', diff.mean(), diff.sem())


if __name__ == '__main__':
    compare(Path(sys.argv[1]))
