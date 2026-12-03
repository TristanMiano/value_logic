"""Chronological BRIWECS decision replay. See field_design.md for the fixed design."""

import argparse
from fractions import Fraction as F
import hashlib
from pathlib import Path
from tempfile import gettempdir
from urllib.request import urlretrieve
from zipfile import ZipFile

import numpy as np
import pandas as pd


SOURCE = "https://ndownloader.figshare.com/files/50832927"
DIGEST = "dcf049b9c6e56ec1c9ad21c4b4a086411bd893a28a34a6d64345bbc1a560b375"
DEFAULT = Path(gettempdir()) / "value_logic_w8_c001" / "Briwecs_data.zip"
TRAITS = ["Seedyield", "Crude_protein"]
KEY = ["Year", "Location", "Treatment"]
WEIGHTS = (0, .25, .5, .75, 1)
POLICIES = ("yield title", "two titles", "pooled table", "local table",
            "half local", "earlier judge", "hindsight")


def archive_path():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, nargs="?", default=DEFAULT)
    parser.add_argument("--fetch", action="store_true")
    args = parser.parse_args()
    if args.fetch and not args.archive.exists():
        args.archive.parent.mkdir(parents=True, exist_ok=True)
        urlretrieve(SOURCE, args.archive)
    if not args.archive.is_file():
        parser.error("Supply the original BRIWECS zip or use --fetch.")
    return args.archive


def load_plots(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != DIGEST:
        raise ValueError("BRIWECS archive differs from the specified version.")
    with ZipFile(path) as source:
        with source.open("Briwecs_data/metadata/BRIWECs_cultivar_info.csv") as stream:
            roster = pd.read_csv(stream, encoding="latin1")
        with source.open("Briwecs_data/output/BRIWECS_data_publication.csv") as stream:
            plots = pd.read_csv(stream, sep=";", usecols=["BRISONr"] + KEY + TRAITS)
    plot_means = plots.groupby(KEY + ["BRISONr"])[TRAITS].mean().reset_index()
    design_ids = set(roster.loc[roster.phaseI & roster.phaseII, "BRISONr"])
    matched = plot_means.dropna(subset=TRAITS)
    for year in (2015, 2016, 2017):
        design_ids &= set(matched.loc[matched.Year == year, "BRISONr"])
    ids = sorted(design_ids, key=lambda raw: int(raw.split("_")[-1]))
    names = roster.set_index("BRISONr").loc[ids, "genotype"].to_numpy()
    return plot_means, ids, names


def blocks(plot_means, ids, traits):
    result = {}
    for key, frame in plot_means.groupby(KEY):
        values = frame.set_index("BRISONr").reindex(ids)[traits]
        if values.notna().all().all():
            # Doubled midranks are integers even at exact ties.
            doubled = 2 * (values.rank(method="average") - 1)
            result[key] = doubled.to_numpy(dtype=int)
    return result


def weighted(scores, w):
    return w * scores[:, 0] + (1 - w) * scores[:, 1]


def pick(scores, w, allowed=None):
    if allowed is None:
        return int(np.argmax(weighted(scores, w)))
    best = max(weighted(scores, w)[allowed])
    return min(i for i in allowed if weighted(scores, w)[i] == best)


def estimates(old, key):
    all_scores = np.mean(list(old.values()), axis=0)
    near = [v for k, v in old.items() if k[1:] == key[1:]]
    local = np.mean(near, axis=0) if near else all_scores
    return all_scores, local


def select_judges(train):
    totals = np.zeros((len(WEIGHTS), 2))
    for key, actual in train.items():
        before = {k: v for k, v in train.items() if k[0] != key[0]}
        options = estimates(before, key)
        for j, w in enumerate(WEIGHTS):
            for i, candidate in enumerate(options):
                totals[j, i] += weighted(actual, w)[pick(candidate, w)]
    return totals.argmax(axis=1), totals / len(train)


def envelope(scores):
    """Closed positive-weight support intervals; score twins get the same interval."""
    result = {}
    for i, (yi, pi) in enumerate(scores.tolist()):
        lo, hi = F(0), F(1)
        for yj, pj in scores.tolist():
            slope = (yi - pi) - (yj - pj)
            if slope > 0:
                lo = max(lo, F(pj - pi, slope))
            elif slope < 0:
                hi = min(hi, F(pj - pi, slope))
            elif pi < pj:
                lo, hi = F(1), F(0)
                break
        if lo <= hi:
            result[i] = (lo, hi)
    return result


def replay(train, later, ids, names):
    chosen, validation = select_judges(train)
    units = 2 * (len(ids) - 1)
    print("validation, pooled and local", np.round(validation / units, 4).tolist())
    totals = []
    decisions = []
    hull_cover = []
    old = np.sum(list(train.values()), axis=0)
    hull = envelope(old)
    print("historical support intervals",
          [(names[i], round(float(lo), 4), round(float(hi), 4)) for i, (lo, hi) in hull.items()])
    ends = sorted({pick(old, 0), pick(old, 1)})
    for key, actual in later.items():
        pooled, local = estimates(train, key)
        scores = []
        for j, w in enumerate(WEIGHTS):
            co = pick(pooled, w)
            loc = pick(local, w)
            actions = [pick(pooled, 1), pick(pooled, w, ends), co, loc,
                       pick((pooled + local) / 2, w), (co, loc)[chosen[j]], pick(actual, w)]
            earned = weighted(actual, w)
            scores.append(earned[actions] / units)
            target = earned.max()
            best_kept = max(earned[i] for i in hull)
            hull_cover.append((best_kept == target, (target - best_kept) / units))
            assert co == pick(old, w, sorted(hull))
            decisions.append((key, w, actions))
        totals.append(scores)
    arr = np.array(totals)
    print("policies", POLICIES)
    print("all", np.round(arr.mean(axis=(0, 1)), 5).tolist())
    for j, w in enumerate(WEIGHTS):
        print("yield weight", w, np.round(arr[:, j].mean(axis=0), 5).tolist())
    for year in sorted({k[0] for k in later}):
        mask = np.array([k[0] == year for k in later])
        print("year", year, "# environments", int(mask.sum()),
              np.round(arr[mask].mean(axis=(0, 1)), 5).tolist())
    print("later hindsight winner reachable count and mean regret of earlier hull",
          int(sum(v[0] for v in hull_cover)), len(hull_cover), np.mean([v[1] for v in hull_cover]))
    old_balanced = np.min(old, axis=1)
    full_id = int(old_balanced.argmax())
    hull_id = max(sorted(hull), key=lambda i: old_balanced[i])
    realized = [np.min(a, axis=1) for a in later.values()]
    print("balanced use, past full and hull choices",
          names[full_id], names[hull_id], "later returns",
          float(np.mean([v[full_id] for v in realized]) / units),
          float(np.mean([v[hull_id] for v in realized]) / units),
          "later best", float(np.mean([v.max() for v in realized]) / units))
    return arr, decisions


def main():
    means, ids, names = load_plots(archive_path())
    panel = blocks(means, ids, TRAITS)
    train = {k: v for k, v in panel.items() if k[0] <= 2017}
    later = {k: v for k, v in panel.items() if k[0] >= 2018}
    unmatched = [key for key in later if not any(k[1:] == key[1:] for k in train)]
    print("IDs, earlier and later complete environments", len(ids), len(train), len(later))
    print("later environments without local training", len(unmatched))
    print("trial blocks by year", means.groupby(KEY).size().groupby("Year").size().to_dict())
    replay(train, later, ids, names)
    y_only = blocks(means, ids, ["Seedyield"])
    extra = {k: v for k, v in y_only.items() if k[0] >= 2018 and k not in later}
    if extra:
        prior = np.sum(list(train.values()), axis=0)
        choice = pick(prior, 1)
        print("yield-only extra blocks, same pooled champion",
              len(extra), names[choice],
              np.mean([v[choice, 0] for v in extra.values()]) / (2 * (len(ids) - 1)))


if __name__ == "__main__":
    main()
