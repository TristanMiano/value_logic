"""Change the reader while fixing networks. CPU diagnostic and paired runs."""
import os
os.environ['P7_CPU'] = '1'
from pathlib import Path
import numpy as np
import torch
import sys
from academy import Panel, BASIS
from transfer import Study
from learn import Class, encode, tensor, diff, calibrate, fit
from second import retained

NAMES = ['victory', 'border', 'security', 'margin', 'permuted', 'joint']
REG = [.03, .15, .75, 3.75, 18.75, 93.75, 1.e5]


def recover(teacher, width, p, idx, y, b, init, order, age):
    x = tensor(encode(y))
    z = tensor(encode(p.y[idx]))
    mu, sd = calibrate(b)
    b = (b-mu)/sd
    if teacher:
        labels = tensor(b[None])
    else:
        perm = np.random.default_rng(p.sn[2]).permutation(len(b))
        sig = [b[..., BASIS.index(name)] for name in NAMES[:-2]]
        sig.append(b[perm, :, 0])
        labels = tensor(np.stack(sig)[..., None])
    m = Class(x.shape[-1], [width]*3, len(labels), labels.shape[-1], init)
    for _ in fit(m, x, labels, (age,), order):
        yield m.features(z, (0, 1, 2))


def regularize(x, y, other, weights=REG):
    # Rows already move contrasts. Thin EVD so many penalties share a solve.
    c = x.astype(float)
    eig, v = np.linalg.eigh(c.T@c)
    eig = np.maximum(eig, 0)
    alpha = eig.mean()*np.asarray(weights)
    beta = (v[None]/(eig+alpha[:, None]).clip(min=1.e-15)[:, None, :]) @ ((c@v).T@y)
    load = (eig/(eig+alpha[:, None]).clip(min=1.e-15)).sum(1)
    pred = np.sign(other[None] @ beta.astype(np.float32)).astype(np.int8)
    return pred, load


def reader(work, n, k, age):
    p = Panel(work, 'basic', n, k)
    with np.load(Path(work)/'second'/str(n)/str(k)/'rep.npz') as h:
        yb, bb = h['y'], h['b']
        tr, ma, te, _ = retained(p, h['key'])
    idx = np.concatenate((tr, te))
    prize = diff(p.prize[idx, :, :96])
    jobs = (p.yt, p.bt, p.sn[0], p.sn[1]), (yb, bb, p.sn[3], p.sn[4])
    rows = []
    for width in (32, 128):
        summaries = []
        for group in (False, True):
            traces = [next(recover(group, width, p, idx, *args, age)) for args in jobs]
            for j in range(traces[0][0].size(0)):
                items = []
                for layer in (1, 2, 3):
                    signals = [diff(code[layer][j]).numpy() for code in traces]
                    paired = [regularize(s[:256], prize[:256], s[256:]) for s in signals]
                    (action, df), (again, df2) = paired
                    fee = .5*(action*prize[256:]).mean((1, 2))
                    repeated = .5*(again*prize[256:]).mean((1, 2))
                    same = .5+.5*(action*again).mean((1, 2))
                    items.append(np.column_stack([fee, repeated, same, df, df2]))
                summaries.append(np.stack(items))
        rows.append(np.stack(summaries))
    dest = p.dest/f'reader{age}.npy'
    np.save(dest, np.stack(rows))


if __name__ == '__main__':
    work, age, *jobs = sys.argv[1:]
    for job in jobs:
        n, k = divmod(int(job), 1000)
        reader(work, n, k, int(age))
