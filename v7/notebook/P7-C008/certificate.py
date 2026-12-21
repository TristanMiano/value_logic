"""P7-C008. Exact check of service rank and NumPy replay of selected saved fits."""
from itertools import combinations_with_replacement
from pathlib import Path
import sys

import numpy as np

from evidence import table
from recount import xys, u, signs

BOUNDARIES = (0, 8, 24, 40, 48, 56, 64, 72, 80)


def rank(teacher):
    # Treat the stored float32 client marks as rational numbers. Reduce the
    # integer sums modulo a prime after multiplying by the common denominator.
    # All divisors here are powers of two. A nonzero minor proves nonvanishing
    # over Q even if the matrix is severely ill-conditioned.
    p = 1000003
    assert all(p % k for k in range(2, 1001))
    c = np.empty((32, 8), np.int64)
    for j, (a, b) in enumerate(zip(BOUNDARIES, BOUNDARIES[1:])):
        def exact(x):
            num, d = float(x).as_integer_ratio()
            return (num * pow(d, -1, p)) % p
        for i in range(32):
            terms = teacher[:, 0, :, i, a:b].ravel()
            c[i, j] = sum(map(exact, terms)) * pow(len(terms), -1, p) % p
    c = np.c_[np.ones(32, np.int64), c]
    # Linear combinations of output columns give the products of gain coordinates.
    t = np.stack([c[:, j]*c[:, k] % p
                  for j, k in combinations_with_replacement(range(9), 2)], -1)
    r = 0
    for j in range(t.shape[1]):
        ii = np.flatnonzero(t[r:, j])
        if not len(ii):
            continue
        t[[r, ii[0]+r]] = t[[ii[0]+r, r]]
        t[r] = t[r]*pow(int(t[r, j]), -1, p) % p
        t[r+1:] = (t[r+1:] - t[r+1:, j:j+1]*t[r]) % p
        r += 1
        if r == 32:
            return r
    return r


def layers(x, j, directory, net, fit, sign):
    with np.load(directory/('ab'[fit]+'.npz')) as z:
        a = z['f'][:, :, -41:].astype(float)
    x = (x-a.mean((0, 1))) / a.std((0, 1)).clip(min=.1)
    x = np.concatenate([x, np.full_like(x[..., :1], 0 if j >= 40 else sign*8.)], -1)
    h = []
    with np.load(net) as data:
        for k in range(4):
            x = x @ data[f'p{k}'][j].astype(float)+data[f'p{k+4}'][j]
            if k < 3:
                x = np.maximum(x, .85*x)/np.sqrt(1+.85**2)
                h.append(x)
    y = x[..., int(j >= 40 and sign == -1)]
    return h, np.sign(y[2048:, 0]-y[2048:, 1])


def replay(src, out, trial, j, batch):
    x, y = xys(src, 18, trial, 'study')
    folder = src / 'boards' / '18' / str(trial)
    errors = {k: [] for k in ('decision', 'board', 'move', 'gain', 'agree')}
    for i, sign in enumerate([1, -1]):
        results = []
        for fit in [0, 1]:
            h, z = layers(x, j, folder, out/'scratch'/f'net{trial}_{fit}.npz', fit, sign)
            results.append(h)
            errors['decision'].append(np.mean(batch['observed'][i, fit, j] != z))
        for layer in range(3):
            a, b = [z[layer] for z in results]
            p, q = [signs(m, y, slice(256), slice(2048, None)) for m in (a, b)]
            verify = batch['audit'][i, layer, j]
            for k, typ in enumerate(('board', 'move')):
                c, d = [m[2048:, 0] - k*m[2048:, 1] for m in (a, b)]
                errors[typ].append(abs(np.sum(u(c) * u(d))-verify[k]))
            errors['agree'].append(abs((.5+.5*p*q).mean()-verify[2]))
            for f, choice in enumerate((p, q)):
                gain = (choice*y[2048:]).sum(0) / abs(y[2048:]).sum(0).clip(min=1.e-8)
                errors['gain'].append(abs(batch['marks'][i, layer, f, j]-gain).max())
    return dict(trial=trial, school=j, **{k: max(v) for k, v in errors.items()})


def main(src, out, first, last):
    rows, dims = [], []
    for trial in range(first, last):
        with np.load(out/'scratch'/f'school{trial}.npz') as batch:
            dims.append(dict(trial=trial, certified=rank(batch['service'])))
            if trial % 10 == 0:
                j = (0, 9, 16, 17, 20, 25, 33, 41)[(trial//10) % 8]
                rows.append(replay(src, out, trial, j, dict(batch)))
    table(out, 'faculty_replay', rows)
    table(out, 'faculty_ranks', dims)
    print('minimum exact rank lower bound', min(d['certified'] for d in dims))


if __name__ == '__main__':
    a, b, x, y = sys.argv[1:]
    main(Path(a), Path(b), int(x), int(y))
