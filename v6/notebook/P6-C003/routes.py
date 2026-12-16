"""Four trades and four buyers. P6-C003, Codex (GPT-6). CPU PyTorch."""
from itertools import product
from functools import lru_cache
import numpy as np
import torch
from torch import nn

torch.set_num_threads(1)

# Indices represent the Klein group under XOR. S cycles the nonzero elements.
S = torch.tensor([0, 2, 3, 1])
R = torch.tensor([0, 2, 3, 1])  # inverse of a -> a XOR S[a]
H = 1 - 2 * torch.eye(4)
BOOKS = dict(red=(0, 1), blue=(0, 2), full=(0, 1, 2, 3),
             small=(0,), green=(0, 1, 2), other=(2, 3))
A = torch.arange(4)
EYE = torch.eye(4)
STAMPS = (0, 40, 120, 360, 1080, 2160)
SCALE = 12  # cents of gain lost per unit squared bid error on t=5z


def targets(x):
    """Both sets of tallies are on the [-1,1] scale. t has variance 5/6."""
    return .5 * (x[..., :4] - x[..., 4:8]) @ H


def cases(n, rng):
    return (torch.randint(9, (n, 8), generator=rng).float() - 4.) * .25


def draws(count, batch, seed):
    # Same evidence, direct client and net payment for every assignment.
    gen = torch.Generator().manual_seed(seed + 600000)
    x = cases(count * batch, gen).view(count, batch, 8)
    i, k = torch.randint(4, (2, count, batch), generator=gen)
    u = torch.rand(count, batch, generator=gen)
    return x, i, k, u


def schedule(k, u, book):
    ds = torch.tensor(BOOKS[book])
    d = ds[(u * len(ds)).long()]
    a = R[k ^ d]
    return a, k ^ a


def table(book):
    return (S[:, None] ^ A[None, :])[..., None].eq(torch.tensor(BOOKS[book])).any(-1)


def collect(t, j):
    return t.gather(-1, j.unsqueeze(-1)).squeeze(-1)


class Trader(nn.Module):
    """Primitive file; one shared interface, one scalar bid at a time."""
    def __init__(self, width=4, kind="linear"):
        super().__init__()
        self.width = width
        self.kind = kind
        self.e = (nn.Linear(8, width, bias=False) if 'deep' not in kind else
                  nn.Sequential(nn.Linear(8, 32), nn.ReLU(), nn.Linear(32, width)))
        self.d = nn.Linear(width, 4, bias='deep' in kind)
        if 'shared' in kind:
            self.f = nn.Sequential(nn.Linear(width+4, 64), nn.ReLU(), nn.Linear(64, width))
        else:
            self.f = nn.Parameter(torch.randn(4, width, width) * (0.65 / np.sqrt(width)))

    def trade(self, h, a):
        if 'shared' in self.kind:
            return self.f(torch.cat((h, EYE[a].expand(*h.shape[:-1], 4)), -1))
        if isinstance(a, int):
            return h @ self.f[a]
        return (h.unsqueeze(-2) @ self.f[a]).squeeze(-2)

    def bid(self, x, i, a, j):
        h = self.e(x)
        return collect(self.d(h), i), collect(self.d(self.trade(h, a)), j)


def train(seed, book, width=4, kind='linear', steps=STAMPS, batch=128, lr=None,
          make=Trader, data=draws, penalty=None):
    torch.manual_seed(seed)
    net = make(width, kind)
    opt = torch.optim.Adam(net.parameters(), lr=(lr or (.006 if 'shared' in kind else .012)))
    x, i, k, u = data(steps[-1], batch, seed)
    a, j = schedule(k, u, book)
    t = targets(x)
    l0, l1 = collect(t, i), collect(t, k)
    for s in range(steps[-1] + 1):
        if s in steps:
            net.eval()
            yield s, net  # consume before taking the next step
            net.train()
        if s == steps[-1]:
            break
        b0, b1 = net.bid(x[s], i[s], a[s], j[s])
        loss = (b0-l0[s]).square().mean() + (b1-l1[s]).square().mean()
        if penalty is not None:
            loss = loss + penalty(net, s, x[s])
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()


@lru_cache(None)
def paths(length):
    return torch.tensor(list(product(range(4), repeat=length+1)))


def suffix(words):
    """Buyer needed just after each trade, and the net primitive bill."""
    b = words[:, -1].clone()
    out = []
    for a in reversed(words[:, :-1].T):
        out.append(b)
        b = b ^ a
    return (torch.stack(out[::-1], dim=1) if out else words[:, :0]), b


def access(length, book):
    w = paths(length)
    j, k = suffix(w)
    ok = table(book)[w[:, :-1], j]
    return ok, k


@torch.no_grad()
def errors(net, x, depth=3, details=False):
    """Per word. First index is the first trade. No outside probe."""
    h = net.e(x)[None]
    t = targets(x)
    output = []
    for m in range(depth+1):
        _, k = suffix(paths(m))
        y = t[:, k]
        pred = net.d(h).transpose(0, 1).reshape(len(x), -1)
        diff = pred - y
        regrets = (pred.clamp(-5., 5.) - y).square().mean(0) * SCALE
        if details:
            output.append((regrets, diff.square().mean(0), (pred * y).mean(0)))
        else:
            output.append(regrets)
        if m < depth:
            h = torch.stack([net.trade(h, a) for a in range(4)], dim=1)
            h = h.flatten(0, 1)
    return output


def summarize(errs, book):
    m = access(1, book)[0].flatten()
    out = dict(direct=float(errs[0].mean()), single=float(errs[1][m].mean()))
    if not m.all():
        out['miss1'] = float(errs[1][~m].mean())
    for n, err in enumerate(errs[2:], 2):
        seen, _ = access(n, book)
        out[f'all{n}'] = float(err.mean())
        out[f'ok{n}'] = float(err[seen.all(1)].mean())
        if not m.all():
            out[f'gap{n}'] = float(err[~seen[:, 0] & seen[:, 1:].all(1)].mean())
    return out
