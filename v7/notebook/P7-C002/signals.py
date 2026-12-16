"""Competing purchasable decisions, fitted using past schools only."""
import numpy as np
from school import M, gross, baseline, steady
from batch_value import factors

NAMES = ("local", "fixed", "record", "enter", "exit", "joint", "solve", "wait")
# The first three and wait make no fresh inquiry. Enter, exit, joint get one bit.
QUESTIONS = np.linspace(0, M, 31)


def mean(v, a):
    return np.clip(np.sum(v*a)/max(1e-15, a.sum()), 0, M)


def record(x):
    _, p, _ = steady(x)
    return p


def cut_fit(z, v):
    # Even the price at which to ask is chosen from the learning set.
    # Include no-split solution for empty arms and avoid arbitrary orientation.
    hit = (z[:, None] > QUESTIONS).astype(float)
    prior = np.full(len(QUESTIONS), np.clip(v.mean(), 0, M))
    def best(branch):
        n = branch.sum(0)
        return np.clip(np.divide(v@branch, n, out=prior.copy(), where=n>0), 0, M)
    yes, no = best(hit), best(1-hit)
    value = gross(np.where(hit, yes, no), v[:, None]).mean(0)
    j = np.argmax(value.round(13))
    return QUESTIONS[j], no[j], yes[j]


def learn(x):
    l, h, t, v, _ = x.T
    p = record(x)
    prior = np.clip(v.mean(), 0, M)
    by_state = [mean(v, a) if a.sum() else prior for a in (1-p, p)]
    return prior, by_state, [cut_fit(z, v) for z in (l, h, t)]


def act(model, x):
    """Outcomes of every intervention branch. Index the bought arm for feedback."""
    prior, by_state, tests = model
    l, h, t, v, _ = x.T
    p = record(x)
    levels = [M*p, np.full_like(v, prior), (1-p)*by_state[0]+p*by_state[1]]
    for z, (q, no, yes) in zip((l, h, t), tests):
        levels.append(np.where(z > q, yes, no))
    levels += [np.clip(t, 0, M), M*p]
    return np.stack(levels, -1)


def evaluate(model, x, batch=8):
    # Except record and wait, deterministic price cutoffs on many projects.
    # Record uses one old independent stationary decision per whole school.
    cutoff = act(model, x)
    l, h, t, v, _ = x.T
    w, p, s = steady(x)
    u = gross(cutoff, v[:, None])
    u[:, 0] = baseline(x)
    no, yes = model[1]
    u[:, 2] = gross(no, v)*(1-p)+gross(yes, v)*p
    u[:, -1] = u[:, 0]+s*factors(w, batch)[1]
    return u-u[:, :1]


def episode(x, z, batch=8):
    """x, z have axes id, teacher, sign, feature. Return id by sign by policy."""
    results = []
    models = []
    for sign in range(2):
        model = learn(x[..., sign, :].reshape(-1, 5))
        models.append(model)
        trial = z[..., sign, :].reshape(-1, 5)
        results.append(evaluate(model, trial, batch).reshape(*z.shape[:2], -1))
    return models, np.stack(results, 2)
