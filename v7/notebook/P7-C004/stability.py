"""Intervention study of feature stability. P7-C004, Codex (GPT-6)."""
from pathlib import Path
import sys
import time
import math
import torch
import numpy as np

from prizes import FAMILIES, BASIS
from academy import Panel
from transfer import Study
from second import retained
from learn import Class, fit, diff, calibrate, encode, tensor, ridge, earn, DEVICE

FACTORS = ('init', 'order', 'data', 'new', 'other')
GEOM = ('position', 'move', 'decision', 'costly', 'angle', 'rms', 'task_diff')
TESTS = ('gain_a', 'gain_b', 'native_sd', 'unmapped', 'translated',
         'mapped_choice', 'mapped_r2', 'own_choice', 'own_corr',
         'different_move', 'permuted_move', 'latent_width')
NTR, NMAP, NTEST = 256, 768, 2048
Q = NTR+NMAP


def inner(x, y):
    return x.transpose(1, 2) @ y


def moments(x):
    """Remove mean once. U-statistic numerator in centered coordinates."""
    x = (x-x.mean(1, keepdim=True)).contiguous()
    n = x.size(1)
    r = x.square().sum(2).double()
    a = inner(x, x).square().sum((1, 2), dtype=torch.float64)
    term = (r*r).sum(1)*(n/(n-2))
    base = r.sum(1).square()/((n-1)*(n-2))
    norm = a-term+base
    participation = r.sum(1).square()/a.clamp_min(1.e-30)
    return x, r, norm, participation


def cka(ma, mb):
    x, r, a, _ = ma
    y, s, b, _ = mb
    n = x.size(1)
    ab = inner(x, y).square().sum((1, 2), dtype=torch.float64)
    ab -= (r*s).sum(1)*(n/(n-2))
    ab += r.sum(1)*s.sum(1)/((n-1)*(n-2))
    val = ab/(a*b).sqrt()
    valid = (a > 0)&(b > 0)
    return torch.where(valid, val, torch.nan).float()


def cosine(a, b):
    return torch.nn.functional.cosine_similarity(a, b, dim=-1).clamp(-1, 1)


def compare(a, b):
    """Expected match with independent fair coins at ties."""
    return .5+.5*torch.sign(a)*torch.sign(b)


def learner(c, y):
    v = diff(c)
    z, reader = ridge(v[:, :NTR], y[:NTR], v[:, Q:], want_beta=True)
    m = moments(c[:, Q:, 0])
    h = moments(v[:, Q:])
    gain = earn(z, y[Q:]).mean(1)
    return m, h, v, z, reader, gain


def shape_pair(base, other, heavy):
    a, am, x, p, _, gp = base
    b, bm, z, q, _, gq = other
    same = compare(p, q)
    agree = same.mean((1, 2))
    important = (same*heavy).sum((1, 2))/heavy.sum()
    forecast = 1-torch.acos(cosine(p, q)).mean(1)/math.pi
    err = (gp-gq).square().mean(1).sqrt()
    return torch.stack((cka(a, b), cka(am, bm), agree, important,
                        forecast, err, abs(gp-gq).mean(1)), -1)


def transplant(src, dst, y):
    """Fixed reader receives a different code with or without translation."""
    _, _, x, native, weights, _ = src
    z = dst[2]
    zmap = ridge(z[:, NTR:Q], x[:, NTR:Q], z[:, Q:])
    direct = z[:, Q:] @ weights
    reuse = zmap @ weights
    explained = 1-(x[:, Q:]-zmap).square().sum((1, 2))/x[:, Q:].square().sum((1, 2)).clamp_min(1.e-25)
    return torch.stack((earn(direct, y[Q:]).mean((1, 2)),
                        earn(reuse, y[Q:]).mean((1, 2)),
                        compare(reuse, native).mean((1, 2)), explained), -1)


def layer_stats(code, y, heavy, shuffle, own):
    # code = A, I, O, S, B. Cyclic alternative when available.
    residents = [learner(h, y) for h in code]
    base, new = residents[0], residents[-1]
    cross = [v.roll(-1, 0) if isinstance(v, torch.Tensor)
             else tuple(t.roll(-1, 0) for t in v) for v in new]
    cols = [shape_pair(base, other, heavy) for other in (*residents[1:], cross)]
    # A solitary model has no cyclic alternative.
    repeated = len(base[0][0]) == 1
    if repeated:
        cols[-1].fill_(torch.nan)
    board = torch.stack(cols, 1)
    gain_a, gain_b = base[-1], new[-1]
    trans = .5*(transplant(base, new, y)+transplant(new, base, y))
    oma, omb = own
    pre = torch.stack((gain_a.mean(1), gain_b.mean(1),
                       torch.stack([r[-1].mean(1) for r in residents]).std(0)), 1)
    # Same training draws, different reward, diagnostic only.
    moved = tuple(v.roll(-1, 0) for v in base[1])
    distinctive = cka(base[1], moved)
    if repeated:
        distinctive.fill_(torch.nan)
    shuffled = cka(base[1], moments(new[2][:, Q:][:, shuffle]))
    tail = torch.stack((compare(oma, omb).mean((1, 2)),
                        cosine(oma.flatten(1), omb.flatten(1)), distinctive,
                        shuffled, base[1][3].float()), 1)
    return board, torch.cat((pre, trans, tail), 1), torch.stack((gain_a, gain_b), 1)


class Replicate:
    def __init__(self, work, suite, n, k):
        p = Panel(work, suite, n, k)
        self.p = p
        self.arm = Study(p)
        alt = Path(work)/('psecond' if suite == 'pilot' else 'second')/str(n)/str(k)
        with np.load(alt/'rep.npz') as h:
            self.xt = [self.arm.train, tensor(encode(h['y']))]
            b = h['b']
            mu, sd = calibrate(b)
            self.b = [self.arm.basis, tensor((b-mu)/sd)]
            tr, ma, te, self.exclude = retained(p, h['key'])
        sample = np.concatenate([tr, ma, te])
        self.view = self.arm.test[sample]
        self.y = diff(self.arm.reward[sample])[..., :-p.count]
        v = self.y[Q:].abs()
        # Exactly the upper quarter per job, deterministic index tie rule.
        order = torch.argsort(v, dim=0, descending=True, stable=True)
        self.heavy = torch.zeros_like(v).scatter_(0, order[:NTEST//4], 1.)
        self.shuffle = np.random.default_rng(p.sn[8]).permutation(NTEST)
        i, o, _, j, l = p.sn[:5]
        self.factors = ((i, o, 0), (j, o, 0), (i, l, 0), (i, o, 1), (j, l, 1))

    def variants(self):
        cases = list(BASIS)
        for sign in (1, -1):
            names = [('minus_' if sign < 0 else '')+s for s in cases]
            yield names, [(sign*b).permute(2, 0, 1).unsqueeze(-1).contiguous() for b in self.b]
        permutation = np.random.default_rng(self.p.sn[2]).permutation(len(self.b[0]))
        yield ['permuted'], [b[permutation, :, 0][None, ..., None].contiguous() for b in self.b]
        yield ['joint'], [b[None] for b in self.b]

    def run(self, width, names, training, ages, depth=3, make=Class):
        batch = len(names)
        scores, diagnostics, prices = [], [], []
        nets = []
        streams = []
        for init, order, i in self.factors:
            model = make(self.xt[i].size(-1), [width]*depth, batch, training[i].size(-1), init)
            nets.append(model)
            streams.append(fit(model, self.xt[i], training[i], ages, order))
        for step in ages:
            for stream in streams:
                assert next(stream) == step
            data = [net.features(self.view, tuple(range(depth))) for net in nets]
            own = [diff(data[i][0][:, Q:]) for i in (0, -1)]
            chunk = [[], [], []]
            for l in range(depth):
                code = [z[l+1] for z in data]
                packet = layer_stats(code, self.y, self.heavy, self.shuffle, own)
                for part, row in zip(chunk, packet):
                    part.append(row.cpu().numpy())
                del code, packet
            for aggregate, part in zip((scores, diagnostics, prices), chunk):
                aggregate.append(np.stack(part, axis=1))
            del data, own
        for stream in streams:
            assert next(stream, None) is None
        return [np.stack(z, axis=1) for z in (scores, diagnostics, prices)]

    def export(self, width, stages=(512, 2048), depth=3):
        tags, chunks = [], []
        for names, training in self.variants():
            tags.extend(names)
            chunks.append(self.run(width, names, training, stages, depth))
        scores, diags, prices = [np.concatenate(g) for g in zip(*chunks)]
        assert scores.shape[-1] == len(GEOM) and diags.shape[-1] == len(TESTS)
        # Equal before training for the single-output group including permuted.
        anchors = []
        for output in (1, len(BASIS)):
            model = [Class(self.view.size(-1), [width]*depth, 1, output, j[0])
                     for j in (self.factors[0], self.factors[-1])]
            h = [net.features(self.view, tuple(range(depth))) for net in model]
            anchors.append(np.stack([
                shape_pair(*[learner(v[l+1], self.y) for v in h], self.heavy).cpu().numpy()[0]
                for l in range(depth)]))
        np.savez(self.p.dest/f'stable{width}.npz', scores=scores, diagnostics=diags,
                 prices=prices, tags=tags, ages=stages, random=anchors, excluded=self.exclude)


if __name__ == '__main__':
    work, suite, widths, *jobs = sys.argv[1:]
    for job in jobs:
        n, k = divmod(int(job), 1000)
        t = time.time()
        r = Replicate(work, suite, n, k)
        for width in map(int, widths.split(',')):
            r.export(width)
            print(n, k, width, round(time.time()-t, 2), flush=True)
