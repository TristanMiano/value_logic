"""Equal-budget intervention using invariant local descriptions."""
import os
os.environ['P7_CPU'] = '1'
import sys
from pathlib import Path
import numpy as np
import torch
from learn import tensor, diff, earn, fit, Class, calibrate, encode, ridge
from motifs import local, orbits
from stability import moments, cka, compare, cosine

AXES = ('gain', 'agreement', 'tail', 'board', 'move', 'native', 'same',
        'before', 'base', 'again', 'angle', 'permuted', 'head')
NAMES = ('all', 'victory', 'border', 'security')
R = (.15, 18.75)
D = (32, 128)
L = (0, 1, 2)


def standard(u, norm=None):
    if norm is None:
        norm = u.mean((0, 1), dtype=float), u.std((0, 1), dtype=float)
    x = (u-norm[0])/np.maximum(1.e-4, norm[1])
    return x.astype(np.float32), norm


def code(s, mode):
    if mode == 'raw':
        return (tensor(encode(s['ya'])), tensor(encode(s['yb']))), [tensor(encode(s['y']))]*2
    assert mode == 'local'
    test = local(s['y'])
    train, probe = [], []
    for name in ('ya', 'yb'):
        z, norm = standard(local(s[name]))
        train.append(tensor(z))
        probe.append(tensor(standard(test, norm)[0]))
    return train, probe


def responses(x, y):
    v = diff(x)
    return torch.stack([ridge(v[:, :256], y[:256], v[:, 256:], penalty) for penalty in R], 1)


def price(q, y):
    x = earn(q, y[256:]).mean(-2)
    return x.unflatten(-1, (9, 12)).mean(-1)


def measure(h, prev, output, y, heavy, perm):
    # Shapes: each matrix is batch × positions × 2 × dimensions.
    p, q = (responses(v, y) for v in h)
    m, n = (price(x, y) for x in (p, q))
    first = .5*sum(price(responses(x, y), y) for x in prev)
    L0 = m[..., :-1].mean(-1)
    L1 = n[..., :-1].mean(-1)
    match = compare(p, q)[..., :96]
    share = match.mean((2, 3))
    costly = (match*heavy).sum((2, 3))/heavy.sum()
    def repeat(v):
        return v[:, None].expand(-1, len(R))
    def cka_at(pair, what):
        return repeat(cka(*[moments(what(a[:, 256:])) for a in pair]))
    a, b = (diff(z[:, 256:]) for z in h)
    angle = (1-torch.acos(cosine(p[..., :96], q[..., :96]))/np.pi).mean(-1)
    vals = torch.stack([.5*(L0+L1), share, costly,
                        cka_at(h, lambda a: a[:, :, 0]), cka_at(h, diff),
                        first[..., :-1].mean(-1), cka_at(prev, diff),
                        cka_at(prev, lambda a: a[:, :, 0]), L0, L1, angle,
                        repeat(cka(moments(a), moments(b[:, perm]))),
                        repeat(compare(*[diff(o[:, 256:]) for o in output]).mean((1, 2)))], -1)
    return vals.numpy(), (.5*(m+n)).numpy()


def investigate(s, n, k, mode, w, x, q, seed, age=512):
    y = diff(tensor(s['price']))
    v = abs(y[256:, :96])
    idx = torch.argsort(v, 0, descending=True)[:len(v)//4]
    heavy = torch.zeros_like(v).scatter_(0, idx, 1.)
    perm = np.random.default_rng(seed[4]).permutation(len(v))
    data, jobs = [], []
    for multi in (True, False):
        tr = []
        for j, key in enumerate(('ba', 'bb')):
            raw = s[key]
            mu, sd = calibrate(raw)
            correct = tensor((raw-mu)/sd)
            if multi:
                target = correct[None]
            else:
                from prizes import BASIS
                dims = [BASIS.index(g) for g in NAMES[1:]]
                target = correct[..., dims].permute(2, 0, 1).unsqueeze(-1).contiguous()
            model = Class(x[j].size(-1), [w]*3, len(target), target.size(-1), seed[2*j])
            for step in fit(model, x[j], target, (0, age), seed[2*j+1]):
                if step == 0:
                    before = model.features(q[j], L)
                else:
                    after = model.features(q[j], L)
            tr.append((before, after))
        met, per = [], []
        for i in L:
            work = [v[1][i+1] for v in tr]
            initial = [v[0][i+1] for v in tr]
            out = [v[1][0] for v in tr]
            a, b = measure(work, initial, out, y, heavy, perm)
            met.append(a)
            per.append(b)
        data.append(np.stack(met, 1))
        jobs.append(np.stack(per, 1))
    return np.concatenate(data), np.concatenate(jobs)


def compare_raw(s):
    x = tensor(s['b'][..., 22:])/tensor(calibrate(s['ba'])[1][22:])
    q = diff(tensor(s['price']))
    names, options = ['tactics', 'cells', 'square'], [
        x, tensor(encode(s['y'])), tensor(np.eye(s['y'].shape[-1]**2)[s['a']])]
    for label in ('orbit', 'texture', 'all'):
        names.append(label)
        u = local(s['y'], label)
        norm = standard(local(s['ya'], label))[1]
        options.append(tensor(standard(u, norm)[0]))
    return names, np.stack([price(responses(k[None], q), q).numpy()[0] for k in options])


def main(work, n, k):
    dest = Path(work)/'paired'/str(n)/str(k)
    s = dict(np.load(dest/'sample.npz'))
    seed = np.random.SeedSequence([20535, n, k]).generate_state(5).tolist()
    data, by = [], []
    for mode in ('raw', 'local'):
        x, q = code(s, mode)
        metric, task = zip(*(investigate(s, n, k, mode, w, x, q, seed) for w in D))
        data.append(np.stack(metric))
        by.append(np.stack(task))
    options, grade = compare_raw(s)
    np.savez(dest/'symmetry.npz', data=np.stack(data), by=np.stack(by), control=grade,
             options=options, names=NAMES, axes=AXES, d=D, r=R, dropped=s['dropped'])


if __name__ == '__main__':
    work, *jobs = sys.argv[1:]
    for job in jobs:
        n, k = divmod(int(job), 1000)
        main(work, n, k)
