"""Frozen joint pass indicator, exact binomial interval and seed-level summaries."""
import argparse
import csv
from pathlib import Path

import numpy as np
from scipy.stats import binomtest, t


def success(d):
    return ((d["rms"] < .003) & (d["mirror_job"] < .005) & (d["gap"] > .06) &
            (d["contrast"] < .10) & (d["ref"] >= .90) & (d["ref"]-d["random"] >= .20))


def read(path):
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
    groups = {}
    for name in dict.fromkeys(row["condition"] for row in rows):
        block = [r for r in rows if r["condition"] == name]
        groups[name] = {k: np.array([float(r[k]) for r in block]) for k in block[0]
                        if k != "condition" and block[0][k] != ""}
        seeds = groups[name]["seed"]
        assert np.unique(seeds).size == len(seeds)
        assert np.array_equal(seeds, next(iter(groups.values()))["seed"])
    return groups


def ci(x):
    m = np.mean(x)
    d = np.std(x, ddof=1)*t.ppf(.975,len(x)-1)/np.sqrt(len(x))
    return np.array([m,m-d,m+d])


def summarize(groups, keys=None):
    for name,d in groups.items():
        n = len(d["seed"])
        print(name, "n", n)
        if "contrast" in d:
            k = int(success(d).sum())
            print("  joint", k, binomtest(k,n).proportion_ci())
            d = {**d, "repair_gain": d["ref"]-d["raw"],
                 "repair_saving": d["raw_loss"]-d["ref_loss"],
                 "size_control_gap": d["ref"]-d["random"],
                 "grid_gap": d["grid_17"]-d["gate_512"]}
        for key in keys or d:
            if key in d and key != "seed":
                print(f"  {key:21}", " ".join(f"{p:.7g}" for p in ci(d[key])))


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("file", nargs="?", default=Path(__file__).with_name("market.csv"))
    p.add_argument("--keys", nargs="+")
    args = p.parse_args()
    summarize(read(args.file),args.keys)
