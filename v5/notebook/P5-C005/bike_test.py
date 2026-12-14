"""Score the precommitted tables (4cab13dd). Codex (GPT-6) P5-C005.
Floating replay. Cost is in mistakes, all prediction results are fractions.
"""
import json
import sys

import numpy as np
from sklearn.ensemble import RandomForestRegressor

from bike_data import days, col
from bike_market import price, score, dual, onset, clip_price, COST
from bike_freeze import METHODS, NAMES, FILE, TARGETS

RULES = json.loads(FILE.read_text())


def emit(name, *vals):
    print(name, *(str(x) if isinstance(x, str) else "%.6f" % x for x in vals))


def forecast(k, name, label, key):
    return np.array(RULES[str(k)][".".join((name, label, key))][1])


def threshold(d):
    print("moments, weights, optimum, mean estimate, hidden, fifths, exact, job identified thresholds")
    x = np.array([col(d, j) for j in NAMES])
    for label in TARGETS[:2]:
        y = col(d, label)
        cov = (x*(y-y.mean())).mean(axis=1)
        turn = cov[1]/(cov[1]-cov[0])
        emit(label, *cov, turn)
        separate = np.array([clip_price(t[None, :], y, np.ones(1)) for t in x])
        for w in (0., 1/3, turn, .5, 1.):
            weights = [w, 1-w]
            v = onset(x, y, weights)
            emit(label, w, *v[1:], max(0., v[1]-separate@weights))


def readers(old, later):
    print("sample counts: year, dates, work, peak, registered, casual")
    for d in [old[:k] for k in (28, 90, 180, len(old))]+[later]:
        print(d[0].when.year, len(d), *(sum(col(d, name).astype(int))
                                        for name in ("work", "peak", "nreg", "ncas")))
    print("reading, optimal level, contrast, bound at .90, multiplier, .005 bound")
    for name in NAMES:
        p = col(later, name)
        for key, how, bins in METHODS:
            raw, gross, top = price(p, how)
            emit(name, key, "cost of prior, gross and net", raw, gross, top)
            for label in TARGETS:
                y = col(later, label)
                rule = forecast(359, name, label, key)
                best = score(p, y, rule, bins, how)
                val = dual(p, y, rule, bins, how, return_certificate=True)
                fixed = dual(p, y, rule, bins, how, floor=.005) if top >= .005 else np.nan
                emit(name, key, label, *best, *val, fixed)
            y = col(later, "work")
            emit(name, key, "bounds using 28/90/180 days",
                 *(dual(p, y, forecast(k, name, "work", key), bins, how)
                   for k in (28, 90, 180)))


def mse(y, pred):
    return 1-np.mean((y-pred)**2)/y.var()


def inputs(d, fields):
    return np.column_stack([col(d, key) for key in fields])


def fit_direct(old, later, target, fields, forest=False):
    train = inputs(old, fields)
    test = inputs(later, fields)
    y = col(old, target)
    if forest:
        return RandomForestRegressor(n_estimators=400, min_samples_leaf=8,
                    random_state=707, n_jobs=1).fit(train, y).predict(test)
    train = np.column_stack([np.ones(len(old)), train])
    test = np.column_stack([np.ones(len(later)), test])
    return (test@np.linalg.lstsq(train, y, rcond=None)[0]).clip(0., 1.)


def control(old, later):
    cal = ["work"]
    p = [*NAMES]
    print("raw evidence: train mean, calendar, registered, casual, both, both+calendar,"
          " nonlinear both, nonlinear both+calendar")
    for label in TARGETS:
        y = col(later, label)
        def read(fields, tree=False):
            return mse(y, fit_direct(old, later, label, fields, tree))
        emit(label, mse(y, col(old, label).mean()), read(cal),
             *(read([key]) for key in p), read(p), read(p+cal), read(p, True), read(p+cal, True))
        if label == "work":
            continue
        for a in (0, 1):
            past = [r for r in old if r.work == a]
            future = [r for r in later if r.work == a]
            print("stratum", a, len(future), "base, linear, forest")
            z = col(future, label)
            if np.var(z) == 0:
                print(label, "zero test variance")
                continue
            emit(label, mse(z, col(past, label).mean()),
                 *(mse(z, fit_direct(past, future, label, p, tree)) for tree in (False, True)))


def main(archive=None):
    old = days(archive, 2011)
    later = days(archive, 2012)
    threshold(later)
    readers(old, later)
    control(old, later)


if __name__ == "__main__":
    assert __debug__
    main(*sys.argv[1:])
