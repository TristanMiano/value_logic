"""Draw separate training populations, leaving evaluation common to paired runs."""
import sys
from pathlib import Path
import numpy as np
from games import generate, keys
from prizes import basis


def ensure(work, suite, n, k, pilot=False):
    plan = {'teach': (16384 if pilot else 32768, 4, 0, 0)}
    dest = generate(work, n, k, suite, plan=plan, seedbase=491082)
    with np.load(dest/'teach.npz') as ds:
        x, y, z, t = [ds[i] for i in 'xyzt']
        b = basis(x, y, z, t)
        key = np.concatenate([keys(x), keys(y)])
    np.savez(dest/'rep.npz', y=y, b=b, key=key)


def retained(panel, key):
    ix = np.column_stack((keys(panel.x), keys(panel.y).reshape(-1, 2)))
    keep = ~np.isin(ix, key).any(axis=1)
    a, b = panel.nfit, panel.id
    tr = np.nonzero(keep[:a])[0]
    mapset = a+np.nonzero(keep[a:b])[0]
    test = b+np.nonzero(keep[b:])[0]
    assert len(tr) >= 256 and len(mapset) >= 768 and len(test) >= 2048
    return tr[:256], mapset[:768], test[:2048], int((~keep).sum())


if __name__ == '__main__':
    work, suite, *jobs = sys.argv[1:]
    for job in jobs:
        n, k = divmod(int(job), 1000)
        ensure(work, suite, n, k, suite == 'psecond')
