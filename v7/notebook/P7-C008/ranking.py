"""P7-C008. Exact maximum retained order including ties, using interval cells."""
from itertools import combinations
import numpy as np
from numba import njit


@njit(cache=True)
def dynamic(x, left, right, last):
    prev = np.zeros(last + 2, np.int64)
    updated = np.zeros_like(prev)
    delta = np.zeros(last + 3, np.int64)
    i = 0
    while i < len(x):
        j = i
        delta[:] = 0
        while j < len(x) and x[i] == x[j]:
            delta[2*left[j]+1] += 1
            delta[2*right[j]+2] -= 1
            j += 1
        reward = 0
        for t in range(1, last + 2):
            reward += delta[t]
            # In one-based indexing the endpoints are odd cells.
            updated[t] = max(prev[t], updated[t-1], prev[t-t%2]+reward)
        i = j
        updated, prev = prev, updated
    return prev[-1]


def retain(x, lo, hi):
    assert np.all(lo <= hi)
    p = x.ravel().argsort()
    points, ids = np.unique(np.r_[lo.ravel()[p], hi.ravel()[p]], return_inverse=True)
    return dynamic(x.ravel()[p], ids[:len(p)], ids[len(p):], 2*len(points)-2)


def brute(x, lo, hi):
    for n in range(len(x), 0, -1):
        for chosen in combinations(range(len(x)), n):
            # Earlier tied classes must still be strictly earlier than all later ones.
            if all((x[i] > x[j]) or (lo[i] < hi[j]) or (x[i] == x[j] and lo[i] <= hi[j])
                   for i in chosen for j in chosen):
                return n
    return 0


if __name__ == '__main__':
    g = np.random.default_rng(810213)
    for j in range(1500):
        x, a, b = g.integers(0, 7, (3, 1+j % 9))
        l, h = np.minimum(a, b), np.maximum(a, b)
        assert retain(x, l, h) == brute(x, l, h)
    print('1500 small-order checks passed.')
