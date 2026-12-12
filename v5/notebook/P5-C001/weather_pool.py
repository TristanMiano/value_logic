"""Post-plan stress test. Pool sparse checks at the level of an entire city.
Usage: python weather_pool.py [local-zip]. P5-C001, Codex (GPT-6.3 Astra).
"""
import sys

import numpy as np

from weather_panel import load, groups, scores, S
from weather_test import pay


def summary(train, test, rng, runs, k, bits):
    x, y, d, v = scores(train)
    n = len(x)
    sample = np.stack([rng.choice(n, k, replace=False) for _ in range(runs)])
    idx = rng.integers(0, len(S), size=(runs, n))  # same draws as weather_test
    xs, ys = x[sample], y[sample]
    # Regress on mean update, mean absolute update, mean later forecast error.
    z = np.stack([xs, abs(xs), ys - xs], -1)
    outcome = np.concatenate([ys[:, :, None], v[sample]], axis=2)
    zbar, truth = z.mean(1), outcome.mean(1)
    cross = np.einsum("rka,rkb->rab", z-zbar[:, None], outcome-truth[:, None])
    cross *= (1/k - 1/n) / (k-1)
    _, y2, _, v2 = scores(test)
    target = np.r_[y2.mean(), v2.mean(0)]

    # The same estimator applied after subtracting the knowable part of the return.
    rem = np.concatenate([(ys - xs)[:, :, None],
                          d[sample] * (ys - xs)[:, :, None]], axis=2)
    if bits:
        # Per-day Horvitz-Thompson estimates of X and |X| from a single change bit.
        receipt = d[np.arange(n)[None, :], idx] * len(S)
        inputs = np.stack([receipt.mean(1), abs(receipt).mean(1)], axis=1)
    else:
        inputs = np.broadcast_to([x.mean(), abs(x).mean()], (runs, 2))
    extra = np.hstack([inputs, zbar[:, 2:]])
    cross_r = np.zeros_like(cross)
    # Forecast-only means measured on the whole training set have zero audit noise.
    cross_r[:, 2, :] = (np.einsum("rk,rkb->rb", (ys-xs)-zbar[:, 2:],
                                   rem-rem.mean(1)[:, None]) * (1/k-1/n) / (k-1))
    contribution = np.r_[x.mean(), (d * (x[:, None] - S)).mean(0)]
    return (zbar, truth, cross, target, extra, rem.mean(1), cross_r, contribution)


def fit(inputs, targets, noise):
    """Per-draw linear prediction with cross-covariance corrected for the
    reuse of the audit sample. Leave each target city out of its own fit.
    """
    n = len(inputs)
    total = n - 1
    # Avoid storing city x city x repetition x price arrays.
    xc = (inputs.sum(0) - inputs) / total
    yc = (targets.sum(0) - targets) / total
    def covariance(x, y, cx, cy):
        prod = np.einsum("ira,irb->irab", x, y)
        return (prod.sum(0) - prod - total * cx[..., None] * cy[..., None, :]) / (total-1)
    xx = covariance(inputs, inputs, xc, xc)
    xy = covariance(inputs, targets, xc, yc) - (noise.sum(0) - noise) / total
    coeff = np.linalg.solve(xx, xy)
    return yc + np.einsum("ira,irab->irb", inputs - xc, coeff)


def analyze(src, lead, runs=256, k=32):
    rng = np.random.Generator(np.random.PCG64(5517))
    entries = [summary(a, b, rng, runs, k, False) for _, a, b in groups(src, lead)]
    z, target, noise, test, ext, rem, noise_r, known = map(np.stack, zip(*entries))
    plain = fit(z, target, noise)
    assisted = fit(ext, rem, noise_r) + known[:, None, :]
    rng = np.random.Generator(np.random.PCG64(5517))
    # Use the same direct pooled target with a better estimate of mean update and size.
    # The other two within-site noise terms are zero for independent receipt assignment.
    bit = np.stack([summary(a, b, rng, runs, k, True)[4] for _, a, b in groups(src, lead)])
    noisy = fit(bit, target, noise * np.array([0, 0, 1])[None, None, :, None])
    print("lead, runs, audits", lead, runs, k)
    returns = {}
    for name, pred in [("sample",target), ("direct",plain), ("bit",noisy), ("full",assisted)]:
        value = pay(pred[:, :, 1:], test[:, None, 1:])
        returns[name] = value
        print(name, "pay, RMS", value.mean().round(4),
              np.sqrt(np.mean((pred[:, :, 0] - test[:, None, 0])**2)).round(4))
    for other in ("bit", "full"):
        delta = returns[other] - returns["direct"]
        print(other, "delta, MC SE, cities better", delta.mean().round(4),
              (delta.mean(0).std(ddof=1)/np.sqrt(runs)).round(4),
              (delta.mean(1) > 0).sum())


if __name__ == "__main__":
    src = load(sys.argv[1] if len(sys.argv) > 1 else None)
    for lead in (4, 2):
        analyze(src, lead)
