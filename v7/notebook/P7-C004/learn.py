"""Batched independent teachers and paired ridge students. P7-C004."""
import os
os.environ.setdefault("CUBLAS_WORKSPACE_CONFIG", ":4096:8")
import numpy as np
import torch
from math import sqrt

DEVICE = 'cuda' if torch.cuda.is_available() and not os.getenv('P7_CPU') else 'cpu'
torch.set_num_threads(1)
torch.use_deterministic_algorithms(True)
torch.backends.cuda.matmul.allow_tf32 = False


def tensor(data, device=DEVICE):
    return torch.as_tensor(data, dtype=torch.float32, device=device)


def diff(x):
    return x[..., 0, :]-x[..., 1, :]


def levels(x):
    return (x[..., 0, :]+x[..., 1, :])*.5


def encode(y):
    """Afterstates with separate player and opponent channels."""
    return np.stack([y == 1, y == -1], -1).reshape(*y.shape[:-2], -1).astype(np.float32)


def raw(x, a, y, b):
    m = y.shape[-1]
    u = np.eye(m*m, dtype=np.float32)[a]
    pos = encode(y)
    change = (y-x[:, None]).reshape(*a.shape, -1).astype(np.float32)
    # Simple designer-provided statistics of the immediate position.
    tactical = b[..., 22:].copy()
    return dict(square=u, cells=pos, delta=change, now=tactical)


def calibrate(b):
    sd = b.std(axis=(0, 1), dtype=np.float64)
    mu = b.mean(axis=(0, 1), dtype=np.float64)
    assert (sd > 1.e-6).all()
    return mu.astype(np.float32), sd.astype(np.float32)


def param(data):
    return torch.nn.Parameter(tensor(data))


class Class:
    """Shared draws, separate affine nets. One scalar reward per teacher
    (or a vector of auxiliary rewards for the joint-label controls).
    """
    def __init__(self, features, widths, batch, outputs, seed, paired=True):
        self.batch = batch
        self.dims = (features, *widths, outputs)
        g = np.random.default_rng(seed)
        self.weights = []
        self.biases = []
        self.parameters = []
        for idx, (m, n) in enumerate(zip(self.dims, self.dims[1:])):
            scale = np.sqrt((1. if idx == len(widths) else 2.) / m)
            shape = (1 if paired else batch, m, n)
            w = g.normal(size=shape).astype(np.float32)*np.float32(scale)
            if paired:
                w = np.repeat(w, batch, axis=0)
            self.weights.append(param(w))
            self.biases.append(param(np.zeros((batch, 1, n), np.float32)))
        self.parameters = [*self.weights, *self.biases]

    def forward(self, x, save=()):
        """Accept a common list, or separate lists for separate teachers."""
        h = x.expand(self.batch, -1, -1) if x.ndim == 2 else x
        hidden = {}
        for i, (w, b) in enumerate(zip(self.weights, self.biases)):
            h = torch.bmm(h, w)+b
            if i < len(self.weights)-1:
                h = h.relu()
                if i in save:
                    hidden[i] = h
        return h, hidden

    def features(self, x, save=(0, 2), limit=4096):
        p = x.reshape(-1, x.shape[-1])
        packs = [[] for _ in range(len(save)+1)]
        with torch.no_grad():
            for z in p.split(limit):
                out, hidden = self.forward(z, save)
                for parts, act in zip(packs, [out]+[hidden[i] for i in save]):
                    parts.append(act)
        return tuple(torch.cat(h, 1).view(self.batch, *x.shape[:-1], -1) for h in packs)

    def export(self):
        return [v.detach().cpu().numpy().copy() for v in self.parameters]

    def assign(self, params):
        assert len(params) == len(self.parameters)
        with torch.no_grad():
            for u, v in zip(self.parameters, params):
                assert u.shape == v.shape
                u.copy_(tensor(v))


def fit(models, x, y, checkpoints, seed, lr=.002, batch=256, weight=.5,
        contrast_scale=None, graph=True, schedule=None):
    """y indexed by teacher, position, arm, output. Minimize squared
    contrast and midpoint errors. One independent Adam per network via
    disjoint parameter blocks. No aggregate clipping or batch stats.
    """
    assert x.ndim in (3, 4) and y.ndim == 4 and x.shape[-2] == y.shape[-2] == 2
    assert y.size(0) == models.batch and x.size(-3) == y.size(1)
    graph = graph and DEVICE == 'cuda'
    optim = torch.optim.Adam(models.parameters, lr=lr, fused=DEVICE == 'cuda',
                             capturable=graph)
    n = x.size(-3)
    gen = np.random.default_rng(seed)
    if schedule is None:
        schedule = gen.integers(n, size=(max(checkpoints), batch))
    indices = torch.as_tensor(schedule, dtype=torch.long, device=DEVICE)
    idx = torch.zeros(batch, dtype=torch.long, device=DEVICE)
    if contrast_scale is None:
        contrast_scale = 1.
    def step():
        optim.zero_grad(set_to_none=True)
        cur = torch.index_select(x, -3, idx)
        yt = torch.index_select(y, 1, idx)
        yp = models.forward(cur.flatten(-3, -2))[0].view_as(yt)
        err = yp-yt
        c = diff(err)/contrast_scale
        value = (1.-weight)*c.square() + weight*levels(err).square()
        value.sum().div(batch*y.size(-1)).backward()
        optim.step()

    # Do the warmup on actual batches, preserving the update count.
    capture_at = 5
    if graph:
        stream = torch.cuda.Stream()
        stream.wait_stream(torch.cuda.current_stream())
        replay = torch.cuda.CUDAGraph()
    for i in range(max(checkpoints)+1):
        if i in checkpoints:
            if graph:
                torch.cuda.current_stream().wait_stream(stream)
            yield i
            if graph:
                stream.wait_stream(torch.cuda.current_stream())
        if i == max(checkpoints):
            return
        if not graph:
            idx.copy_(indices[i])
            step()
            continue
        with torch.cuda.stream(stream):
            idx.copy_(indices[i])
            if i < capture_at:
                step()
            else:
                if i == capture_at:
                    with torch.cuda.graph(replay, stream=stream):
                        step()
                replay.replay()


def ridge(train, label, query, reg=.15, normalize=False, want_beta=False):
    """Fit move differences. reg is a fraction of average per-feature energy.
    Train/query batch × decisions × features. label decisions × jobs.
    """
    dtype = train.dtype
    x = train.double()
    scale = (x.square().mean(1, keepdim=True)+1.e-8).sqrt() if normalize else 1.
    x = x/scale
    penalty = x.square().sum((1, 2), keepdim=True)/x.size(-1)
    penalty = reg*penalty.clamp(min=1.e-12)
    eye = torch.eye(x.size(-1), device=x.device, dtype=x.dtype)
    gram = x.transpose(1, 2)@x + penalty*eye
    rhs = x.transpose(1, 2) @ label.double()
    coef = torch.linalg.solve(gram, rhs) / scale
    predicted = query@coef.to(dtype)
    return (predicted, coef.to(dtype)) if want_beta else predicted


def earn(pred, truth):
    """Gain in prize above a fair coin, splitting tied choices exactly."""
    return .5*torch.sign(pred)*truth
