"""Price information about a community on the inventory and the cyclic-order tasks."""

from argparse import ArgumentParser
from pathlib import Path

import numpy as np
import pandas as pd

from rhythms import END, ID, SEED, prepare, read_archive


def cells(frame, field, labels):
    counts = {}
    for key, subset in frame.groupby(["seedclass", "seedsign"]):
        counts[key] = subset[field].value_counts().reindex(labels, fill_value=0).to_numpy()
    counts[None] = frame[field].value_counts().reindex(labels, fill_value=0).to_numpy()
    return counts


def scores(prob, truth):
    hit = prob == prob.max(axis=1)[:, None]
    correct = prob[np.arange(len(truth)), truth]
    return (hit[np.arange(len(truth)), truth] / hit.sum(axis=1),
            (prob ** 2).sum(axis=1) - 2 * correct + 1,
            -np.log2(correct))


def compare(data, field):
    labels = sorted(data[field].unique())
    result = []
    for (group, fold), held in data.groupby(["group_name", "fold"]):
        train = data[data.fold != fold]
        outside = cells(train[train.group_name != group], field, labels)
        local = cells(train[train.group_name == group], field, labels)
        holder = held[ID].copy()
        truth = np.searchsorted(labels, held[field])
        for conditioned in [False, True]:
            keys = list(held[["seedclass", "seedsign"]].itertuples(index=False, name=None))
            if not conditioned:
                keys = [None] * len(keys)
            for prior in [5, 20, 100, np.inf]:
                models = {}
                for key in set(keys):
                    c = outside.get(key, outside[None]) + 1
                    base = c / c.sum()
                    lc = local.get(key, np.zeros(len(labels)))
                    models[key] = (base if np.isinf(prior)
                                   else (prior * base + lc) / (prior + lc.sum()))
                probabilities = np.array([models[key] for key in keys])
                vals = scores(probabilities, truth)
                for metric, v in zip(["hit", "brier", "bits"], vals):
                    holder[f"{conditioned}_{prior}_{metric}"] = v
        result.append(holder)
    joined = pd.concat(result)
    by_group = joined.drop(columns="trial").groupby(ID[:2]).mean().groupby("group_name").mean()
    aggregate = by_group.mean()
    for cond in [False, True]:
        for prior in [5, 20, 100, np.inf]:
            print(field, "with seed", cond, "local strength", prior,
                  [round(float(aggregate[f"{cond}_{prior}_{m}"]), 5)
                   for m in ["hit", "brier", "bits"]])
    for metric in ["hit", "brier", "bits"]:
        gap = by_group[f"True_20_{metric}"] - by_group[f"True_inf_{metric}"]
        if metric != "hit":
            gap *= -1
        print(field, metric, "local wins / ties / losses",
              (gap > 1e-12).sum(), (gap.abs() <= 1e-12).sum(), (gap < -1e-12).sum())


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    clean, _ = read_archive(parser.parse_args().archive)
    valid = np.isfinite(clean[SEED + END]).all(axis=1) & (clean[SEED + END] > 0).all(axis=1)
    data = prepare(clean.loc[valid], False)
    compare(data, "endclass")
    compare(data[data.endclass == "123"], "endsign")
