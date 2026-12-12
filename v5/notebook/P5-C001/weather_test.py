"""Frozen ASA tests and labeled diagnostics for P5-C001, Codex (GPT-6.3 Astra).
Usage: python weather_test.py [local-zip]
Outputs payoffs per 1,000 opportunities. Uses fixed matched city weighting.
"""
import sys

import numpy as np
import pandas as pd

from weather_panel import S, TEST, describe, groups, load, scores


def areas(flip):
    """Transform per-unit change rates, last axis in cost order."""
    left = np.cumsum(flip, axis=-1) - flip / 2
    right = np.cumsum(flip[..., ::-1], axis=-1)[..., ::-1] - flip / 2
    return np.minimum(left, right), np.where(S > 0, right, left)


def median(flip):
    """Median of a piecewise-uniform measure, midpoint across tied gaps."""
    def first(a):
        cum = np.cumsum(a, axis=-1)
        total = cum[..., -1:]
        # Integer counts or probabilities, roundoff may affect a tied interval.
        index = np.argmax(cum >= total / 2 - 1e-11, axis=-1)
        mass = np.take_along_axis(a, index[..., None], axis=-1)[..., 0]
        c = np.take_along_axis(cum, index[..., None], axis=-1)[..., 0]
        frac = (total[..., 0] / 2 - c + mass) / np.maximum(mass, 1e-15)
        return index - 16 + np.clip(frac, 0, 1)
    return (first(flip) - first(flip[..., ::-1])) / 2


def pay(price, value):
    x = np.clip(price, 0, 4)
    return np.mean(x * (value - x / 2) / 4, axis=-1) * 1000


def draw(city, train, test, rng, runs, audits):
    """Return fit inputs, evaluation data and independent test dates."""
    x, y, d, v = scores(train)
    n = len(x)
    x2, y2, d2, v2 = scores(test)
    change = abs(d).mean(0)
    small, side = areas(change)
    assert np.allclose(side, (d * (x[:, None] - S)).mean(0))
    assert np.isclose(np.sum(np.sign(S) * change), x.mean())
    sampled = np.stack([rng.choice(n, audits, replace=False) for _ in range(runs)])
    beta = (y[sampled] - x[sampled]).mean(1)
    direct = v[sampled]
    # One uniformly random threshold, one unsigned change bit, per day.
    offer = rng.integers(0, len(S), size=(runs, n))
    bit = abs(d[np.arange(n)[None, :], offer])
    binned = np.bincount((offer + len(S) * np.arange(runs)[:, None]).ravel(),
                         weights=bit.ravel(), minlength=runs * len(S))
    noisy = binned.reshape(runs, len(S)) * len(S) / n
    small_bit, side_bit = areas(noisy)
    # Sign is known from the threshold's side of the baseline.
    implied = noisy * np.sign(S)
    b = beta[:, None]
    correction = d[sampled] * (y[sampled] - x[sampled])[:, :, None]
    offset = side + b * d.mean(0)
    paired = side + correction.mean(1)

    estimates = dict(
        zero=(0., np.zeros(32)),
        all=(0., np.full(32, 4.)),
        median=(median(change), small),
        directional=(x.mean(), side),
        bit=(median(noisy), small_bit),
        bit_directional=(implied.sum(1), side_bit),
        direct32=(y[sampled].mean(1), direct.mean(1)),
        offset32=(x.mean() + beta, offset),
        bit_offset32=(implied.sum(1) + beta, side_bit + b * implied),
        full=(y.mean(), v.mean(0)),
        # Exploratory. Use forecast errors on changed cases, without a constant bias.
        paired32=(x.mean() + beta, paired),
    )
    variance = dict(direct32=(y[sampled].var(1, ddof=1), direct.var(1, ddof=1)),
                    paired32=((y[sampled] - x[sampled]).var(1, ddof=1),
                              correction.var(1, ddof=1)))
    exact = [np.var(z, ddof=1) * (1 / audits - 1 / n) + (y.mean() - y2.mean()) ** 2
             for z in (y, y - x)]
    return dict(city=city, n=n, estimates=estimates, variance=variance,
                check=exact, actual=y2.mean(), value=v2.mean(0),
                dayvalue=v2, dates=test.Date.to_numpy(), site=train.city.iloc[0])


def fit(data, key):
    return tuple(np.stack(items) for items in zip(*(r["estimates"][key] for r in data)))


def between(z):
    return z.mean(0, keepdims=True)


def pool_methods(estimates, data, audits):
    for key in ("direct32", "full", "median"):
        m, price = estimates[key]
        estimates["pool_" + key] = (between(m), between(price))
    # Exploratory empirical shrinkage. No evaluation data used.
    fpc = np.array([1 / audits - 1 / r["n"] for r in data])[:, None]
    for key in ("direct32", "paired32"):
        var_m, var_p = (np.stack(items) for items in
                        zip(*(r["variance"][key] for r in data)))
        m, price = estimates[key]
        if key == "paired32":
            xm, xp = estimates["directional"]
            m0, p0 = xm[:, None], xp[:, None, :]
        else:
            m0 = p0 = 0.

        def shrink(z, noise):
            ratio = between(noise) / np.maximum(z.var(axis=0, keepdims=True, ddof=1), 1e-14)
            return z + np.clip(ratio, 0., 1.) * (between(z) - z)

        estimates["shrink_" + key] = (
            m0 + shrink(m - m0, fpc * var_m),
            p0 + shrink(price - p0, fpc[:, :, None] * var_p))


def comparison(raw, lead=4, runs=256, audits=32):
    rng = np.random.Generator(np.random.PCG64(5517))
    rows = groups(raw, lead)
    data = [draw(*row, rng, runs, audits) for row in rows]
    estimates = {k: fit(data, k) for k in data[0]["estimates"]}
    pool_methods(estimates, data, audits)
    actual = np.array([r["actual"] for r in data])
    gains = np.stack([r["value"] for r in data])
    estimates["hindsight"] = (actual, gains)
    payoffs, errors, prices = {}, {}, {}
    for name, (m, pr) in estimates.items():
        m = np.asarray(m)
        if m.ndim == 1:
            m, pr = m[:, None], pr[:, None, :]
        assert pr.ndim == 3 and pr.shape[-1] == len(S)
        payoffs[name] = pay(pr, gains[:, None, :])
        errors[name] = (m - actual[:, None]) ** 2
        prices[name] = np.broadcast_to(np.clip(pr, 0, 4), payoffs[name].shape + (len(S),))
    return data, payoffs, errors, prices


def blocks(data, prices):
    """Group by test date across the entire region. Preserve site weights.
    Compute each block's contribution to reported pay, then leave one out.
    """
    dates = np.concatenate([r["dates"] for r in data])
    order = (dates - TEST.to_datetime64()).astype("timedelta64[D]").astype(int) // 28
    # Merge the final day of the year into the last block.
    order = np.minimum(order, 12)
    total = np.concatenate([np.full(len(r["dates"]), 1. / (len(data) * len(r["dates"])))
                            for r in data])
    w = np.bincount(order, weights=total)
    assert np.isclose(w.sum(), 1)
    part = {}
    for key, p in prices.items():
        perday = [np.mean((ps.mean(0) * r["dayvalue"] - (ps ** 2).mean(0) / 2) / 4,
                          axis=1) * 1000 for r, ps in zip(data, p)]
        part[key] = np.bincount(order, weights=np.concatenate(perday) * total)
    return w, part


def report(res):
    data, payoffs, errors, prices = res
    print("method                 net/1000    RMSE    mean paid%    sites net>0")
    for key, p in payoffs.items():
        rmse = np.sqrt(errors[key].mean())
        print(f"{key:22} {p.mean():8.3f} {rmse:8.4f} {25*prices[key].mean():8.3f} "
              f"{(p.mean(1)>0).sum():6d}")
    print("analytic direct, corrected RMSE",
          np.sqrt(np.mean([r["check"] for r in data], axis=0)).round(5))
    w, byblock = blocks(data, prices)
    for key, v in byblock.items():
        assert np.isclose(v.sum(), payoffs[key].mean())
    print("contrasts: net difference, MC SE, sites better, quartiles, "
          "leave-one-block-out range, positive blocks")
    for a, b in [("median", "zero"), ("median", "full"), ("offset32", "median"),
                 ("offset32", "direct32"), ("offset32", "shrink_direct32"),
                 ("bit", "zero"), ("bit_offset32", "direct32"), ("paired32", "offset32"),
                 ("shrink_paired32", "shrink_direct32")]:
        delta = payoffs[a] - payoffs[b]
        d = delta.mean(1)
        mc = delta.mean(0)
        per = byblock[a] - byblock[b]
        rem = (per.sum() - per) / (1 - w)
        print(f"{a}-{b}: {d.mean():.3f} {mc.std()/np.sqrt(len(mc)):.4f} {(d>0).sum()} "
              f"{np.round(np.percentile(d,[25,50,75]),2)} {rem.min():.3f} {rem.max():.3f} "
              f"{(per>0).sum()}/{len(per)}")
    share = byblock["median"] / np.maximum(1e-12, byblock["full"])
    def without(k):
        return byblock[k].sum() - byblock[k]
    f = without("median") / without("full")
    print("share: all, leave-out range, blocks past half",
          (byblock["median"].sum() / byblock["full"].sum()).round(3),
          f.min().round(3), f.max().round(3), (share >= .5).sum())
    print("RMSE wins of offset vs direct32, median, shrink; direct32 vs median",
          *((errors[a].mean(1) < errors[b].mean(1)).sum()
            for a, b in (("offset32", "direct32"), ("offset32", "median"),
                         ("offset32", "shrink_direct32"), ("direct32", "median"))))
    print("audit value, max equal case price for 32 checks over 1000 future jobs",
          (payoffs["offset32"].mean() - payoffs["median"].mean()) / 32)


if __name__ == "__main__":
    source = load(sys.argv[1] if len(sys.argv) > 1 else None)
    for days in (4, 2):
        describe(source, days)
        report(comparison(source, days))
