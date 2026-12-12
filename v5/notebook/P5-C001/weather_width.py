"""Shared threshold and equal-quality alternatives for P5-C001.
Usage: python weather_width.py [local-zip]. Codex (GPT-6.3 Astra).
"""
import sys

import numpy as np
from scipy.optimize import linprog

from weather_defaults import DESIGNS, L, U, interval, parity, bounds
from weather_panel import S, groups, load, scores


def shared(x, y, cap, plus, minus, fixed=None):
    # w_i=P(X=i) and v_i=E[Y 1{X=i}]. Endpoints L,U suffice to realize means.
    atoms = np.arange(L, U + 1)
    n = len(atoms)
    mass, moment = np.eye(2*n).reshape(2, n, 2*n)
    j = (atoms[None, :] > S[:, None]).astype(float)
    pay = moment[None, :, :] - S[:, None, None] * mass[None, :, :]
    vp = np.sum(j[:, :, None] * pay, axis=1)
    vm = np.sum((j-1)[:, :, None] * pay, axis=1)
    a, b = bounds(x, cap, plus)
    c, d = bounds(y, cap, minus)
    mat = np.vstack([vp, -vp, vm, -vm, moment - U*mass, L*mass - moment])
    target = np.r_[b, -a, d, -c, np.zeros(2*n)]
    keep = np.isfinite(target)
    box = [(0., 1.)] * n if fixed is None else [(w, w) for w in fixed]
    costs = moment.sum(0)
    endpoints = []
    for sign in (1, -1):
        res = linprog(sign * costs, mat[keep], target[keep], mass.sum(0)[None, :],
                      np.ones(1), bounds=box + [(L, U)] * n)
        assert res.success, res.message
        endpoints.append(costs @ res.x)
    return endpoints


def summary(src, horizon):
    rows = groups(src, horizon)
    caps = ("baseline", "plus", "cheap", "away")
    stats = {key: [] for key in caps}
    witness = []
    for _, train, test in rows:
        xp, yp, m = parity(train)
        x, y, d, v = scores(train)
        freq = np.bincount(x.astype(int) + 16, minlength=33) / len(x)
        on = (x == 0)
        y1 = np.where(on, abs(y), y)
        y2 = np.where(on, -abs(y), y)
        for alt in (y1, y2):
            assert np.array_equal((y - x) ** 2, (alt - x) ** 2)
            assert np.array_equal(y ** 2, alt ** 2)
            assert np.array_equal(v, d * (alt[:, None] - S))
        witness.append([on.mean(), y1.mean() - y2.mean()])
        for name in caps:
            mode = DESIGNS[name]
            lo, hi = interval(xp, yp, *mode)
            if hi - lo < 1e-10:
                # With no ambiguity under the broad desk class, none remains.
                stats[name].append([0., 0., 0., (lo - test.Y.mean()) ** 2])
                continue
            a, b = shared(xp, yp, *mode)
            c, e = shared(xp, yp, *mode, fixed=freq)
            assert np.min(np.diff([lo, a, c, m, e, b, hi])) > -1e-7
            if name == "baseline":
                assert c <= y2.mean() + 1e-7 and e >= y1.mean() - 1e-7
            stats[name].append([hi-lo, b-a, e-c, ((c+e)/2 - test.Y.mean())**2])
    print(horizon, "days, equal-quality witness: frequency and width, mean and quartiles")
    print(np.mean(witness, axis=0).round(5), np.percentile(witness, [25,50,75], axis=0).round(4))
    for tag, values in stats.items():
        a = np.array(values)
        print(tag, "mean widths (free, monotone, known X), exact cities, last midpoint RMSE")
        print(a.mean(0)[:3].round(4), (a[:, :3] < 1e-9).sum(0), np.sqrt(a[:, 3].mean()).round(4))


if __name__ == "__main__":
    panel = load(sys.argv[1] if len(sys.argv) > 1 else None)
    for lead in (4, 2):
        summary(panel, lead)
