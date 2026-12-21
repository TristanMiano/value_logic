"""Explore a learning-system explanation of the fourth deal. P7-C009."""
import sys
from pathlib import Path
import numpy as np
import torch
from torch.nn import functional as tn
from common import table, stamp, check_finite
from marks import code, init, gram, sample, world, CASES, roles, prices, disagreement

# 2 offsets x 3 ways of presenting the targets, from the same batches.
ARMS = ('base', 'minus', 'plus', 'biasminus', 'biasplus', 'pair', 'residual')
FUNCTIONS = (torch.tanh, tn.relu, tn.silu)


def trial(seeds, width, rep):
    inputs = np.stack([sample(s, rep)[CASES.index('roles')] for s in seeds])
    assert (inputs[:, 0, [0, 4, 5, 6]] > 0).all()
    n, k = len(seeds), len(ARMS)
    def ten(x):
        return torch.as_tensor(np.asarray(x), device='cuda', dtype=torch.float32)
    m, t = (ten(np.tile(np.repeat(u, k, axis=0), (3, 1)))
            for u in inputs.transpose(1, 0, 2))
    mass = m/m.sum(1, keepdim=True)
    signs = ten(np.tile([0, -1., 1., -1., 1., 0, 0], n*3))[:, None]
    pair = ten(np.tile([0, 0, 0, 0, 0, 1, 0], n*3))[:, None]
    residual = ten(np.tile([0, 0, 0, 0, 0, 0, 1], n*3))[:, None]
    args = [ten(np.tile(np.repeat(np.stack(pack), k, axis=0), (3, 1, 1)))
            for pack in zip(*(init(s, rep, width) for s in seeds))]
    # Alternative architecture learns an unconstrained nonlinear residual on
    # top of a fitted additive skip. Zero output in the residual arm to start.
    a, v, w, z = [t[:, i:i+1] for i in [0, 4, 5, 6]]
    skip = torch.cat([u+q for u in [a, z+a-v, v, z] for q in (a-a, w-v)], 1)
    # Initialize to the well-known additive solution. It already interpolates
    # training data, so residuals cannot improve train fit at this stage.
    args[4] *= (1-residual[:, :, None])
    args[5] *= (1-residual[:, :, None])
    args[5] += ten(np.tile([0, 0, 0, -1, 1, 0, 0], n*3))[:, None, None]
    parts = [p.requires_grad_() for p in args]
    def act(p):
        return torch.cat([fn(block) for fn, block in zip(FUNCTIONS, p.chunk(3))])
    u, b, v, c, w, e = parts
    x = ten(code('roles'))
    opt = torch.optim.Adam(parts, lr=.017, foreach=False)
    for i in range(301):
        h = act(x@u+b)
        l = act(torch.bmm(h, v)+c)
        if i == 0:
            layer = l.detach().cpu().numpy().reshape(3, n, k, 8, width)[:, :, 0]
        costs = (torch.bmm(l, w) + e).squeeze(2) - signs + residual*skip
        if i == 300:
            break
        error = costs-t
        # Subtracting the train-mean residual gives half of pairwise square loss.
        loss = (mass*(error-pair*(mass*error).sum(1, keepdim=True)).square()).sum()
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()
    vals = costs.detach().cpu().numpy().reshape(3, n, k, 4, 2)
    geometry = np.stack([gram(h), gram(l)], 1).reshape(3, n, k, 2, 64)
    # Frozen-feature minimum norm displacement in last-layer weights and
    # output bias. Its sensitivity only depends on the original feature rows.
    phi = np.concatenate([layer, np.ones((*layer.shape[:-1], 1))], -1)
    p = phi[..., [0, 4, 5, 6], :]
    weights = phi@np.linalg.pinv(p)
    target = np.broadcast_to(inputs[None, :, 1, :], (*weights.shape[:2], 8))
    fixed = (weights@target[..., [0, 4, 5, 6], None]).squeeze(-1)
    row = weights.sum(-1)
    check_finite(vals, weights, fixed)
    if not np.isfinite(geometry).all():
        print('degenerate', width, rep, np.argwhere(~np.isfinite(geometry[..., 0])), flush=True)
    return vals.astype(float), geometry.astype(float), fixed, row


def evaluate(keys, width, out, pairs):
    d = np.array([world(s)[0] for s in keys])
    costs, h, base, row = [np.stack(xs, 2) for xs in zip(*pairs)]
    y = (2*d-.8)[None, :, None]
    fam = np.stack([np.full_like(d, .8), np.full_like(d, .4), d], -1)[None, :, None]
    menu = prices(roles(costs, 1.))
    a, stake, bid, keep = menu
    slope = (bid[..., 2]-bid[..., 1])/2
    linear = row[..., 6]-.25*row[..., 2]-.75*row[..., 3]
    a1, a2 = ((h[..., i, :, :]*h[..., j, :, :]).sum(-1) for i, j in [(1, 2), (3, 4)])
    baseline = prices(roles(base.reshape(*base.shape[:-1], 4, 2), 1.))[2]
    fitgap = abs(linear-slope)
    all_rows = []
    for i, name in enumerate(('tanh', 'relu', 'silu')):
        g = h[i]
        cka = sum((g[:, q]*g[:, r]).sum(-1) for q, r in ((0, 1), (0, 2), (1, 2)))/3
        for j, arm in enumerate(ARMS):
            b = bid[i, ..., j]
            all_rows.append(dict(width=width, act=name, arm=arm,
                familiar=disagreement(a[i, ..., j, :], fam[0]).mean(),
                fourth=disagreement(b, y[0]).mean(), bid=b.mean(), stake=stake[i, ..., j].mean(),
                square_error=np.mean((b-y[0])**2), sd=b.std(),
                layer1=np.nanmean(cka[:, j, 0]), layer2=np.nanmean(cka[:, j, 1]),
                excluded=int((~np.isfinite(cka[:, j, 1])).sum()),
                move=np.mean([disagreement(b[:, q], b[:, r])
                              for q, r in ((0, 1), (0, 2), (1, 2))])))
        out.append(dict(width=width, act=name,
            switched=((bid[i, ..., 1] > 0) != (bid[i, ..., 2] > 0)).mean(),
            shifted=disagreement(bid[i, ..., 1], bid[i, ..., 2]).mean(),
            align=disagreement(bid[i, ..., 3], bid[i, ..., 4]).mean(),
            raw_slope=slope[i].mean(), fixed_slope=linear[i].mean(),
            error=fitgap[i].mean(), null=abs(slope[i]).mean(),
            corr=np.corrcoef(linear[i].ravel(), slope[i].ravel())[0, 1],
            fixed=disagreement(baseline[i], y[0]).mean(),
            cka=np.nanmean(a1[i, ..., 1]), aligned_cka=np.nanmean(a2[i, ..., 1])))
    return all_rows


def run(out, first, n):
    torch.use_deterministic_algorithms(True)
    torch.backends.cuda.matmul.allow_tf32 = False
    keys = np.arange(first, first+n)
    results, contrasts = [], []
    for width in (16, 48):
        parts = [trial(chunk, width, rep) for chunk in np.array_split(keys, n//32)
                 for rep in range(3)]
        groups = [[np.concatenate(d, axis=1) for d in zip(*parts[rep::3])] for rep in range(3)]
        results.extend(evaluate(keys, width, contrasts, groups))
    table(out, 'sibling', contrasts)
    table(out, 'sibling_arms', results)


if __name__ == '__main__':
    run(Path(sys.argv[1]), *map(int, sys.argv[2:]))
