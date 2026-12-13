"""P5-C004. Public cases and new short placement valuations, not play code.

J. Tromp. Connect-4 [Dataset], UCI, 1995. doi:10.24432/C59P43.
CC BY 4.0. Derived uses, scores, splits and results are ours.
"""
from argparse import ArgumentParser
import hashlib
from pathlib import Path
from urllib.request import urlopen
import zipfile
import numpy as np
from scipy.sparse import csr_matrix

URL = 'https://archive.ics.uci.edu/static/public/26/connect+4.zip'
SHA = '81cc51ce1556f1f927bf0d6f3f16f61e277bb8647c5a49426d272b792a30a205'
REF = 4096
N = 8192
SEED = 3619042


def verified(work):
    z = work / 'uci.zip'
    if not z.exists():
        raw = urlopen(URL, timeout=35).read()
        assert hashlib.sha256(raw).hexdigest() == SHA
        z.write_bytes(raw)
    assert hashlib.sha256(z.read_bytes()).hexdigest() == SHA
    return z


def cases(work):
    import unlzw3
    raw = unlzw3.unlzw(zipfile.ZipFile(verified(work)).read("connect-4.data.Z"))
    lines = raw.splitlines()
    assert len(lines) == 67557
    x = np.frombuffer(b''.join(a[:83:2] for a in lines), dtype='S1').reshape(-1, 42)
    X = (x == b'x').astype(np.int8)-(x == b'o').astype(np.int8)
    w = np.array([{b'win': 1, b'draw': 0, b'loss': -1}[a[84:]] for a in lines])
    assert np.all((X == 1).sum(1) == 4) and np.all((X == -1).sum(1) == 4)
    assert (np.diff(np.abs(X).reshape(-1, 7, 6), axis=2) <= 0).all()

    cells = X.reshape(-1, 7, 6)
    assert len({min(a.tobytes(), a[::-1].tobytes()) for a in cells}) == len(X)
    return X, w


def lines(n):
    groups = []
    for i in range(7):
        for j in range(6):
            for a, b in [(1, 0), (0, 1), (1, 1), (1, -1)]:
                if i + a*(n-1) <= 6 and 0 <= j + b*(n-1) <= 5:
                    groups.append([6*(i+a*r)+j+b*r for r in range(n)])
    return np.array(groups).T


PAIRS = lines(2)
TRIPLES = lines(3)
LOC = np.r_[np.arange(42)//6, np.arange(42)//6,
            np.tile((PAIRS//6).mean(0), 2), np.tile((TRIPLES//6).mean(0), 4)]
FIELD = (LOC >= 1.5).astype(int) + (LOC >= 4.5)
SCALE = np.repeat([1., 1.25, 1.5, 2.], [84, 2*PAIRS.shape[1],
                                      2*TRIPLES.shape[1], 2*TRIPLES.shape[1]])


def features(X):
    a, b = [X[:, i] for i in PAIRS]
    l, m, r = [X[:, i] for i in TRIPLES]
    total = l+m+r
    # signed sum +/-2 is exactly two of one color and one empty.
    return np.concatenate([X == 1, X == -1, (a == 1) & (b == 1), (a == -1) & (b == -1),
                           total == 2, total == -2, total == 3, total == -3], axis=1)


def goals(rng, count=24):
    region = np.repeat(np.arange(3), count)
    coef = rng.standard_normal((len(LOC), len(region)))
    return np.ascontiguousarray(coef * SCALE[:, None] *
                                np.where(FIELD[:, None] == region, 1., .08))


def value_chunk(X, coef):
    n = len(X)
    H = (X != 0).reshape(n, 7, 6).sum(2)
    rows, c1 = np.where(H < 6)
    h1 = H[rows].copy()
    first = 6*c1+h1[np.arange(len(rows)), c1]
    h1[np.arange(len(rows)), c1] += 1
    r2, c2 = np.where(h1 < 6)
    second = 6*c2+h1[r2, c2]
    tmp = X[rows[r2]].copy()
    idx = np.arange(len(tmp))
    tmp[idx, first[r2]] = 1
    tmp[idx, second] = -1
    mat = csr_matrix(features(tmp))
    scores = mat @ coef
    reply = np.flatnonzero(np.r_[True, np.diff(r2) != 0])
    root = np.flatnonzero(np.r_[True, np.diff(rows) != 0])
    count = np.diff(np.r_[reply, len(scores)])
    best_mean = np.maximum.reduceat(np.add.reduceat(scores, reply) / count[:, None], root)
    best_worst = np.maximum.reduceat(np.minimum.reduceat(scores, reply), root)
    assert len(best_mean) == n and (best_mean >= best_worst - 1e-9).all()
    return best_mean, best_worst


def values(X, coef, chunk=128):
    ans = [value_chunk(X[i:i+chunk], coef) for i in range(0, len(X), chunk)]
    return tuple(np.concatenate(b) for b in zip(*ans))


def scalar(X, coef):
    # Independent position and line enumeration for a single board.
    board = X.reshape(7, 6).copy()

    def place(a, sign):
        y = board[a]
        if y[5]:
            return -1
        j = list(y).index(0)
        y[j] = sign
        return j

    def payoff():
        vals = [list((board.ravel() == s).astype(int)) for s in (1, -1)]
        for n in (2, 3):
            fs = [[], []] if n == 2 else [[], [], [], []]
            for i, j in np.ndindex((7, 6)):
                for a, b in [(1, 0), (0, 1), (1, 1), (1, -1)]:
                    cuts = [(i+h*a, j+h*b) for h in range(n)]
                    if all(0 <= r < 7 and 0 <= t < 6 for r, t in cuts):
                        line = [board[r, t] for r, t in cuts]
                        for v, s in enumerate((1, -1)):
                            fs[v].append(int(line.count(s) == 2 and -s not in line))
                            if n == 3:
                                fs[v+2].append(int(line.count(s) == 3))
            vals += fs
        return np.array([j for a in vals for j in a]) @ coef
    ans = []
    for i in range(7):
        first = place(i, 1)
        if first < 0:
            continue
        scores = []
        for j in range(7):
            second = place(j, -1)
            if second >= 0:
                scores.append(payoff())
                board[j, second] = 0
        board[i, first] = 0
        ans.append((np.mean(scores, axis=0), np.min(scores, axis=0)))
    return np.max(ans, axis=0)


def load_block(work, b, data, save=False):
    rng = np.random.default_rng([SEED, b])
    all_x, all_w = data
    # Additional disjoint validation for menu selection.
    order = rng.permutation(len(all_x))[:REF + 3*N + REF]
    X, w = all_x[order], all_w[order]
    coef = goals(rng)
    dest = work / f'value{b}.npz'
    if dest.exists():
        with np.load(dest, allow_pickle=False) as z:
            assert np.array_equal(z['order'], order)
            assert np.array_equal(z['weights'], coef)
            u, v = z['uniform'], z['worst']
    else:
        u, v = values(X, coef)
        if save:
            np.savez(dest, uniform=u, worst=v, order=order, weights=coef)
    for a in [u, v]:
        assert np.isfinite(a).all() and (a.std(axis=0) > 0).all()
    if b < 2 or b % 5 == 0:
        for i in [0, N, N*3, -1]:
            exact = scalar(X[i], coef)
            assert np.allclose(exact, [u[i], v[i]], atol=1e-10, rtol=1e-10)
    return rng, X, w, u, v


def cli():
    p = ArgumentParser(description=__doc__)
    p.add_argument('work', type=Path, help='scratch directory, outside repository')
    p.add_argument('blocks', nargs='*', type=int, help='block ids, default 0..15')
    args = p.parse_args()
    args.work.mkdir(exist_ok=True, parents=True)
    return args.work, args.blocks or list(range(16))


if __name__ == "__main__":
    work, blocks = cli()
    population = cases(work)
    for b in blocks:
        load_block(work, b, population, save=True)
        print("Cached and checked", b, flush=True)
