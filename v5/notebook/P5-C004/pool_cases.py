"""New public-portfolio draws for the batch test from batch_plan.md."""
from time import perf_counter
import numpy as np
from boards import REF, SEED, cases, cli, goals, scalar, values


def old_only(work, b, data, save=False):
    rng = np.random.default_rng([SEED, b])
    X, _ = data
    order = rng.permutation(len(X))
    W = goals(rng)[:, np.arange(72) % 24 < 16].copy()
    dest = work / f"pool_u{b}.npz"
    if dest.exists():
        z = np.load(dest, allow_pickle=False)
        assert np.array_equal(z['w'], W)
        u = z["u"]
    else:
        u, _ = values(X, W)
        if save:
            np.savez(dest, w=W, u=u)
    assert np.allclose(scalar(X[order[0]], W)[0], u[order[0]], atol=1e-10, rtol=1e-10)
    verdict = u > np.median(u[order[:REF]], axis=0)
    assert verdict.shape == (67557, 48)
    return verdict.astype(float)


if __name__ == "__main__":
    work, blocks = cli()
    data = cases(work)
    for b in blocks:
        t = perf_counter()
        old_only(work, b, data, True)
        print("Cached", b, round(perf_counter()-t, 2), flush=True)
