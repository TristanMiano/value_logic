"""Execute C009 clinic choices after sealing predictions. No fitting to held-out decisions."""
import sys
from pathlib import Path
import numpy as np
from common import table, check_finite, stamp, grade, register
from clinic import (papers, estate, binary, MEASURES, CONDITIONS, TASKS, ROLES,
                    PREDICTORS, MARGINS, draw, menu)


def bids(seed, n):
    k, x, p, hp, y = papers(seed, n)
    w, h = [], []
    for m in MEASURES:
        price, _, _, new = estate(seed, k, x, hp, y, m)
        w.append(price)
        h.append(new)
    return np.stack(w), np.stack(h)


def deployment(seeds, direct, chart, actual, price=.08):
    # Next buyer either retains its scorer or receives a copy with
    # the seal coefficient negated. It must order without seeing the routing.
    # A and I unchanged on these five comparisons.
    selected = actual[..., :5] < -price
    programmed = direct[:, None, :, None, 0]*np.where(selected, -1., 1.)
    order = programmed > 0.
    routing = np.array([.8, 0., -.8, .8, -.8])
    sealing = .5+routing*(order-.5)
    chosen = np.where(selected, chart[:, None, :, :5, 1, 0], chart[:, None, :, :5, 0, 0])
    assert np.allclose(sealing, chosen) and (programmed != 0.).all()
    benefit = np.where(selected, chart[:, None, :, :5, 1, 1], chart[:, None, :, :5, 0, 1])
    # Independent private first transactions, no training update to any actor.
    u = np.stack([draw(s, 199).random((2, *order.shape[1:])) for s in seeds])
    sealed = 1.*(u[:, 0] < sealing)
    recovered = 1.*(u[:, 1] < benefit)
    kept = chart[:, None, :, :5, 0]
    diff = sealing-kept[..., 0]
    delta = benefit-kept[..., 1]
    realized = recovered - (u[:, 1] < kept[..., 1])-selected*price
    return dict(replaced=selected, request=order, delivery=sealed, recovery=recovered,
                more_seals=diff, more_wins=delta, net=delta-price*selected, realized=realized)


def intervention(w, w2, variance):
    # Price-only challenge from Proposition 189. All marginal prices elicited
    # by binary quotes, including the isolated effect of an active preference
    # obtained by subtracting the corresponding advisory quote.
    def elicit(raw):
        out = binary(raw)
        out[..., 3] = binary(raw[..., 3]+raw[..., 2])-out[..., 2]
        # Activation on the declining disposition changes a and -.5 a*r's unit.
        out[..., 5] = binary(raw[..., 5]-.5*raw[..., 3])+.5*out[..., 3]
        return out
    old, new = elicit(w), elicit(w2)
    e = np.eye(6)[1]
    # Rank-one intervention adds .05 to the variance of recovery only.
    # If c=e, v=Dc=variance*e and h=.05/variance**2 in the paper.
    ratio = .05*new[..., 1]/variance
    residual = old-e+(old-new)/np.maximum(.001, ratio)[..., None]
    scale = np.linalg.norm(residual, axis=-1)
    reject = (ratio <= 0) | (scale > .095)
    inaccurate = np.linalg.norm(old-e, axis=-1)
    return dict(residual=scale, weak=1.*(ratio < .08), ratio=ratio, reject=1.*reject,
                apparent=inaccurate, initial=1.*(inaccurate > .095))


def read(out):
    with np.load(out/'scratch'/'sealed.npz') as f:
        seeds = f['seeds']
        n = int(f['size'])
        pred, cal, reports, chart, direct, settings = (
            f[k] for k in ('pred', 'calibration', 'reports', 'schedule', 'personal', 'conditions'))
    w, w2 = [np.stack(x) for x in zip(*(bids(s, n) for s in seeds))]
    actual = np.einsum('bmrc,brkc->bmrk', w, reports[:, :, :, 0]-reports[:, :, :, 1])
    perfect = np.einsum('bmrc,brkc->bmrk', w, chart[:, :, :, 0]-chart[:, :, :, 1])
    proxy = np.einsum('bmrkc,rc->bmrk', (chart[:, None, :, :, 0]-chart[:, None, :, :, 1]), TASKS)
    check_finite(actual, perfect, proxy)
    metrics = deployment(seeds, direct, chart, actual)
    info = intervention(w, w2, cal[..., -1])
    stamp(out, 'executed', seeds=seeds, actual=actual, perfect=perfect,
          price=w, changed=w2, **metrics, **info)
    return seeds, pred, cal, reports, chart, direct, settings, w, actual, perfect, proxy, metrics, info


def loss(a, b):
    # Disagreement at a signed fee uniform on [-.5, .5].
    return abs(a.clip(-.5, .5)-b.clip(-.5, .5))


def summarize(out, arrays):
    seeds, pred, cal, reports, chart, direct, settings, w, actual, perfect, proxy, metrics, info = arrays
    error = loss(pred, actual[..., None, :])
    srows, crows, frows = [], [], []
    for i, measure in enumerate(MEASURES):
        for j, role in enumerate(ROLES):
            a = (slice(None), i, j)
            srows.append(dict(registry=measure, task=role,
                d=direct[:, j, 0].mean(), per_w=direct[:, j, 1].mean(),
                marginal=w[a][:, 0].mean(), success=w[a][:, 1].mean(), mu=cal[a][:, 4].mean(),
                **{k:v[a].mean() for k, v in info.items()}))
            for t, name in enumerate(CONDITIONS):
                z = actual[a][:, t]
                row = dict(registry=measure, task=role, offer=name, bid=z.mean(),
                           sd=z.std(ddof=1), perfect=perfect[a][:, t].mean(),
                           optimum=proxy[:, 0, j, t].mean(),
                           receipt_error=loss(z, perfect[a][:, t]).mean(),
                           adviser_pred=pred[a][:, 2, t].mean(),
                           higher=(z > .08).mean(), lower=(z < -.08).mean(),
                           positive=(z > .015).mean(), negative=(z < -.015).mean())
                for k, v in metrics.items():
                    row[k] = v[a][:, t].mean() if t < 5 else ''
                crows.append(row)
            for t, name in enumerate(PREDICTORS):
                v = error[a][:, t]
                d = pred[a][:, t]
                z = actual[a]
                frows.append(dict(registry=measure, task=role, model=name, uniform=v.mean(),
                    mae=abs(d-z).mean(), routed=v[:, :5].mean(), same=v[:, 5:].mean(),
                    paid=((z < -.08) != (d < -.08)).mean(),
                    positive=((z > .015) != (d > .015)).mean()))
    table(out, 'clinic_weights', srows)
    table(out, 'clinic_choices', crows)
    table(out, 'clinic_forecasts', frows)


def run(out):
    values = read(out)
    summarize(out, values)
    return values


if __name__ == '__main__':
    run(Path(sys.argv[1]))
