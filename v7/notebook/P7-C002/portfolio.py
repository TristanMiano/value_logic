"""Predict when to activate reform from a single answer. One learner per objective."""
from dataclasses import dataclass

import numpy as np

from batch_value import factors, settle
from school import baseline, gross, steady, M
from signals import QUESTIONS

NAMES = ("local", "plain", "file", "enter", "exit", "joint", "solve", "wait", "origin")
BASE = .001                    # price to implement a new procedure per use
LIST = np.array([0, 0, 0, .25, .25, .95, 1.80, 0, .25])*BASE
EVIDENCE = np.array([0, 0, 0, 1, 1, 1, 1, 0, 0], bool)
BATCH = 8


def policy(x, weights, overhead=BASE):
    """Learn a cutoff against the alternative of doing nothing, one per feature."""
    v = x[:, 3]
    den = weights.sum(axis=0)
    cut = np.divide(v@weights, den, out=np.zeros_like(den), where=den>0).clip(0, M)
    gain = (gross(cut[None, :], v[:, None])-baseline(x)[:, None]-overhead)*weights
    total = gain.sum(0)
    # -1 indicates no authority purchased. No one sees the answer gratis.
    return np.where(total>1e-10, cut, -1.), np.maximum(total, 0)


def split(x, yes, overhead=BASE):
    pos, hi = policy(x, yes, overhead)
    neg, lo = policy(x, 1.-yes, overhead)
    j = (hi+lo).round(12).argmax()
    return j, neg[j], pos[j]


def center(x, a):
    return split(x, a[:, None].astype(float))[1:]


@dataclass
class Contracts:
    plain: float
    file: tuple
    quotes: list
    origin: tuple
    length: int
    file_quote: float


def file_rate(x, length, quote, floor=0.):
    # Probability that any acceptance in a stationary file exceeds quote.
    # Start the file at its own stationary mixture. A completely frozen
    # historical office begins in retention unless the floor is zero.
    l, h = x[..., 0], x[..., 1]
    a = ((l-floor)/(M-floor)).clip(0, 1)
    b = ((h-floor)/(M-floor)).clip(0, 1)
    p = np.divide(a, 1.-b+a, where=1.-b+a>1.e-12,
                  out=np.full_like(a, 0. if floor else .5))
    q = np.clip((quote-floor)/(M-floor), 0, 1)
    ar, br = np.minimum(a, q), np.minimum(b, q)
    u, v = 1-p, p
    for _ in range(length):
        u, v = u*(1-a)+v*(1-b), u*ar+v*br
    return np.clip(1-u-v, 0, 1)


def fit(x, hidden, length):
    # Plain coordination uses a constant cutoff even if calibration disfavors it.
    plain = np.clip(x[:, 3].mean(), 0, M)
    rate = file_rate(x[:, None, :], length, QUESTIONS[None, :])
    best_index, *file = split(x, rate)
    q = []
    for j in range(3):
        answers = (x[:, j, None] > QUESTIONS).astype(float)
        k, no, yes = split(x, answers)
        q.append((QUESTIONS[k], no, yes))
    return Contracts(plain, tuple(file), q, center(x, hidden), length, QUESTIONS[best_index])


def clients(x, length=1):
    # For A/B schools. This input identifies the original lesson in past records.
    assert x.shape[1:] == (2, 2, 5)
    return [fit(x[:, :, i].reshape(-1, 5), np.tile([0., 1.], len(x)), length) for i in range(2)]


def offers(model, x, hidden, flag):
    # Complete fork for the simulator. Only one response feeds a chosen action.
    shape = x.shape[:-1]+(len(NAMES),)
    candidates = np.full(shape, -1.)
    candidates[..., 1] = model.plain
    candidates[..., 2] = np.where(flag, model.file[1], model.file[0])
    for i, (q, no, yes) in enumerate(model.quotes):
        candidates[..., 3+i] = np.where(x[..., i] > q, yes, no)
    candidates[..., 6] = x[..., 2].clip(0, M)
    candidates[..., 8] = np.where(hidden, model.origin[1], model.origin[0])
    return candidates


def prospective(models, x):
    # Expected unit income relative to the local procedure after authority fee,
    # before information fees, integrating the file bit and deployment prices.
    arms = []
    hidden = np.array([False, True])
    for i, model in enumerate(models):
        z = x[:, :, i]
        w, _, s = steady(z)
        p = file_rate(z, model.length, model.file_quote)
        def profit(flag):
            c = offers(model, z, hidden, flag)
            return np.where(c>=0, gross(c, z[..., 3, None])-baseline(z)[..., None]-BASE, 0.)
        out = profit(False)
        out[..., 2] = (1-p)*out[..., 2]+p*profit(True)[..., 2]
        out[..., 7] = s*factors(w, BATCH)[1]-BASE
        arms.append(out)
    return np.stack(arms, axis=2)


def fresh(models, x, hidden, rng, size=32):
    # x has shape pair x sign x feature. Each customer serves size deployments.
    # A separate file supplies the historical incumbent to the file contract.
    assert size % BATCH == 0
    v = x[..., 3]
    _, p, _ = steady(x)
    assert models[0].length == models[1].length
    flag = rng.random(p.shape) < file_rate(x, models[0].length, np.array([m.file_quote for m in models]))
    start = rng.random(p.shape) < p
    c = M*rng.random((*p.shape, size))
    base, _ = settle(c, x[..., 0], x[..., 1], start)
    ordered = c.reshape(*p.shape, -1, BATCH)
    changes = base.reshape(ordered.shape).sum(-1, keepdims=True)
    wait = (ordered.argsort(-1).argsort(-1)<changes).reshape(c.shape)
    # Batch actions keep the provisional successor state.
    margin = v[..., None]-c
    local = (margin*base).mean(-1)
    levels = np.stack([offers(m, x[:, i], hidden[:, i], flag[:, i])
                       for i, m in enumerate(models)], 1)
    decision = c[..., None, :] < levels[..., None]
    result = (margin[..., None, :]*decision).mean(-1)
    gain = np.where(levels>=0, result-local[..., None]-BASE, 0.)
    gain[..., 7] = (margin*wait).mean(-1)-local-BASE
    return gain, local+x[..., 4], levels>=0
