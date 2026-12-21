"""P7-C008. Apply the active-exam criterion and bound class sizes for a measured gap."""
import itertools
import sys
from pathlib import Path

import numpy as np

from charter_school import PLUS, PAID, group, laws
from evidence import table


def scores(m, v):
    use = np.ones(m.shape[1], bool)
    diff = m[:, None] - m[None]
    pay = v[:, None] - v[None]
    comparable = (diff >= 0).all(-1)
    result = dict(order=int(comparable.sum())-len(v), ignored=0,
                  reversal=int(np.any(comparable & (pay < 0))))
    while True:
        pairs = (diff[..., use] >= 0).all(-1)
        if np.any(pairs & (pay < 0)):
            return dict(**result, exact=0)
        remove = use & (diff[pairs & (pay == 0)] > 0).any(0)
        if not remove.any():
            return dict(**result, exact=1)
        use[remove] = False
        result['ignored'] = int((~use).sum())


def brute():
    rng = np.random.default_rng(80820)
    for _ in range(500):
        x = rng.integers(1, 5, (5, 4))
        v = rng.integers(1, 4, 5)
        g = scores(x, v)
        counts = []
        for use in itertools.product([True, False], repeat=4):
            diff = x[:, None, use]-x[None, :, use]
            c = (diff >= 0).all(-1)
            dv = v[:, None]-v[None]
            if np.all(dv[c] >= 0) and not np.any(diff[c & (dv == 0)]):
                counts.append(sum(use))
        assert bool(g['exact']) == bool(counts)
        if counts:
            assert g['ignored'] == 4-max(counts)


def inspect(offers):
    # The all-zero clients (if any) have success .5 by stipulation.
    a = np.asarray(offers, float)
    assert np.max(np.abs(a)) < 1
    u = np.sqrt(laws(a))
    b = np.max(u[PLUS] @ u[~PLUS].T)
    assert 0 < b < 1.
    return dict(**scores(a, PLUS.astype(float)),
                affinity=b, **{'need_' + str(level): int(np.ceil(
                    np.log1p(-(level/100)**2) / (2*np.log(b)))) for level in (2, 10, 50)})


def main(path, first, last):
    brute()
    rows = []
    for k in range(first, last):
        with np.load(path/'scratch'/f'school{k}.npz') as z:
            g = z['service'].astype(float)[:, 0, :, :32].mean((0, 1))
        h = group(g)
        for key, m in [('four', h[:, PAID]), ('eight', h), ('named', g)]:
            rows.append(dict(trial=k, exam=key, **inspect(m)))
    table(path, 'faculty_scope', rows)


if __name__ == '__main__':
    a, b, c = sys.argv[1:]
    main(Path(a), int(b), int(c))
