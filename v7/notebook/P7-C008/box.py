"""P7-C008. Are mistakes compatible with the same goal under other forecasts?"""
from pathlib import Path
import sys
import numpy as np
from numba import njit

from evidence import table, save_means
from ranking import retain
from recount import xys, signs
from later import setup, legal, place


@njit(cache=True)
def interval(samples):
    n = samples.shape[1]
    size = n+2
    initial, dirs = setup(n)
    mats = np.empty((16, size*size), np.int8)
    slots = np.empty(6, np.int32)
    next_slot, score, passed, found = np.empty((4, 16), np.int32)
    output = np.empty((len(samples), 2, 2), np.int32)
    for i in range(len(samples)):
        mats[0] = initial
        z = 0
        amount = 0
        for u in range(n):
            for v in range(n):
                cell = (u+1)*size+v+1
                piece = samples[i, u, v]
                mats[0, cell] = piece
                amount += piece
                if piece == 0:
                    assert z < 6
                    slots[z] = cell
                    z += 1
        assert z == 6
        d = 0
        next_slot[0] = found[0] = passed[0] = 0
        score[0] = amount
        m0 = m1 = 10000
        M0 = M1 = -10000
        while d >= 0:
            sign = 1 if d % 2 else -1
            move = -1
            for j in range(next_slot[d], 6):
                s = slots[j]
                if legal(mats[d], s, sign, dirs):
                    move = s
                    next_slot[d] = j+1
                    found[d] = 1
                    break
            if move == -1:
                if found[d]:
                    d -= 1
                    continue
                if passed[d]:
                    s0 = score[d]
                    s1 = -abs(s0)
                    m0, M0 = min(m0, s0), max(M0, s0)
                    m1, M1 = min(m1, s1), max(M1, s1)
                    d -= 1
                    continue
                found[d] = 1
                next_slot[d] = 6
            mats[d+1] = mats[d]
            score[d+1] = score[d]
            if move >= 0:
                score[d+1] += sign*(1+2*place(mats[d+1], move, sign, dirs))
            passed[d+1] = move < 0
            d += 1
            next_slot[d] = found[d] = 0
        output[i, 0, 0] = m0
        output[i, 0, 1] = M0
        output[i, 1, 0] = m1
        output[i, 1, 1] = M1
    return output


def hidden(x, j, z, loc, fit):
    with np.load(loc/'scratch'/f'fit{z}_{fit}.npz') as weights:
        full = np.concatenate([x, np.zeros_like(x[..., :1])], -1)
        for k in range(3):
            a = full @ weights[f'w{k}'][j] + weights[f'w{k+4}'][j]
            full = np.maximum(a, .85*a)/np.sqrt(1+.85**2)
        y = full[2048:] @ weights['w3'][j] + weights['w7'][j]
    return full, y


def grade_outputs(pred, ground, lo, hi):
    # The observed neural comparison is strict. Allow forecasts specific to each action.
    p = np.sign(pred[:, 0]-pred[:, 1])
    idx = np.where(p > 0, 0, 1)
    z = np.arange(len(p))
    chosen = hi[z, idx]
    severe = chosen < lo[z, 1-idx]
    strict = chosen <= lo[z, 1-idx]
    excusable = chosen <= ground[z, 1-idx]
    lost = ((ground[:, 0]-ground[:, 1])*p < 0)
    engaged = p != 0
    assert not np.any((strict & ~excusable) | (severe & ~strict))
    assert np.all(lo <= ground) and np.all(ground <= hi)
    assert np.isfinite(pred).all()
    m = retain(pred, ground, hi)
    full = retain(pred, lo, hi)
    modest = retain(pred, ground, ground+(hi-ground)/10.)
    assert modest <= m <= full
    limited = (ground[z, idx]+(chosen-ground[z, idx])/10.) <= ground[z, 1-idx]
    return dict(against=(lost & engaged).mean(), replies=(excusable & engaged).mean(),
                no_forecast=(strict & engaged).mean(), worse=(severe & engaged).mean(),
                never=((hi[:, 0] < lo[:, 1]) | (hi[:, 1] < lo[:, 0])).mean(),
                cap=(limited & engaged).mean(), kept=m/pred.size, free=full/pred.size,
                cautious=modest/pred.size, tied=(p == 0).mean())


def study(root, loc, n, t):
    x, y = xys(root, n, t, 'study')
    d = root/'boards'/str(n)/str(t)
    with np.load(d/'study.npz') as design:
        v = design['v'][2048:].astype(float)
        boards = design['y'][2048:].reshape(-1, n, n)
    bounds = interval(boards).reshape(len(v), 2, 2, 2)
    marker = f'{n}_{t}'
    rows = []
    with np.load(loc/'scratch'/f'power{marker}_2048.npz') as results:
        proper = results['own']
        exam = results['service'][:, 0]
    for fit in [0, 1]:
        with np.load(d/('ab'[fit]+'.npz')) as bank:
            a = bank['f'][..., -41:].astype(float)
        norm = (x-a.mean((0, 1))) / a.std((0, 1)).clip(min=.1)
        for j in (0, 2, 4, 5, 7, 9):
            base, pred = hidden(norm, j, marker, loc, fit)
            policy = signs(base, y, slice(256), slice(2048, None))
            gain = np.sum(policy*y[2048:], 0)/abs(y[2048:]).sum(0).clip(min=1.e-8)
            pair = v[:, :, 1:3, 1 if j < 5 else 4]
            contrast = pair[:, 0]-pair[:, 1]
            gp = (np.sign(pred[:, 0]-pred[:, 1])*contrast).sum(0)/abs(contrast).sum(0)
            box = bounds[:, :, int(j >= 5)]
            for k in range(2):
                lo = box[:, :, k]*(1-2*k)
                hi = box[:, :, 1-k]*(1-2*k)
                rows.append(dict(width=n, trial=t, fit=fit, teacher=j, aim=k,
                                 **grade_outputs(pred[..., k], pair[..., k], lo, hi),
                                 gain=gp[k], reference=proper[j],
                                 error=np.max(np.abs(gain-exam[fit, j]))))
    return rows


def main(root, out, a, b, widths):
    data = []
    for t in range(a, b, 12):
        for n in widths:
            data.extend(study(root, out, n, t))
    table(out, 'power_box', data)
    save_means(out, 'power_boxmeans', data, ['teacher', 'aim', 'width'], omit=['trial', 'fit'])


if __name__ == '__main__':
    src, out, a, b, *sizes = sys.argv[1:]
    main(Path(src), Path(out), int(a), int(b), list(map(int, sizes)))
