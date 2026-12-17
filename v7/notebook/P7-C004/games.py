"""Independent decision panels for P7-C004. Bulk arrays live outside Git."""
from pathlib import Path
import sys
import numpy as np
from disc import sample


def regime(n, suite):
    # Size, completion samples, style of the mover and opponent in continuation.
    study = dict(teach=(32768, 4, 0, 0), student=(2304, 12, 0, 0),
                 price=(2048, 12, 0, 0), grade=(6144, 12, 0, 0))
    if suite == 'pilot':
        return {k: (v[0]//2, *v[1:]) for k, v in study.items()}
    if suite == 'basic':
        return study
    if suite == 'shift':
        return {k: (*v[:3], 1 if k != 'teach' else 0) for k, v in study.items()}
    raise ValueError(suite)


def keys(x):
    """Unsigned polynomial code, canonical under D4. Collisions cost data only."""
    n = x.shape[-1]
    x = x.reshape(-1, n, n)
    out = np.full(len(x), np.iinfo(np.uint64).max, dtype=np.uint64)
    powers = np.power(np.uint64(1000033), np.arange(n*n, dtype=np.uint64))
    u = (x+1).astype(np.uint64)
    for i in range(4):
        for board in (u, u[:, :, ::-1]):
            out = np.minimum(out, board.reshape(len(x), -1) @ powers)
        u = np.rot90(u, axes=(1, 2))
    return out


def generate(work, n, block, suite, plan=None, seedbase=670023, limits=None,
             prior=-1, isolate=True):
    dest = Path(work)/suite/str(n)/str(block)
    dest.mkdir(parents=True, exist_ok=True)
    seen = set()
    if plan is None:
        plan = regime(n, suite)
    if limits is None:
        limits = (3, int(n*n*.64))
    seed = np.random.SeedSequence([seedbase, *map(ord, suite), n, block])
    for part, (count, r, own, other) in plan.items():
        samples, left, rejected = [], count, 0
        for _ in range(64):
            args = (n, left, r, *limits, int(seed.spawn(1)[0].generate_state(1)[0]),
                    own, other, prior)
            x, a, y, z, t, p = sample(*args)
            if isolate:
                idx = np.column_stack([keys(x), keys(y).reshape(-1, 2)])
                take = np.zeros(len(x), bool)
                for j, row in enumerate(idx.tolist()):
                    if seen.isdisjoint(row):
                        seen.update(row)
                        take[j] = True
            else:
                take = np.ones(len(x), bool)
            samples.append(tuple(h[take] for h in (x, a, y, z, t, p)))
            rejected += len(take)-int(take.sum())
            left -= int(take.sum())
            if left == 0:
                break
        assert left == 0
        data = dict(zip('xayztp', (np.concatenate(g) for g in zip(*samples))))
        np.savez(dest/(part+'.npz'), rejected=rejected, **data)
    return dest


if __name__ == '__main__':
    work, suite, *jobs = sys.argv[1:]
    for job in jobs:
        n, k = divmod(int(job), 1000)
        generate(work, n, k, suite)
