"""Independent Python enumeration of every disjoint test range in box.py."""
from itertools import product
from pathlib import Path
import sys
import numpy as np

from box import interval


def solve(y):
    n = len(y)
    def walk(b, unfilled, side=-1, passed=False):
        moved = False
        for x in unfilled:
            r, c = divmod(x, n)
            flips = []
            for i, j in product([-1, 0, 1], repeat=2):
                if (i, j) == (0, 0):
                    continue
                line = []
                for steps in range(1, n):
                    a, d = r+i*steps, c+j*steps
                    if min(a, d) < 0 or max(a, d) >= n:
                        break
                    s = a*n+d
                    if b[s] == -side:
                        line.append(s)
                        continue
                    if b[s] == side:
                        flips.extend(line)
                    break
            if flips:
                moved = True
                new = b.copy()
                for h in [x]+flips:
                    new[h] = side
                yield from walk(new, unfilled-{x}, -side)
        if not moved:
            if passed:
                yield sum(b)
            else:
                yield from walk(b, unfilled, -side, True)
    scores = list(walk(y.ravel().tolist(), set(map(int, np.flatnonzero(y.ravel() == 0)))))
    return [[min(scores), max(scores)], [-max(map(abs, scores)), -min(map(abs, scores))]]


def check(src, first, last, sizes):
    total = 0
    for n, k in product(sizes, range(first, last, 12)):
        with np.load(src/'boards'/str(n)/str(k)/'study.npz') as f:
            y = f['y'][2048:]
        box = interval(y.reshape(-1, n, n)).reshape(len(y), 2, 2, 2)
        subset = (box[..., 0] > box[:, ::-1, :, 1]).any((1, 2))
        for index in np.flatnonzero(subset):
            for side in range(2):
                np.testing.assert_array_equal(solve(y[index, side]), box[index, side])
                total += 1
    print('verified disjoint cases, both moves', total)


if __name__ == '__main__':
    a, b, c, *ns = sys.argv[1:]
    check(Path(a), int(b), int(c), list(map(int, ns)))
