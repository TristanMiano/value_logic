"""Fresh primary width transfer. Data shared only for paired comparisons."""
from pathlib import Path
import numpy as np
import sys
from games import generate, keys
from prizes import basis, targets, schedules, beneficiaries


def create(work, n, k):
    plan = {'a': (32768, 4, 0, 0), 'b': (32768, 4, 0, 0),
            'fit': (256, 12, 0, 0), 'test': (6144, 12, 0, 0)}
    # Draw B without exclusions against A. Enforce joint exclusions on testing.
    path = generate(work, n, k, 'paired', plan={'a': plan['a']}, seedbase=889264)
    second = generate(work, n, k, 'twin', plan={'b': plan['b']}, seedbase=470113)
    price = schedules(n, k, 12, trial=6593)
    data = {}
    seen = set()
    for p, v in [(path, 'a'), (second, 'b')]:
        with np.load(p/(v+'.npz')) as ds:
            x, y, z, t = [ds[i] for i in 'xyzt']
            seen.update(keys(x).tolist())
            seen.update(keys(y).tolist())
            data['y'+v] = y
            data['b'+v] = basis(x, y, z, t)
            if v == 'a':
                units = beneficiaries(z[:4096], t[:4096], price)
    size = plan['fit'][0]+plan['test'][0]
    g = generate(work, n, k, 'paired', plan={'probe': (size+128, 12, 0, 0)}, seedbase=93125)
    with np.load(g/'probe.npz') as ds:
        x, y, z, t = [ds[i] for i in 'xyzt']
        ix = np.column_stack([keys(x), keys(y).reshape(-1, 2)])
        keep = np.nonzero(~np.isin(ix, list(seen)).any(1))[0][:size]
        assert len(keep) == size
        data.update(y=y[keep], x=x[keep], a=ds['a'][keep],
                    b=basis(x[keep], y[keep], z[keep], t[keep]),
                    price=targets(z[keep], t[keep], price, units), dropped=keep[-1]+1-size)
    np.savez(path/'sample.npz', **data)


if __name__ == '__main__':
    work, *jobs = sys.argv[1:]
    for job in jobs:
        n, k = divmod(int(job), 1000)
        create(work, n, k)
