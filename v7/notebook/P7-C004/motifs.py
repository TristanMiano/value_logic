"""Fixed symmetry controls for square boards. No outcome labels."""
import numpy as np
from functools import lru_cache
from numba import njit


@lru_cache(None)
def orbits(n):
    i, j = np.indices((n, n))
    a, b = np.minimum(i, n-i-1), np.minimum(j, n-j-1)
    key = np.minimum(a, b)*n + np.maximum(a, b)
    t = np.unique(key)
    return np.searchsorted(t, key).astype(np.int32), len(t)


@lru_cache(None)
def motifs():
    cells = (np.arange(81)[:, None]//(3**np.arange(4)))%3
    grid = cells.reshape(-1, 2, 2)
    labels = []
    for _ in range(4):
        for z in (grid, grid.transpose(0, 2, 1)):
            labels.append(z.reshape(-1, 4) @ (3**np.arange(4)))
        grid = np.rot90(grid, axes=(1, 2))
    canonical = np.min(labels, axis=0)
    signatures = np.unique(canonical)
    return np.searchsorted(signatures, canonical).astype(np.int32), len(signatures)


@njit(cache=True)
def features(y, order, regions, canon, count):
    """Signed occupancy and vacancy by orbit, plus occurrences of small patterns."""
    n = y.shape[1]
    result = np.zeros((len(y), regions*2+count+10), np.float32)
    for t in range(len(y)):
        r = result[t]
        for i in range(n):
            for j in range(n):
                u = y[t, i, j]
                r[order[i, j]] += u
                r[regions+order[i, j]] += (u == 0)
                if i+1 < n and j+1 < n:
                    v = y[t, i+1, j]
                    w = y[t, i, j+1]
                    k = y[t, i+1, j+1]
                    r[2*regions+canon[u+3*v+9*w+27*k+40]] += 1
                # Four axes. For both players count open runs of 1,2,3,4+,
                # and runs giving a move (counts rays, not unique locations).
                if u != 0:
                    continue
                for dx, dy in ((0, 1), (1, 1), (1, 0), (1, -1),
                               (0, -1), (-1, -1), (-1, 0), (-1, 1)):
                    a, b = i+dx, j+dy
                    if a < 0 or a >= n or b < 0 or b >= n:
                        continue
                    p = y[t, a, b]
                    if p == 0:
                        continue
                    cat = 2*regions+count+5*(p > 0)
                    z = 0
                    while 0 <= a < n and 0 <= b < n and y[t, a, b] == p:
                        z += 1
                        a += dx
                        b += dy
                    r[cat+min(z-1, 3)] += 1
                    if 0 <= a < n and 0 <= b < n and y[t, a, b] == -p:
                        r[cat+4] += 1
    return result


def local(y, kind='all'):
    n = y.shape[-1]
    order, regions = orbits(n)
    canon, count = motifs()
    result = features(y.reshape(-1, n, n), order, regions, canon, count)
    if kind == 'orbit':
        result = result[:, :2*regions]
    elif kind == 'texture':
        result = result[:, 2*regions:]
    return result.reshape(*y.shape[:-2], -1)


def check():
    r = np.random.default_rng(81)
    for n in (6, 8, 10, 12):
        y = r.integers(-1, 2, (50, 2, n, n), dtype=np.int8)
        ref = local(y)
        assert (ref[..., :orbits(n)[1]].sum(-1) == y.sum((-1, -2))).all()
        assert (local(y, 'texture')[..., :-10].sum(-1) == (n-1)**2).all()
        for i in range(4):
            b = np.rot90(y, i, axes=(-2, -1))
            assert np.array_equal(ref, local(b))
            assert np.array_equal(ref, local(b[..., ::-1]))


if __name__ == '__main__':
    check()
