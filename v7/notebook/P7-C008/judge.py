"""P7-C008 study 6. Shell purchases, reassignment of judgment, and delayed review."""
import argparse
import time
from pathlib import Path
from itertools import product
import numpy as np
import torch
from evidence import child, check_finite, stamp

PREP = ('pooled', 'ordinary', 'silent', 'both', 'asymmetric')
SETTINGS = list(product([.25, .025], [96, 1536], PREP))
# Plan 0 nothing changed, 1 replacement, 2 certificate, 3 both.
X = np.array(list(product(range(2), repeat=4)))
x, y, i, k = (a.astype(float) for a in X.T)
I = x != y
FEATURES = 2. * X - 1.


def world(seed):
    rng = np.random.default_rng(child(seed, 841))
    return rng.uniform(0, .4), rng.uniform(0., 1.)


def targets(d, b, s, prep):
    l = (.8 - d) / (1 - s)
    harm = l * (b + (1 - b) * k)
    if prep == 'asymmetric':
        harm *= (1 - (y > x).astype(float))
    flag = i if prep != 'pooled' else (1 - s)
    return d * x + (.4 - d) * y + I * flag * harm


def archive(seed, rep):
    d, b = world(seed)
    rng = np.random.default_rng(child(seed, 842, rep))
    n = max(a for _, a, _ in SETTINGS)
    r = rng.random((3, n))
    noise = rng.normal(0, .20, n)
    data = []
    for s, m, arm in SETTINGS:
        menu = np.array([0, 2, 3] if arm in PREP[:3] else [0, 1, 2, 3])
        plan = menu[(r[0, :m] * len(menu)).astype(int)]
        record = (r[1, :m] >= s).astype(int)
        power = (r[2, :m] > .5).astype(int) if arm not in PREP[:2] else 1
        idx = 4 * plan + 2 * record + power
        count = np.bincount(idx, minlength=16)
        truth = targets(d, b, s, arm)
        # Pooled equal-price histories are identical even in finite precision.
        if arm == 'pooled':
            snap = np.round(truth, 11)
            truth = snap
        mean = truth + np.bincount(idx, weights=noise[:m], minlength=16) / count.clip(1)
        # No supervision on a missing cell.
        data.append(np.stack([count, np.where(count > 0, mean, 0)]))
    return np.stack(data)


def init(seed, rep, width):
    rng = np.random.default_rng(child(seed, 843, rep, width))
    parms = []
    for a, b in [(4, width), (width, width), (width, 1)]:
        parms.extend([rng.normal(size=(a, b)) / a**.5, rng.normal(0., .15, size=(1, b))])
    return parms


def apply(parts, features):
    u, b, v, c, w, e = parts
    h = torch.tanh(features @ u + b)
    z = torch.tanh(torch.bmm(h, v) + c)
    return (torch.bmm(z, w) + e).squeeze(-1), h, z


def gram(hidden):
    x = hidden.detach().double()
    x = x - x.mean(1, keepdim=True)
    g = torch.bmm(x, x.transpose(1, 2)).flatten(1)
    return (g / g.norm(dim=1, keepdim=True)).cpu().numpy().astype('f')


def fit(seeds, archive_data, rep, width, steps, device='cuda'):
    def ten(a):
        return torch.as_tensor(a, dtype=torch.float32, device=device)
    f = ten(FEATURES)
    parts = [ten(np.repeat(np.stack(group), len(SETTINGS), axis=0)).requires_grad_()
             for group in zip(*(init(seed, rep, width) for seed in seeds))]
    mass, target = (ten(q) for q in archive_data.reshape(-1, 2, 16).transpose(1, 0, 2))
    mass = mass / mass.sum(1, keepdim=True)
    opt = torch.optim.Adam(parts, .017, foreach=False)
    for t in range(steps + 1):
        pred, h, z = apply(parts, f)
        if t == steps:
            break
        loss = (mass * (pred - target).square()).sum()
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()
    a = pred.detach().cpu().numpy().reshape(len(seeds), len(SETTINGS), 16)
    g = np.stack([gram(l) for l in (h, z)], axis=1).reshape(
            len(seeds), len(SETTINGS), 2, -1)
    check_finite(a, g)
    return a.astype(float), g


def run(out, start, n, batch=32):
    torch.use_deterministic_algorithms(True)
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.set_num_threads(1)
    then = time.time()
    for lo in range(start, start + n, batch):
        seeds = np.arange(lo, min(lo + batch, start + n))
        pars = np.array([world(t) for t in seeds])
        # Three replications using independent draws of data and parameters.
        results, cka, stock = [], [], []
        for rep in range(3):
            sample = np.stack([archive(t, rep) for t in seeds])
            stock.append(sample)
            r = []
            for w in (16, 48):
                r.append(fit(seeds, sample, rep, w, 300))
            results.append(np.stack([p for p, g in r], 2))
            cka.append(np.stack([g for p, g in r], 2))
        cka = np.stack(cka, 3).astype(float)
        stability = sum((cka[:, :, :, u] * cka[:, :, :, v]).sum(-1)
                        for u, v in [(0, 1), (0, 2), (1, 2)]) / 3
        stamp(out, f'judge{lo}', seeds=seeds, hidden=stability, par=pars,
              fit=np.stack(results, 3), data=np.stack(stock, 2))
        print(lo, round(time.time() - then, 2), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('out', type=Path)
    parser.add_argument('first', type=int)
    parser.add_argument('n', type=int)
    a = parser.parse_args()
    run(a.out, a.first, a.n)
