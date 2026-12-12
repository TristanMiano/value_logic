"""P5-C001. Linking observations in the replacement market.
Usage: python panel_market.py. Codex (GPT-6.3 Astra).
"""
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
import numpy as np
from scipy.linalg import hadamard

N = 64
REPS = 48


def sign(rng, mean):
    return np.where(2 * rng.random(np.shape(mean)) - 1 < mean, 1., -1.)


def risk(K, estimate):
    return 500 * np.mean((K - np.clip(estimate, -.25, .25))**2)  # per 1000


def clean(a, r):
    # Supply rank and diagonal to every learner for this finite comparison.
    a = (a + a.T) / 2
    np.fill_diagonal(a, .25)
    value, vec = np.linalg.eigh(a)
    ev = np.maximum(value[-r:], 0.)
    top = vec[:, -r:]
    fit = (top * ev) @ top.T
    np.fill_diagonal(fit, .25)
    return fit


def direct(K, t, d, rng):
    # Fresh workers. Independent grade products are signs with these means.
    draws = t // N
    assert t == draws * N
    data = 2 * rng.binomial(draws, (K + 1)/2) / draws - 1
    return risk(K, clean(data, d))


def experiment(U, K, t, b, rng, matrices=False):
    d = U.shape[1]
    num = N * t // b
    assert b * num == N * t
    # Balanced incomplete panels. Randomize the task order independently per round.
    jobs = np.argsort(rng.random((t, N)), axis=1).reshape(num, b)
    coords = rng.integers(0, d, (num, 1))
    direction = rng.choice([-1., 1.], (num, 1))
    old = sign(rng, .5 * direction * U[jobs, coords])
    test = sign(rng, .5 * direction * U[0, coords])  # one shared withheld test
    sigma = rng.choice([-1., 1.], (num, b))
    common = test * sign(rng, np.full((num, 1), .5))
    # When D is shared, the change bit recovers all products, even without Y.
    change = common != sigma * old
    copied = sigma * (1. - 2 * change)
    assert np.array_equal(copied, old * common)
    # With a different review for each label, keep the signed improvement.
    D = test * sign(rng, np.full((num, b), .5))
    gain = (D - sigma * old) * test
    hidden = -sigma * gain

    codes = ((N * jobs[:, :, None]) + jobs[:, None, :]).ravel()
    counts = np.bincount(codes, minlength=N*N)
    def estimate(view):
        weights = (view[:, :, None] * view[:, None, :]).ravel()
        total = np.bincount(codes, weights=weights, minlength=N*N)
        unclean = (total / np.maximum(counts, 1)).reshape(N, N)
        estimate_matrix = clean(unclean, d)
        if matrices:
            return np.clip(estimate_matrix, -.25, .25)
        return risk(K, estimate_matrix)
    return estimate(copied), estimate(hidden)


def rectangle(U, K, t, b, rng):
    """Use complete rectangles, including diagonal entries on distinct trials."""
    c, d = b // 2, U.shape[1]
    l = min(N, max(c, 2 ** int(np.ceil(np.log2(np.sqrt(c*t/2))))))
    m = t * c // (2 * l)
    assert m * 2 * N * l // c == N * t and m > 0
    ref = np.arange(N) if l == N else rng.integers(0, N, l)
    row = np.arange(N).reshape(N//c, c)
    col = ref.reshape(l//c, c)
    shape = (N//c, l//c, c)
    pairs = np.concatenate([np.broadcast_to(row[:, None], shape),
                            np.broadcast_to(col[None, :], shape)], axis=-1)
    jobs = np.broadcast_to(pairs[None, :], (m, N//c, l//c, b))
    h = jobs.shape[:-1] + (1,)
    coords = rng.integers(0, d, size=h)
    direction = rng.choice([-1., 1.], size=h)
    old = sign(rng, .5 * direction * U[jobs, coords])
    test = sign(rng, .5 * direction * U[0, coords])
    sigma = rng.choice([-1., 1.], size=jobs.shape)
    D = test * sign(rng, np.full(jobs.shape, .5))
    Z = -sigma * (D - sigma * old) * test
    rect = np.einsum("mija,mijb->iajb", Z[..., :c], Z[..., c:]).reshape(N, l) / m
    vec, sv, _ = np.linalg.svd(rect, full_matrices=False)
    raw = np.sqrt(N/l) * (vec * sv) @ vec.T
    # When the rectangular case uses all columns, symmetrization is also available.
    refined = clean(rect if l == N else raw, d)
    return risk(K, raw), risk(K, refined)


def study(d, t, seed=184):
    rng = np.random.Generator(np.random.PCG64(seed))
    U = hadamard(N)[:, 1:d+1].astype(float)
    K = .25 * U @ U.T / d
    assert np.isclose(risk(K, 0.), 1000/(32*d))
    out = []
    for _ in range(REPS):
        out.append([direct(K, t, d, rng)]
                   + [v for b in (2, 8, 32, 64) for v in experiment(U, K, t, b, rng)]
                   + [v for b in (8, 64) for v in rectangle(U, K, t, b, rng)])
    values = np.array(out)
    print(f"d={d}, t={t}, ignore={risk(K,0.):.4f}, fresh then pairs for b=2,8,32,64; "
          "raw and refined rectangles b=8,64")
    print("mean", np.round(values.mean(axis=0), 4))
    print("se  ", np.round(values.std(axis=0, ddof=1)/np.sqrt(REPS), 4))
    delta = values[:, :1] - values
    print("difse", np.round(delta.std(axis=0, ddof=1)/np.sqrt(REPS), 4))


if __name__ == "__main__":
    for dimension in (2, 8):
        for load in (64, 256, 1024):
            study(dimension, load)
