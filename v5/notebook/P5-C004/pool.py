"""Finite-block calculations and actual encoding. See batch_plan.md."""
from pathlib import Path
from time import perf_counter
import numpy as np
from scipy.special import erf, gammaln
from boards import cli, cases
from pool_cases import old_only

M = 256
STAGES = 24
RUNS = 512
PRICE = .0165
BILL = int(np.log2(M))+1
ARM = ["uniform", "pilot", "smoothed"]
VARIABLE = ["moment2", "kurtosis", "stages", "bits", "bound", "gross", "paid", "net",
            "guaranteed_net", "projected_gain", "raw_gain"]


def constants(n=M):
    step = 1/65536
    x = np.arange(0, 12, step)
    denom = np.sqrt(2)*np.exp(gammaln((n+1)/2)-gammaln(n/2))
    # Left sum above, right sum below. Pad for floating arithmetic.
    hi = (1-erf(x/np.sqrt(2))**n).sum()*step/denom
    tail = 2*n*np.exp(-72)/np.sqrt(2*np.pi)
    lower = hi - step/denom - 1e-9
    upper = hi + tail/denom + 1e-9
    return float(lower), float(upper)


def params(scores, eta, upper):
    variance = np.mean(scores**2)
    kurt = np.mean(scores**4)/variance**2
    ell = np.sqrt(M*variance)*max(0, 1-(kurt-1)/(2*M))
    ratio = (1-upper)*np.sqrt(1+eta**2) + upper*(1-eta)
    t = np.arange(0, STAGES+1)
    amps = eta*ell*ratio**t[:-1]
    saved = np.cumsum(np.r_[0., amps**2])/M
    cost = t*BILL/M*PRICE
    s = np.argmax(saved-cost)
    return amps, int(s), variance, kurt, saved[s], cost[s]


def rotation(rng):
    q, r = np.linalg.qr(rng.standard_normal((M, M)))
    out = q * np.sign(np.diag(r))[None, :]
    assert np.max(abs(out.T @ out - np.eye(M))) < 1e-10
    return out


def principal(X, demand):
    z = np.sqrt(demand)
    cov = (X.T @ X)/len(X)
    _, vec = np.linalg.eigh(z[:, None]*cov*z[None, :])
    # Express the score as a functional of the original equal-weight vectors.
    v = z * vec[:, -1]
    v /= np.linalg.norm(v)
    return v


def simulate(X, baseline, v, ix, rotations, amps):
    scores = X @ v
    batch = scores[ix]
    out = np.zeros_like(batch)
    messages = []
    for t, q in zip(amps, rotations):
        f = (batch-out) @ q
        best = np.argmax(np.abs(f), axis=1)
        sgn = f[np.arange(RUNS), best] < 0
        messages.append((best + M*sgn).astype(int))
        out += t * q[:, best].T * np.where(sgn, -1, 1)[:, None]
    # Independent receiver uses only the billed integers, public amplitudes,
    # rotations, the goal direction and the prior means.
    z = np.zeros_like(batch)
    for t, q, msg in zip(amps, rotations, messages):
        assert (msg >= 0).all() and (msg < 2**BILL).all()
        z += t * q.T[msg % M] * np.where(msg >= M, -1, 1)[:, None]
    assert np.allclose(z, out)
    g = (2*batch*z - z*z).mean()
    # Evaluate all 48 probabilities separately after clipping.
    pred = np.sqrt(len(v))*z.reshape(-1, 1)*v[None, :]
    centered = np.clip(baseline[None, :]+pred, 0., 1.) - baseline[None, :]
    actual = np.sqrt(len(v))*X[ix.ravel()]
    raw_gain = (pred*(2*actual-pred)).mean()
    clipped = (centered*(2*actual-centered)).mean()
    assert abs(raw_gain-g) < 1e-10 and clipped >= raw_gain - 1e-10
    return clipped, g, raw_gain


def entropy(answers):
    packed = np.packbits(answers.astype(np.uint8), axis=1)
    p = np.unique(packed, axis=0, return_counts=True)[1]/len(packed)
    return -np.dot(p, np.log2(p))


def run(work, b, data, brackets):
    start = perf_counter()
    Y = old_only(work, b, data)
    baseline = Y.mean(axis=0)
    X = np.ascontiguousarray((Y-baseline[None, :])/np.sqrt(Y.shape[1]))
    raw = np.mean(baseline*(1-baseline))
    assert abs(np.mean(np.sum(X*X, 1))-raw) < 1e-11
    rng = np.random.default_rng([701943, b])
    pilot = np.bincount(rng.integers(48, size=64), minlength=48)/64
    mix = [np.ones(48)/48, pilot, .25*pilot + .75/48]
    ix = rng.integers(len(Y), size=(RUNS, M))
    Q = []
    rows = []
    for weights in mix:
        v = principal(X, weights)
        amps, s, variance, kurt, gain, cost = params(X @ v, *brackets)
        while len(Q) < s:
            Q.append(rotation(rng))
        actual, proj, numeric = simulate(X, baseline, v, ix, Q, amps[:s])
        rows.append([variance, kurt, s, s*BILL/M, gain, actual, cost, actual-cost,
                     gain-cost, proj, numeric])
    H = entropy(Y)
    # Exact entropy gains assume even the list of all verdicts is stored
    # at its Shannon limit. Both use per-case payment.
    np.savez(work / f'pool{b}.npz', arms=ARM, metrics=VARIABLE, data=rows,
             rate=[raw, H, raw-PRICE*H, raw-PRICE*np.log2(len(Y))],
             bracket=brackets, price=PRICE, pilot=pilot)
    print("test", b, round(perf_counter()-start, 2), flush=True)


if __name__ == "__main__":
    work, blocks = cli()
    data = cases(work)
    br = constants()
    for b in blocks:
        run(work, b, data, br)
