"""Reversal and trajectory study. Save per-fit records atomically; summaries use paired seeds."""
import sys
from pathlib import Path
from time import perf_counter
import numpy as np
import torch
from routes import *

FIRST = 63100
N = 48
FAMILIES = (('shared.deep', 4), ('shared.deep', 12), ('linear', 4), ('linear', 12))
MARKETS = ('red', 'blue', 'full')
CHECKS = (0, 40, 120, 360, 1080, 1800)


def flip(book, conflict=False):
    alt = 'red' if book == 'blue' else 'blue'
    t = paths(2)
    here, _ = access(2, book)
    there, _ = access(2, alt)
    # Only the first step differs in economic exposure. The last step is covered in both.
    match = here.all(1) & there[:, 1] & ~there[:, 0]
    if conflict:
        match &= table(alt)[t[:, 0], t[:, -1]] & ~table(book)[t[:, 0], t[:, -1]]
    return match


@torch.no_grad()
def trace(net, xref, x):
    """Affine outside readings with unlabeled intercept and relative SVD cutoff."""
    xall = torch.cat([xref, x], 0)
    h = net.e(xall)
    b = len(xref)
    answer = torch.cat([targets(xall), xall[:, :4]+xall[:, 4:]], dim=1).double()
    answer = answer / (5./6.)**.5
    error, sigmas = [], []
    for a in range(-1, 4):
        f = (h if a < 0 else net.trade(h, a)).double()
        f = f - f[:b].mean(0)
        g = answer - answer[:b].mean(0)
        # Index outcomes in the current physical order.
        if a >= 0:
            g = g[:, torch.cat((A ^ a, (A ^ a)+4))]
        u, s, v = torch.linalg.svd(f[:b], full_matrices=False)
        coeff = v.T @ ((u.T @ g[:b]) * torch.where(s > s[0]*1e-4, 1/s, 0.)[:, None])
        error.append((f[b:] @ coeff - g[b:]).square().mean(0))
        sigmas.append(s / s[0])
    return torch.stack(error), torch.stack(sigmas)


def panel(seed, book, kind, width):
    g = torch.Generator().manual_seed(seed + 1340000)
    xref, x = cases(512, g), cases(1024, g)
    rows = {f'l{i}': [] for i in range(4)}
    rows.update(recovery=[], spectrum=[])
    for s, net in train(seed, book, width, kind, steps=CHECKS):
        for i, e in enumerate(errors(net, x)):
            rows[f'l{i}'].append(e.numpy())
        outside, spectrum = trace(net, xref, x)
        rows['recovery'].append(outside.numpy())
        rows['spectrum'].append(spectrum.numpy())
    return {k: np.stack(v) for k,v in rows.items()}


def one(base, seed, family):
    kind, width = FAMILIES[family]
    folder = Path(base) / str(family)
    folder.mkdir(exist_ok=True, parents=True)
    out = folder / f"{seed}.npz"
    if out.exists():
        return
    tick = perf_counter()
    rec = [panel(seed, book, kind, width) for book in MARKETS]
    data = {k: np.stack([z[k] for z in rec]) for k in rec[0]}
    assert all(np.isfinite(v).all() for v in data.values())
    stage = out.with_suffix(".tmp.npz")
    np.savez_compressed(stage, **data)
    stage.replace(out)
    print(seed, kind, width, round(perf_counter()-tick,2), flush=True)


def read(base, family, seeds=range(FIRST, FIRST+N)):
    def get(seed):
        with np.load(Path(base)/str(family)/f"{seed}.npz") as f:
            return dict(f.items())
    rec = [get(seed) for seed in seeds]
    return {k: np.stack([z[k] for z in rec]) for k in rec[0]}


if __name__ == "__main__":
    for seed in range(FIRST, FIRST+N):
        one(sys.argv[1], seed, int(sys.argv[2]))
