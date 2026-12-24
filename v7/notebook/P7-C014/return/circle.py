"""Codex (GPT-6), P7-C014. python -B circle.py DEST. See circle_plan.md."""
import csv
from pathlib import Path
import sys

import numpy as np
from scipy.stats import beta


N = 16384
Q = np.arange(9)/8
A = 1.5
COST = np.stack([1.*(Q < 1.), 1-Q])/120
DEN = A+Q**2
SCALE = Q/DEN
RHO = Q*(A+Q)/DEN
LENGTH = (2.5, 4., 8.)


def index(x):
    # x[fee, side, history]; predicted gains for all appointment shares.
    offer = (1-A*(1-Q)**2*x[..., None]**2)/(16*DEN)-COST[:, None, None]
    return 8 - np.argmax(offer[..., ::-1], axis=-1)


def panel():
    g = np.random.default_rng([714804, 628])
    x = np.broadcast_to(np.array([.8, -.8])[None, :, None], (2, 2, N)).copy()
    # Track differences on the universal cover. Under the mirrored law
    # right is the negative of left on the constrained coordinate.
    diff = np.zeros((2, N, 7))
    diff[:, :, -1] = 1.2
    held = np.zeros_like(x, dtype=bool)
    count = np.zeros((2, N), int)
    for t in range(512):
        fault = g.standard_normal((N, 8))
        fault /= np.linalg.norm(fault, axis=1, keepdims=True)
        ids = index(x)
        assert (ids[held] == 0).all()
        held |= ids == 0
        assert not held[1].any()
        if t == 0:
            mirror = x[:, 1].copy()
        paired = index(np.stack([x[:, 0], mirror], axis=1))[:, 1]
        assert (paired == ids[:, 0]).all()
        mirror = RHO[paired]*mirror - SCALE[paired]*fault[:, 0]
        x = RHO[ids]*x + SCALE[ids]*fault[:, 0]
        assert (mirror == -x[:, 0]).all()
        count += ids[:, 0] != ids[:, 1]
        diff += (SCALE[ids[:, 0]]-SCALE[ids[:, 1]])[..., None]*fault[None, :, 1:]
    return x, diff, held, count


def interval(mask):
    k, n = int(mask.sum()), len(mask)
    tail = .025/5
    lo = beta.ppf(tail, k, n-k+1) if k else 0.
    hi = beta.isf(tail, k+1, n-k) if k < n else 1.
    return k, k/n, lo, hi


def save(path, names, rows):
    with path.open('w', newline='', encoding='utf8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(names.split())
        w.writerows(rows)


def run(root):
    root.mkdir(exist_ok=True, parents=True)
    x, diff, held, count = panel()
    rows, events = [], {}
    for p, name in enumerate(('fixed', 'share')):
        for length in LENGTH:
            d = diff[p] - length*np.rint(diff[p]/length)
            assert np.max(abs(d)) <= length/2
            for flipped in (False, True):
                u = x[p, 0]
                v = -u if flipped else x[p, 1]
                free = np.full(N, 1.2**2) if flipped else (d*d).sum(1)
                sq = (u-v)**2+free
                finished = held[p, 0] & (held[p, 0] if flipped else held[p, 1])
                above = sq > 4.+1.e-10
                joint = above & finished
                if flipped:
                    assert not joint.any()
                else:
                    events[p, length] = joint if p == 0 else above
                    assert np.all(free[finished] <= 7*(length/2)**2)
                rows.append([name, length, int(flipped), int(finished.sum()),
                             int(above.sum()), int(joint.sum()),
                             np.mean(sq)/16, np.mean(free)/16,
                             np.mean(sq[finished])/16 if finished.any() else '',
                             0. if flipped else np.mean(count[p])])
    save(root/'circles.csv', 'fee length flipped settled farther joint price private after steps_apart', rows)
    tests = []
    for p, length, cut, side in [(0, 4., .4, 1), (0, 2.5, .1, 1), (0, 2.5, .5, -1),
                                (0, 8., .5, 1), (1, 4., .05, -1)]:
        k, rate, lo, hi = interval(events[p, length])
        ok = lo > cut if side == 1 else hi < cut
        tests.append([p, length, k, rate, lo, hi, side, cut, int(ok)])
    save(root/'circ_tests.csv', 'share length count rate lo hi direction cut pass', tests)


if __name__ == '__main__':
    run(Path(sys.argv[1]))
