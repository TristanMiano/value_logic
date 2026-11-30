"""Same individual's later folds versus the orientation transmitted to offspring."""

from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
import re

import numpy as np
from scipy.io import loadmat


SHA = "8697a668655d1d3cdb5b8058dcc0bf2bd1cec185df5a0aad1389e8819b720c1a"
BASE = "https://lab.debivort.org/neuronal-control-of-locomotor-handedness/"


def blocks(matrix):
    separators = np.flatnonzero(np.isnan(matrix).all(axis=0))
    if not len(separators):
        raise ValueError("No day separator")
    cut = separators[0]
    return matrix[:, :cut], matrix[:, cut + 1:]


def hit(p, y):
    return np.where(p > .5, y, np.where(p < .5, 1 - y, .5))


def loss(p, y):
    return p * p + (1 - 2 * p) * y


def within(matrix):
    first, next_days = blocks(matrix)
    k = np.isfinite(first).sum(axis=1)
    m = np.isfinite(next_days).sum(axis=1)
    r = np.nansum(first, axis=1)
    use = (k > 0) & (m > 0)
    p = r[use] / k[use]
    y = np.nansum(next_days, axis=1)[use] / m[use]
    public = (r.sum() - r[use]) / (k.sum() - k[use])
    shrunk = (r[use] + 5 * public) / (k[use] + 5)
    predictions = [np.full(len(y), .5), public, p, shrunk]
    scores = np.column_stack([hit(z, y) for z in predictions]
                             + [loss(z, y) for z in predictions])
    return use, scores


def main(source):
    if sha256(source.read_bytes()).hexdigest() != SHA:
        raise ValueError("Unexpected Buchanan wing archive")
    data = {k.removeprefix("wingFolding_"): v for k, v in loadmat(source).items()
            if k.startswith("wingFolding_")}
    pool = []
    for name, matrix in data.items():
        mask, scores = within(matrix)
        pool.extend(scores)
        print(name, "rows/paired", len(matrix), mask.sum(),
              "hit: fair, peers, own, shrink; corresponding Brier",
              scores.mean(axis=0).round(4))
    print("Each paired fly is weighted once:")
    print("wing folds, individuals", len(pool), np.mean(pool, axis=0).round(5))

    family_scores = []
    for name, children in data.items():
        family = re.fullmatch(r"(.+)_(\d+)x(\d+)_F1", name)
        if not family:
            continue
        group, i, j = family.groups()
        parents = data[group]
        indices = [int(i) - 1, int(j) - 1]
        rates = np.nanmean(parents, axis=1)
        public = np.delete(rates, indices).mean()
        ancestor = rates[indices].mean()
        y = np.nanmean(children, axis=1)
        predictions = [np.full(len(y), z) for z in (.5, public, ancestor)]
        family_result = [hit(z, y).mean() for z in predictions]
        family_result.extend(loss(z, y).mean() for z in predictions)
        family_scores.append(family_result)
        print("family", name, "n", len(y), "parents", rates[indices], "other parent mean",
              round(public, 4), "offspring mean", round(y.mean(), 4),
              "fair / base / parent hit & Brier", np.round(family_result, 4))
    print("equal-family means", np.mean(family_scores, axis=0).round(5))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    main(parser.parse_args().archive)
