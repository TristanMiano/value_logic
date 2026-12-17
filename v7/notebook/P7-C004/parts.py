"""Which parts of the judgment travel? Restore the exact original network."""
import os
os.environ['P7_CPU'] = '1'
import sys
from pathlib import Path
import numpy as np
import torch
from learn import tensor, calibrate, Class, diff, fit
from stability import cka, moments, compare
from symmetry import code, responses, price

JOBS = ('raw', 'local')
PARTS = ('hidden', 'output', 'predictable', 'residual', 'random', 'excess')
DIMS = ('board', 'move', 'agree', 'gain', 'A', 'B', 'strength')


def pieces(x, q, labels, seed, batchseed, altseed, multi=True, w=128, age=512):
    # Replay exact fits. Fit a map from the original output to hidden states
    # using only school examples. Its residual annihilates the teacher head.
    target = (labels[None] if multi else
              labels[..., [0, 4, 28]].permute(2, 0, 1).unsqueeze(-1).contiguous())
    m = Class(x.shape[-1], [w]*3, len(target), target.shape[-1], seed)
    for _ in fit(m, x, target, (age,), batchseed):
        pass
    f, h = (a[0] for a in m.features(q, (2,)))
    ftrain, htrain = (a[0] for a in m.features(x, (2,)))
    delta = diff(htrain).double()
    gamma = diff(ftrain).double()
    w0 = m.weights[-1][0].detach().double()
    assert torch.allclose(delta @ w0, gamma, atol=1.e-5, rtol=1.e-4)
    rng = np.random.default_rng(altseed)
    pivot = torch.from_numpy(np.linalg.qr(rng.normal(size=w0.shape))[0])
    def split(g, z, head):
        beta = torch.linalg.lstsq(g, delta, driver='gelsd').solution
        predicted = z.double() @ beta
        difference = h.double()-predicted
        assert (diff(difference)@head).abs().max() < 1.e-4
        return predicted.float(), difference.float()
    level, extra = split(gamma, f, w0)
    random, rem = split(delta @ pivot, h.double() @ pivot, pivot)
    return (h, f, level, extra, random, rem)


def study(work, n, k):
    dest = Path(work)/'paired'/str(n)/str(k)
    s = dict(np.load(dest/'sample.npz'))
    seed = np.random.SeedSequence([20535, n, k]).generate_state(5).tolist()
    y = diff(tensor(s['price']))
    notes = []
    for mode in JOBS:
        x, q = code(s, mode)
        for multi in (True, False):
            pair = []
            for j, key in enumerate(('ba', 'bb')):
                b = s[key]
                mu, sd = calibrate(b)
                labels = tensor((b-mu)/sd)
                pair.append(pieces(x[j], q[j], labels, seed[2*j], seed[2*j+1],
                                   seed[4]+j, multi))
            full = [diff(a[0]).square().sum() for a in pair]
            # All transforms are fixed before considering any student goals.
            for part in zip(*pair):
                for sign in (0, 1):
                    coeff = [p[None] for p in part]
                    a, b = (responses(v, y)[:, sign] for v in coeff)
                    pa, pb = (price(v, y)[0, :-1].mean().item() for v in (a, b))
                    values = [cka(*[moments(u[:, 256:, 0]) for u in coeff]).item(),
                              cka(*[moments(diff(u[:, 256:])) for u in coeff]).item(),
                              compare(a[..., :96], b[..., :96]).mean().item(),
                              .5*(pa+pb), pa, pb,
                              np.mean([float(diff(c).square().sum()/f) for c, f in zip(part, full)])]
                    notes.append(values)
    result = np.array(notes).reshape(2,2,len(PARTS),2,len(DIMS))
    original = np.load(dest/'symmetry.npz')['data'][:, 1, :2, 2, :, 0]
    assert abs(original-result[:, :, 0, :, 3]).max() < .00001, original-result[:, :, 0, :, 3]
    np.save(dest/'parts.npy', result)


if __name__ == '__main__':
    work, *jobs = sys.argv[1:]
    for job in jobs:
        n, k = divmod(int(job), 1000)
        study(work, n, k)
