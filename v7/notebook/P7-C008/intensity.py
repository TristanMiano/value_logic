"""P7-C008. Can an invertible change of teaching language alter what is selected?"""
import sys
import time
from pathlib import Path
import numpy as np

from evidence import child, check_finite, stamp
from faculty import baseline, merit, pred, signs
from teach import Cued, read, stats, folder
from learn import diff, fit, tensor, torch, ridge
from pupils import clients, score, ucka, agree

ALPHAS = (.25, .5, 1., 2., 3.)
GAMES = [(name, a) for name in ('lead', 'close') for a in ALPHAS]+[('win', 1.)]
N = len(GAMES)
W = 64
L, Q = 256, 2048


def pack(z):
    return np.stack([np.sign(z[..., i])*np.power(abs(z[..., i]).astype(float), a)
                     for i, a in [(1 if name == 'lead' else 4 if name == 'close' else 0, alpha)
                                  for name, alpha in GAMES]]).astype(np.float32)


def inputs(x, s):
    return tensor(np.concatenate([x, np.broadcast_to(np.asarray(s).reshape(-1, 1, 1),
                                                   (*x.shape[:2], 1))], -1))


def train(src, n, trial, side, steps):
    x, v = read(folder(src, n, trial)/('ab'[side]+'.npz'))
    first, second = pack(v[:, :, 1]), pack(v[:, :, 2])
    seed, order, sign = (child(809010, n, trial, side, k) for k in range(3))
    tell = signs(sign, len(x))
    y = np.where(tell[None, :, None] > 0, first, second)
    mu, sd = stats(x, (0, 1), .1)
    inputs0 = inputs((x-mu)/sd, tell)
    a, b = stats(y, (1, 2), 1.e-5)
    target = tensor((y-a)/b).unsqueeze(-1)
    model = Cued([('clear', 'dual')]*N, W, seed)
    for k in fit(model, inputs0, target, steps, order):
        yield k, (model, mu, sd, tensor(a), tensor(b))


def forward(fit0, x):
    model, mu, sd, a, b = fit0
    z = (x - mu) / sd
    p, h = model.forward(inputs(z, 1.).flatten(0, 1), (0, 1, 2))
    q, _ = model.forward(inputs(z, -1.).flatten(0, 1))
    return (torch.stack([p.view(N, len(x), 2)*b+a, q.view(N, len(x), 2)*b+a], -1),
            [f.view(N, len(x), 2, W) for f in h.values()])


def angles(v):
    h = np.stack([pack(v[:, :, i]) for i in (1, 2)], axis=3).astype(float)
    # No changed ideal choices at either orientation, including ties.
    base = [2]*5+[7]*5+[10]
    x = h[:, :, 0] - h[:, :, 1]
    assert np.array_equal(np.sign(x), np.sign(x[base]))
    # Changes under a 50:50 chance of either assignment, disclosed after the move.
    center = np.sign(x.sum(-1))
    flip = center * center[base] < 0
    return flip.mean(1), center, h


def panels(src, n, trial):
    a = folder(src, n, trial)
    x, v = read(a/'study.npz')
    deep, z = read(a/'deeper.npz')
    fresh, h = read(a/'hold.npz')
    y = clients(v)
    check, _, _ = angles(z)
    switched, _, tv = angles(v)
    target = tensor(np.stack([v[Q:, :, 1:3, j] for j in [1]*5+[4]*5+[0]]))
    return (np.concatenate([x, fresh, deep]), torch.cat([y, clients(h), clients(z)]),
            diff(target), diff(tensor(tv[:, Q:])), (switched, check))


def remove_scale(x):
    # Whiten in feature coordinates using the pupil sample. Ridge term kept.
    a = x.double()
    gram = a[:, :L].mT @ a[:, :L]
    vals, vec = torch.linalg.eigh(gram)
    scale = (vals.clamp_min(0)+.002*vals.mean(-1, keepdim=True)).rsqrt()
    return ((a @ vec)*scale[:, None]).to(x.dtype)


@torch.no_grad()
def evaluate(pair, pack0, last):
    x, y, solves, utility, (switched, check) = pack0
    (g, a), (h, b) = [forward(k, x) for k in pair]
    idx = [2]*5+[7]*5+[10]
    board_choice = torch.stack([diff(g[:, Q:2*Q]), diff(h[:, Q:2*Q])])
    hold = y[Q:2*Q]
    now = score(board_choice, solves)
    relative = score(board_choice, utility)
    draw = score(board_choice.mean(-1, keepdim=True), utility.mean(-1, keepdim=True))
    observed = agree(board_choice[0], board_choice[1]).mean((1, 2))
    average = lambda p: p.mean((0, -1))
    marks = dict(ideal_flip=switched, deeper_flip=check, own=average(now).cpu().numpy(),
                 priced=average(relative).cpu().numpy(), unannounced=average(draw).cpu().numpy(),
                 teacher_agree=observed.cpu().numpy(),
                 same_choice=agree(board_choice, board_choice[:, idx]).mean((0, 2, 3)).cpu().numpy(),
                 baseline=baseline(tensor(x[:2*Q]), y[:2*Q]).cpu().numpy())
    audit = []
    for l, r in zip(a, b):
        c, d = diff(l), diff(r)
        p, q = pred(c, y), pred(d, y)
        audit.append(merit(p[:, :Q], q[:, :Q], (l[:, Q:2*Q, 0], c[:, Q:2*Q]),
                           (r[:, Q:2*Q, 0], d[:, Q:2*Q]), pred(d[:, :2*Q], y, L), hold))
    marks['audit'] = torch.stack(audit).cpu().numpy()
    teach = []
    for z, u in ((c, p), (d, q)):
        cases = [score(u[:, :Q], hold), score(u[:, Q:2*Q], y[2*Q:3*Q]),
                 score(u[:, 2*Q:], y[3*Q:])]
        if last:
            z0 = remove_scale(z)
            cases += [score(pred(z0, y)[:, :Q], hold),
                      score(pred(z, y, size=32)[:, :Q], hold),
                      score(pred(z, y, size=Q)[:, :Q], hold)]
        teach.append(torch.stack(cases))
    marks['service'] = torch.stack(teach).cpu().numpy()
    marks['head'] = torch.stack([score(pred(diff(out), y)[:, :Q], hold) for out in (g, h)]).cpu().numpy()
    marks['shape'] = torch.stack([ucka(t[:, Q:2*Q], t[idx, Q:2*Q]) for t in (c, d)]).cpu().numpy()
    check_finite(*marks.values())
    return marks


def run(src, dest, n, trial, steps=(256, 2048)):
    start = time.perf_counter()
    data = panels(src, n, trial)
    # Exhaust each optimizer before starting another CUDA graph.
    trained = []
    for side in [0, 1]:
        nets = {}
        for tick, (model, *rest) in train(src, n, trial, side, steps):
            clone = Cued([('clear', 'dual')]*N, W, 0)
            clone.assign(model.export())
            nets[tick] = (clone, *rest)
        trained.append(nets)
    for tick in steps:
        pair = [r[tick] for r in trained]
        results = evaluate(pair, data, tick == steps[-1])
        stamp(dest, f'power{n}_{trial}_{tick}', trial=trial, n=n, step=tick, **results)
        if trial % 12 == 0 and tick == steps[-1]:
            for side in range(2):
                stamp(dest, f'fit{n}_{trial}_{side}',
                      **{f'w{j}': w for j, w in enumerate(pair[side][0].export())})
    print(n, trial, round(time.perf_counter()-start, 3), flush=True)


if __name__ == '__main__':
    root, out, start, stop, *sizes = sys.argv[1:]
    for key in range(int(start), int(stop)):
        for size in map(int, sizes):
            run(Path(root), Path(out), size, key)
