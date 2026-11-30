"""Held-out prediction of cyclic order in cross-cultural rhythm reproduction."""

from argparse import ArgumentParser
from hashlib import sha256
from itertools import product
from math import gcd
from pathlib import Path
from zipfile import ZipFile

import numpy as np
import pandas as pd

SHA = "00ad11ee4c4bb8cf3f3b1e8540d37b393b4e05c5e46a86043cdd5aab046c1a1c"
ID = ["group_name", "participant", "trial"]
SEED = ["seed1", "seed2", "seed3"]
END = ["mean_response1", "mean_response2", "mean_response3"]
TEMPLATES = np.array([v for v in product(range(1, 4), repeat=3) if gcd(*v) == 1])


def read_archive(path):
    if sha256(path.read_bytes()).hexdigest() != SHA:
        raise ValueError("Jacoby main archive failed its digest check")
    frames, started = [], 0
    with ZipFile(path) as archive:
        names = sorted(s for s in archive.namelist()
                       if "/RAW/export." in s and s.endswith(".csv") and not s.startswith("__"))
        for name in names:
            with archive.open(name) as stream:
                raw = pd.read_csv(stream, usecols=ID + ["iteration"] + SEED + END)
            started += len(raw[ID].drop_duplicates())
            data = raw[ID + ["iteration"] + SEED + END].drop_duplicates()
            if data.duplicated(ID + ["iteration"]).any():
                raise ValueError("A per-iteration seed or mean response varies across cycles: " + name)
            first = data[data.iteration == 1][ID + SEED]
            last = data[data.iteration == 5][ID + END]
            joined = first.merge(last, on=ID, validate="one_to_one")
            frames.append(joined)
    return pd.concat(frames, ignore_index=True), started


def classify(values, log_distance):
    values = values / values.sum(axis=1, keepdims=True)
    templates = TEMPLATES / TEMPLATES.sum(axis=1, keepdims=True)
    if log_distance:
        values, templates = np.log(values), np.log(templates)
        values -= values.mean(axis=1, keepdims=True)
        templates -= templates.mean(axis=1, keepdims=True)
    distances = ((values[:, None, :] - templates[None, :, :]) ** 2).sum(axis=2)
    ranked = np.argsort(distances, axis=1)
    best = ranked[:, 0]
    ties = np.isclose(distances[np.arange(len(values)), best],
                      distances[np.arange(len(values)), ranked[:, 1]], rtol=1e-12, atol=1e-14)
    labels = np.array(["".join(map(str, sorted(t))) for t in TEMPLATES])[best]
    labels[ties] = "tie"
    a, b, c = values.T
    order = np.sign((a-b) * (b-c) * (c-a)).astype(int)
    return labels, order


def prepare(table, log_distance):
    d = table.copy()
    for prefix, columns in [("seed", SEED), ("end", END)]:
        labels, signs = classify(d[columns].to_numpy(), log_distance)
        d[prefix + "class"], d[prefix + "sign"] = labels, signs
    folds = d[["group_name", "participant"]].drop_duplicates().sort_values(["group_name", "participant"])
    folds["fold"] = folds.groupby("group_name").cumcount() % 2
    return d.merge(folds, on=["group_name", "participant"], validate="many_to_one")


def evaluate(table, log_distance):
    d = prepare(table, log_distance)
    target = d[d.endclass == "123"].copy()
    kept_both = target[target.seedclass == "123"]
    print("metric", "log-ratio" if log_distance else "Euclidean",
          "opportunities", len(target), "both in 123", len(kept_both),
          "same orientation on both", np.mean(kept_both.seedsign == kept_both.endsign))
    print("fractions of tied templates, input and output:",
          (d.seedclass == "tie").mean(), (d.endclass == "tie").mean())

    scores = []
    for (g, fold), held in target.groupby(["group_name", "fold"]):
        elsewhere = target[(target.group_name != g) & (target.fold != fold)]
        local = target[(target.group_name == g) & (target.fold != fold)]
        common = float(np.sign(elsewhere.endsign.mean()))
        home = float(np.sign(local.endsign.mean())) if len(local) else common
        keys = ["seedclass", "seedsign"]
        global_cells = elsewhere.groupby(keys).endsign.mean().to_dict()
        local_cells = local.groupby(keys).endsign.mean().to_dict()
        scored = held[ID].copy()
        predictions = {"fair": np.zeros(len(held)), "seed": held.seedsign,
                       "outside": common, "local": home, "outside_seed": [], "local_seed": []}
        for key in held[keys].itertuples(index=False, name=None):
            p = global_cells.get(key, common)
            predictions["outside_seed"].append(np.sign(p))
            predictions["local_seed"].append(np.sign(local_cells.get(key, p)))
        for name, ps in predictions.items():
            scored[name] = (1 + np.asarray(ps) * held.endsign.to_numpy()) / 2
        scores.append(scored)
    scored = pd.concat(scores)
    measures = [c for c in scored if c not in ID]
    subjects = scored.groupby(ID[:2])[measures].mean()
    groups = subjects.groupby("group_name")[measures].mean()
    full = d[ID].merge(scored, how="left", on=ID, validate="one_to_one").fillna(0)
    all_trials = full.groupby(ID[:2])[measures].mean().groupby("group_name").mean()
    print("scored participants, groups", len(subjects), len(groups))
    print("macro conditional on opportunity:\n", groups.mean().round(5))
    print("macro, pay only on opportunities over all completed trials:\n", all_trials.mean().round(5))
    gap = groups.local_seed - groups.outside_seed
    print("group-conditioned vs common seed cells, improved/tied/worse",
          (gap > 1e-12).sum(), (gap.abs() <= 1e-12).sum(), (gap < -1e-12).sum())


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    args = parser.parse_args()
    data, started = read_archive(args.archive)
    values = data[SEED + END].to_numpy()
    valid = np.isfinite(values).all(axis=1) & (values > 0).all(axis=1)
    print("archived chains, both dates, positive complete:", started, len(data), valid.sum())
    data = data.loc[valid]
    print("participants, groups", len(data[ID[:2]].drop_duplicates()), data.group_name.nunique())
    for log_distance in [False, True]:
        evaluate(data, log_distance)
