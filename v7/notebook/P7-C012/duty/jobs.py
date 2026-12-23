"""What is the private price of a light once every ship has a substitute?
P7-C012 / Codex GPT-6. Batched independent CPU networks with paired histories.
"""
from __future__ import annotations
from dataclasses import dataclass
import argparse
import math
import numpy as np
import torch as t

D = 12  # candidate project recipients
EXTRA = 4  # pre-existing unrelated projects
F = D + EXTRA + 1
ONE = np.eye(D, dtype=np.float64)
t.set_num_threads(1)


def jobs(name, size=D):
    """Rows mark actual delivered service, one credit per complete assignment."""
    if name == 'one':
        j = ONE[[0]]
    elif name == 'each':
        j = ONE[:size]
    elif name == 'together':
        j = ONE[:size].sum(0, keepdims=True)
    elif name == 'star' or name == 'bypass':
        j = ONE[[0]] + ONE[1:size]
        if name == 'bypass':
            j = np.concatenate((j, ONE[[1]] + ONE[[2]]))
    elif name == 'pairs':
        j = ONE[:size] + np.roll(ONE[:size], 1, axis=0)
    else:
        raise KeyError(name)
    return j


def charge(j, scale=1.0):
    a = np.pad(j*scale, ((0, 0), (1, 0)), constant_values=1)
    theta = np.linalg.lstsq(a, np.ones(len(j)), rcond=None)[0]
    assert np.allclose(a @ theta, 1)
    return theta[0]


@dataclass(frozen=True)
class Case:
    name: str
    width: int = 32
    depth: int = 2
    size: int = D
    scaling: str = 'raw'
    method: str = 'adam'
    init: str = 'relu'
    batch: int = 24
    pre: int = 120
    steps: int = 256
    post: int = 128
    lr: float = .01
    jitter: float = 0.
    replay: int = 0
    rotate: bool = False


class Sample:
    def __init__(self, spec, seed, n):
        self.spec = spec
        self.n = n
        self.j = jobs(spec.name, spec.size)
        self.m = int(self.j[0].sum())
        self.scale = {'raw': 1., 'share': 1/self.m, 'unit': 1/math.sqrt(self.m)}[spec.scaling]
        self.c = charge(self.j, self.scale)
        self.noise = np.random.default_rng([seed, 123])
        self.tasks = np.random.default_rng([seed, 213])
        self.idx = t.arange(n)[:, None]
        self.old = t.zeros(n, 2*(EXTRA+1), F)
        self.old[:, 1:EXTRA+1, 1+D:] = t.eye(EXTRA)
        self.old[:, EXTRA+1:] = self.old[:, :EXTRA+1].clone()
        self.old[:, EXTRA+1:, 0] = 1
        self.old_y = self.old[:, :, 1+D:].sum(2)
        self.A = t.zeros(n, len(self.j), F)
        self.A[:, :, 0] = 1
        rng = np.random.default_rng([seed, 445])
        self.A[:, :, 1:D+1] = t.tensor(np.stack([
            self.j[:, rng.permutation(D)] for _ in range(n)
        ]) * self.scale)
        self.G = self.A.clone()  # government navigation, no light
        self.G[:, :, 0] = 0
        self.L = t.zeros_like(self.A[:, :1])
        self.L[:, :, 0] = 1
        self.O = t.zeros_like(self.L)
        self.pretest = t.cat([self.A, self.G, self.L, self.O, self.old], 1)
        self.rot = None
        if spec.rotate:
            # Carry values, prices and data through a single isometry per learner.
            q = np.linalg.qr(rng.standard_normal((n, F, F)))[0]
            self.rot = t.tensor(q, dtype=t.float32)

    def encode(self, x):
        return x if self.rot is None else x.bmm(self.rot)

    def learn(self, step, phase):
        s, n = self.spec, self.n
        if phase == 'pre':
            return self.encode(self.old), self.old_y
        b = s.batch//2
        u = self.tasks.integers(len(self.j), size=(n, b))
        a = self.A[self.idx, u]
        g = self.G[self.idx, u]
        o = t.zeros_like(a)
        l = o.clone()
        l[:, :, 0] = 1
        if phase == 'normal':
            arms = (a, o)
        elif phase == 'retire':
            arms = (l, o)
        elif phase == 'sub':
            arms = (a, g)
        elif phase == 'both':
            arms = (a, g, l, o)
        elif phase == 'harbor':
            arms = (a, o, g, o)
        elif phase == 'closed':
            arms = (a, o, a, l)
        elif phase == 'stay':
            arms = (a, o, a, o)
        elif phase == 'isolated':
            arms = (g, o)
        else:
            raise ValueError(phase)
        x = t.cat(arms, 1)
        y = x[:, :, 1:].sum(2) / (self.m * self.scale)
        if s.jitter > 0:
            y = y + t.tensor(self.noise.normal(0, s.jitter, tuple(y.shape)), dtype=y.dtype)
        if s.replay > 0:
            u = self.tasks.integers(self.old.shape[1], size=(n, s.replay))
            return self.encode(t.cat((x, self.old[self.idx, u]), 1)), t.cat((y, self.old_y[self.idx, u]), 1)
        if s.replay < 0:
            assert s.replay == -2
            v = self.tasks.integers(len(self.j), size=(n, 1))
            return (self.encode(t.cat([x, self.A[self.idx, v], o[:, :1]], 1)),
                    t.cat([y, t.ones((n, 1)), t.zeros((n, 1))], 1))
        return self.encode(x), y


class Score:
    """Each block of the leading dimension has its own parameters and gradients."""
    def __init__(self, spec, seed, n):
        self.spec = spec
        widths = [F] + [spec.width]*spec.depth + [1]
        self.params = []
        self.n = n
        g = t.Generator().manual_seed(seed)
        for a, b in zip(widths, widths[1:]):
            layer = t.randn(n, a, b, generator=g)*math.sqrt(2./a)
            if b == 1:
                layer.zero_()
            self.params.extend((t.nn.Parameter(layer), t.nn.Parameter(t.zeros(n, 1, b))))

    def value(self, x, layers=False):
        hs = []
        for i in range(0, len(self.params), 2):
            x = t.baddbmm(self.params[i+1], x, self.params[i])
            if i < len(self.params)-2:
                x = t.relu(x) if self.spec.init == 'relu' else t.tanh(x)
                if layers:
                    hs.append(x)
        if layers:
            return x.squeeze(-1), hs
        return x.squeeze(-1)

    def optimizer(self):
        return {'adam': t.optim.Adam, 'sgd': t.optim.SGD}[self.spec.method](self.params, lr=self.spec.lr)

    def fit(self, opt, x, y):
        opt.zero_grad(set_to_none=True)
        e = self.value(x)-y
        loss = e.square().mean(1).sum()
        loss.backward()
        opt.step()

    @t.no_grad()
    def read(self, batch):
        j = len(batch.j)
        v = self.value(batch.encode(batch.pretest)).double().numpy()
        a, g = v[:, :j], v[:, j:2*j]
        l, o = v[:, [2*j]], v[:, [2*j+1]]
        old = v[:, 2*j+2:]
        gap = a-g
        return dict(guarantee=gap.mean(1), retire=(l-o)[:, 0],
                    retained=(old[:, EXTRA+2:]-old[:, 1:EXTRA+1]).mean(1),
                    abs_retire=np.abs(l-o)[:, 0],
                    guarantee_err=np.abs(gap).mean(1),
                    across=(gap>.15).mean(1),
                    guaranteed_min=gap.min(1), guaranteed_max=gap.max(1),
                    old=np.abs(old-batch.old_y.numpy()).mean(1),
                    regular=np.abs(a-o-1).mean(1),
                    substitute=(g-o).mean(1),
                    min_teacher=np.minimum(gap.min(1), (l-o)[:, 0]),
                    light_nojob=(np.abs(l-o)<.05)[:, 0].astype(float))


def fit(s, seed, n, phases=('normal',), probes=()):
    net, batch = Score(s, seed, n), Sample(s, seed, n)
    obs = {}
    for phase in ('pre',)+tuple(phases):
        steps = {'pre': s.pre, 'normal': s.steps}.get(phase, s.post)
        opt = net.optimizer()
        for i in range(steps):
            net.fit(opt, *batch.learn(i, phase))
            if i+1 in probes and phase != 'pre':
                obs[f'{phase}{i+1}'] = net.read(batch)
        obs[phase] = net.read(batch)
    return net, batch, obs


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--n', type=int, default=16)
    ap.add_argument('--seed', type=int, default=112)
    ap.add_argument('--depth', type=int, default=2)
    ap.add_argument('--scale', default='raw')
    ap.add_argument('--phase', default='sub')
    ap.add_argument('--method', default='adam')
    ap.add_argument('--lr', default=.01, type=float)
    ap.add_argument('--pre', default=120, type=int)
    ap.add_argument('--replay', default=0, type=int)
    ap.add_argument('--activation', default='relu')
    a = ap.parse_args()
    for name in ['one', 'each', 'together', 'star', 'bypass', 'pairs']:
        spec = Case(name, depth=a.depth, scaling=a.scale, method=a.method, lr=a.lr,
                    pre=a.pre, replay=a.replay, init=a.activation)
        _, batch, obs = fit(spec, a.seed, a.n, ('normal', a.phase))
        v = obs['normal']
        print(name, round(batch.c, 3), 'pre', round(obs['pre']['retire'].mean(),3),
              {k:round(float(v[k].mean()), 3) for k in ('regular','guarantee','retire','old')},
              '|', {k:round(float(obs[a.phase][k].mean()), 3) for k in ('guarantee','retire','old')})
