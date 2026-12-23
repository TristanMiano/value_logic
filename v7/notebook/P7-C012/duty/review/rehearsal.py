"""Balanced extra examples in the first panel. Post hoc, same 20 blocks."""
import argparse
from copy import deepcopy
from pathlib import Path

import numpy as np
import torch as t
from scipy.stats import t as student

from check import N, TOL, read, save
from jobs import Case, Score, Sample
import panel


def locked():
    rows = read("paired")
    for r in read("contrasts"):
        x = np.array([float(z[r["test"]]) for z in rows])
        half = student.ppf(1-.025/10, 19)*x.std(ddof=1)/np.sqrt(20)
        assert x.mean()-half > float(r["threshold"])
        assert np.max(abs(np.array([x.mean(), x.mean()-half, x.mean()+half]) -
                          [float(r[k]) for k in ("mean", "lower", "upper")])) < TOL
    data, _ = panel.block(3102100, N)
    for k, val, _ in panel.tests(data):
        assert abs(float(rows[0][k]) - val) < TOL


def trial(seed):
    batch = Sample(Case("each"), seed, N)
    net = Score(batch.spec, seed, N)
    opt = net.optimizer()
    for _ in range(120):
        net.fit(opt, batch.old, batch.old_y)
    rng = np.random.default_rng([seed, 5538])
    stream = []
    ids = batch.idx[:, 0]
    for j in range(256):
        x, y = batch.learn(j, "normal")
        new, old, lamp, empty = rng.integers([12, 4, 2, 2], size=(N, 4)).T
        success = {"new": batch.A[ids, new], "old": batch.old[ids, old+1+5*lamp]}
        null = {"dark": batch.O[:, 0], "random": batch.old[ids, 5*empty]}
        stream.append((x, t.cat([y, t.ones(N, 1), t.zeros(N, 1)], 1), success, null))
    out = dict(seed=seed)
    for job in ("new", "old"):
        for status in ("dark", "random"):
            copy = deepcopy(net)
            opt = copy.optimizer()
            for x, y, success, null in stream:
                z = t.cat([x, success[job][:, None], null[status][:, None]], 1)
                copy.fit(opt, z, y)
            out[job+"_"+status] = copy.read(batch)["retire"].mean()
    return out


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("out", type=Path)
    root = p.parse_args().out
    root.mkdir(exist_ok=True, parents=True)
    locked()
    rows = [trial(i) for i in range(3102100, 3102120)]
    save(root, "balance", rows)
    for key in rows[0]:
        if key != "seed":
            print(key, np.mean([r[key] for r in rows]))
