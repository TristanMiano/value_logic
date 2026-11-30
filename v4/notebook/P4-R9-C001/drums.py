"""Personal versus common predictions on the same pairs of reconstructed drum patterns."""

from argparse import ArgumentParser
from collections import defaultdict
from hashlib import sha256
from itertools import combinations
from pathlib import Path

import numpy as np
import pandas as pd
import rdata

FEATURES = ["Tempo", "Event_Density", "Syncopation"]
DIGEST = "57a713458263242e4045103baaa88a8d345a6029d15d44ab88af6d225906671d"


def read_archive(path):
    if sha256(path.read_bytes()).hexdigest() != DIGEST:
        raise ValueError("Unexpected Senn archive")
    # Some other columns are n by 1 R matrices inside the R data frame.
    constructors = {**rdata.conversion.DEFAULT_CLASS_MAP, "data.frame": lambda obj, attrs: obj}
    raw = rdata.read_rda(path, constructor_dict=constructors)["data"]
    return pd.DataFrame({col: np.asarray(raw[col]).ravel()
                         for col in ["Participant", "Stimulus", "Groove", *FEATURES]})


def same_pairs(frame):
    counts = defaultdict(lambda: np.zeros(3, dtype=int))
    for _, sub in frame.groupby("Participant"):
        ordered = sub.sort_values("Stimulus")
        for (a, left), (b, right) in combinations(zip(ordered.Stimulus, ordered.Groove), 2):
            delta = left - right
            counts[a, b][0 if delta > 1e-12 else 1 if delta < -1e-12 else 2] += 1
    for minimum in [4, 8, 16]:
        pairs = [v for v in counts.values() if v.sum() >= minimum]
        contradicted = sum(v[0] >= 2 and v[1] >= 2 for v in pairs)
        print("same pair rated by at least", minimum, "pairs", len(pairs),
              "at least two independent people each way", contradicted)


def pair_scores(pred, truth):
    left, right = np.triu_indices(len(truth), 1)
    actual = truth[left] - truth[right]
    signs = np.sign(pred[left] - pred[right])
    signed = np.where(abs(actual) > 1e-12, np.sign(actual), 0)
    non_tie = signed != 0
    hits = ((1 + signs[non_tie] * signed[non_tie]) / 2).sum()
    loss = ((abs(actual) - signs * actual) / 2).sum()
    return np.array([hits, non_tie.sum(), loss, len(left)], dtype=float)


def pilots(frame):
    assert not frame.duplicated(["Participant", "Stimulus"]).any()
    features = frame.groupby("Stimulus")[FEATURES]
    assert (features.nunique() == 1).all().all()
    desc = features.first()
    desc.Tempo = np.log(desc.Tempo)
    desc = (desc - desc.mean()) / desc.std(ddof=0)
    ids = np.sort(frame.Participant.unique())
    bands = defaultdict(list)
    for fold, other_ids in enumerate((ids[::2], ids[1::2])):
        other = frame.Participant.isin(other_ids)
        train = frame[other]
        by_track = train.groupby("Stimulus").Groove.agg(["sum", "count"])
        mus = (by_track["sum"] + 5 * train.Groove.mean()) / (by_track["count"] + 5)
        for person, subset in frame[~other].groupby("Participant"):
            if len(subset) < 8:
                continue
            order = sorted(range(len(subset)), key=lambda j:
                           sha256(str(subset.Stimulus.iloc[j]).encode()).digest())
            unit = subset.iloc[order]
            x = desc.loc[unit.Stimulus].to_numpy()
            y = unit.Groove.to_numpy()
            base = unit.Stimulus.map(mus).fillna(train.Groove.mean()).to_numpy()
            halves = np.array_split(np.arange(len(unit)), 2)
            band = 0 if len(unit) < 16 else (1 if len(unit) < 32 else 2)
            for half, (fit, test) in enumerate([halves, halves[::-1]]):
                slopes = {}
                residual = (y - base)[fit]
                for nfeatures in [1, 3]:
                    design = x[fit, :nfeatures] - x[fit, :nfeatures].mean(axis=0)
                    for penalty in [1, 5, 20]:
                        slopes[nfeatures, penalty] = np.linalg.solve(
                            design.T @ design + penalty * np.eye(nfeatures),
                            design.T @ (residual - residual.mean()))
                bands[fold, half, band].append((person, x[test], y[test], base[test], slopes))
    return bands


def assess(frame):
    totals = defaultdict(lambda: defaultdict(lambda: np.zeros(4)))
    for entries in pilots(frame).values():
        entries.sort(key=lambda row: row[0])
        summed = {rule: sum(row[4][rule] for row in entries) for rule in entries[0][4]}
        assert len(entries) > 1
        for i, (person, x, y, base, slopes) in enumerate(entries):
            target = totals[person]
            target["common"] += pair_scores(base, y)
            for (nf, penalty), own in slopes.items():
                rule = (nf, penalty)
                target["own", *rule] += pair_scores(base + x[:, :nf] @ own, y)
                if penalty != 1:
                    pooled = (summed[rule] - own) / (len(entries) - 1)
                    donor = entries[(i + 1) % len(entries)][4][rule]
                    for tag, slope in [("others", pooled), ("other", donor)]:
                        target[tag, *rule] += pair_scores(base + x[:, :nf] @ slope, y)
    results = {}
    for rule in next(iter(totals.values())):
        a = np.array([row[rule] for row in totals.values()])
        score = np.divide(a[:,0], a[:,1], out=np.full(len(a), np.nan), where=a[:,1] > 0)
        regret = a[:,2] / a[:,3]
        results[rule] = score, regret
        print(rule, "people", len(a), "pairs", int(a[:,3].sum()), "directional pairs",
              int(a[:,1].sum()), "people with unequal test ratings", np.isfinite(score).sum(),
              "hit", round(np.nanmean(score), 5), "groove regret", round(regret.mean(), 5))
    for rule in [("own", 1, 5), ("own", 3, 5)]:
        diff = results["common"][1] - results[rule][1]
        print(rule, "improvements/ties/losses per person:", (diff > 1e-10).sum(),
              (abs(diff) <= 1e-10).sum(), (diff < -1e-10).sum())


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    data = read_archive(parser.parse_args().archive)
    print("ratings, participants, stimuli", len(data), data.Participant.nunique(), data.Stimulus.nunique())
    same_pairs(data)
    assess(data)
