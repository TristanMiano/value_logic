"""P7-C008. Competing purposes and their unseen pupils, using C007 game values."""
import sys
import time
from pathlib import Path

import numpy as np

from evidence import child, check_finite, stamp
from teach import Cued, stats, read, folder
from learn import torch, fit, tensor, diff, ridge
from pupils import clients, agree, ucka, score
from later import ENDS


TASKS = ENDS[:8]
POLICIES = ('for', 'against', 'both', 'blind', 'mean', 'dual')
SCHOOLS = tuple(h + '_' + k for h in POLICIES for k in TASKS)
L, Q = 256, 2048
SIZE, WIDTH = 18, 64
COUNT = len(SCHOOLS)
METRICS = ('board', 'move', 'agreement', 'stakes', 'gain', 'distance', 'resample',
           'sham', 'left', 'right')
HELD = ('hold', 'plain', 'deeper')


def feature(net, x, s, layers):
    rows = torch.cat([x, torch.full_like(x[..., :1], s)], -1)
    y, hidden = net.forward(rows.flatten(0, 1), layers)
    values = {k: diff(h.view(COUNT, len(x), 2, -1)) for k, h in hidden.items()}
    return y.view(COUNT, len(x), 2), values, hidden


def signs(seed, n):
    return (1 - 2 * (np.random.default_rng(seed).permutation(n) % 2)).astype(np.float32)


def teach(root, trial, side, budget):
    x, v = read(folder(root, SIZE, trial)/('ab'[side] + '.npz'))
    mu, sd = stats(x, (0, 1), .1)
    init, order, sign, blind = [child(808180, trial, side, i) for i in range(4)]
    cue = signs(sign, len(v))
    hidden = signs(blind, len(v))
    a, b = v[:, :, 1, :8], v[:, :, 2, :8]
    z = np.concatenate([a, b, np.where(cue[:, None, None] > 0, a, b),
                        np.where(hidden[:, None, None] > 0, a, b), (a+b)*.5,
                        np.where(cue[:, None, None] > 0, a, b)], axis=-1)
    target = z.transpose(2, 0, 1)
    center, scale = stats(target, (1, 2), 1.e-5)
    goal = tensor((target - center) / scale).unsqueeze(-1)
    inputs = tensor(np.concatenate([(x-mu)/sd, np.repeat(cue[:, None, None], 2, 1)], 2))
    net = Cued([('clear', 'dual' if k.startswith('dual_') else 'turn') for k in SCHOOLS],
               WIDTH, init)
    for step in fit(net, inputs, goal, (0, budget), order):
        if step == 0:
            initial = net.export()
    state = net.export()
    check_finite(*state)
    return net, (tensor(mu), tensor(sd)), (initial, state)


def pred(f, y, start=0, size=L, alt=Q):
    return ridge(f[:, start:start + size], y[start:start + size], f[:, alt:])


def baseline(x, y):
    t = x[:L]
    z = diff((x - t.mean((0, 1))) / t.std((0, 1), correction=0).clamp_min(.1))
    return torch.stack([score(pred(u[None], y)[0], y[Q:])
                        for u in (z, z[:, -10:])])


def merit(p, q, f, g, x, y):
    same = agree(p, q)
    a, b = score(p, y), score(q, y)
    result = (ucka(f[0], g[0]), ucka(f[1], g[1]), same.mean((1, 2)),
              ((same * y.abs()).sum(1) / y.abs().sum(0).clamp_min(1.e-8)).mean(1),
              .5*(a+b).mean(1), (a-b).abs().mean(1), agree(p, x).mean((1, 2)),
              ucka(f[1], g[1].roll(1, 1)), a.mean(1), b.mean(1))
    return torch.stack(result, -1)


@torch.no_grad()
def evaluate(root, trial, pair, out):
    x, v = read(folder(root, SIZE, trial)/'study.npz')
    x, y = tensor(x), clients(v)
    tests = [y[Q:]]
    for name in HELD:
        h, u = read(folder(root, SIZE, trial)/(name + '.npz'))
        tests.append(clients(u))
        x = torch.cat([x, tensor(h)], 0)
    yall = torch.cat([y[:Q], *tests], 0)
    ends = np.cumsum([0] + [len(z) for z in tests])
    assert len(x) == len(yall)
    oracle = tensor(v[Q:, 0, 1:3, :8] - v[Q:, 1, 1:3, :8])
    labels = oracle.permute(1, 0, 2).repeat(1, 1, len(POLICIES)).permute(0, 2, 1)
    out['direct_truth'] = labels[:, :8].cpu().numpy().copy()
    out['baselines'] = baseline(x[:2*Q], y).cpu().numpy()
    raw = []
    meters, decisions, grades, heldout, alternate = [], [], [], [], []
    parallel = []
    for i, (net, (mu, sd), ps) in enumerate(pair):
        inputs = (x - mu) / sd
        net.assign(ps[0])
        _, f, _ = feature(net, inputs[:2*Q], 1, (2,))
        raw.append(score(pred(f[2][:1], y), y[Q:])[0])
        net.assign(ps[1])
    out['random'] = torch.stack(raw).cpu().numpy()
    for s in (1., -1.):
        h, baseline_heads = [], []
        for net, (mu, sd), _ in pair:
            val, values, full = feature(net, (x - mu) / sd, s, (0, 1, 2))
            h.append([(z.view(COUNT, len(x), 2, -1)[:, Q:2*Q, 0].contiguous(), values[k])
                      for k, z in full.items()])
            baseline_heads.append(val[:, Q:2*Q, 0] - val[:, Q:2*Q, 1])
        decisions.append(torch.stack(baseline_heads))
        cells, results = [], []
        for left, right in zip(*h):
            a, b = left[1], right[1]
            p, q = pred(a, yall), pred(b, yall)
            p0, q0 = p[:, :Q], q[:, :Q]
            cells.append(merit(p0, q0, (left[0], a[:, Q:2*Q]), (right[0], b[:, Q:2*Q]),
                               pred(b[:, :2*Q], y, L), y[Q:]))
            results.append(torch.stack([score(z, y[Q:]) for z in (p0, q0)]))
        # Within-fit similarity of blind to each lesson. Same initialization.
        compare = []
        for f, guess in ((a, p0), (b, q0)):
            h0 = f[:, Q:2*Q].contiguous()
            compare.append(torch.stack([
                ucka(h0, h0[24:32].repeat(len(POLICIES), 1, 1)),
                agree(guess, guess[24:32].repeat(len(POLICIES), 1, 1)).mean((1, 2))], -1))
        parallel.append(torch.stack(compare))
        meters.append(torch.stack(cells))
        grades.append(torch.stack(results))
        heldout.append(torch.stack([torch.stack([score(z[:, u:w], tests[j]) for z in (p, q)])
                                    for j, (u, w) in enumerate(zip(ends, ends[1:]))]))
        # New end-of-game sample with independent pupil training and a larger tuition.
        alternate.append(torch.stack([
            torch.stack([score(pred(z, yall, lo, size)[:, Q:Q*2], tests[1])
                         for z in (a, b)]) for lo, size in [(L, L), (0, Q)]]))
        del h
    d = torch.stack(decisions)
    # [observed sign, fit, school, held offer], [desired sign, school, offer].
    out['compare'] = torch.stack(parallel).cpu().numpy()
    common = labels.mean(0)
    out['public'] = ((d.mean(0).sign()*common).sum(-1) /
                     common.abs().sum(-1).clamp_min(1.e-8)).mean(0).cpu().numpy()
    out['observed'] = d.sign().to(torch.int8).cpu().numpy()
    out['switch'] = (1 - agree(d[0], d[1])).mean((0, -1)).cpu().numpy()
    out['response'] = torch.stack([
        (d.sign() * l).sum(-1) / l.abs().sum(-1).clamp_min(1.e-8) for l in labels
    ]).mean(2).cpu().numpy()
    out['heads_agree'] = agree(d[:, 0], d[:, 1]).mean((0, 2)).cpu().numpy()
    for key, value in zip(('audit', 'marks', 'service', 'alternate'),
                          (meters, grades, heldout, alternate)):
        out[key] = torch.stack(value).cpu().numpy()
    assert np.allclose(out['service'][:, 0], out['marks'][:, -1])
    check_finite(*out.values())


def run(root, dest, trial, budget=2048):
    start = time.perf_counter()
    pair = [teach(root, trial, i, budget) for i in range(2)]
    elapsed = round(time.perf_counter()-start, 3)
    row = dict(trial=trial, steps=budget, n=SIZE)
    evaluate(root, trial, pair, row)
    # Keep a few fits for independent reconstruction.
    if trial % 10 == 0:
        for j, (_, _, params) in enumerate(pair):
            stamp(dest, f'net{trial}_{j}', **{f'p{k}': w for k, w in enumerate(params[1])})
    stamp(dest, f'school{trial}', **row)
    print(trial, elapsed, round(time.perf_counter()-start, 3), flush=True)


if __name__ == '__main__':
    src, output, first, last, *extra = sys.argv[1:]
    for k in range(int(first), int(last)):
        run(Path(src), Path(output), k, *map(int, extra))
