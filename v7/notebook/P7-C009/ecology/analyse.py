"""Reduce to 128 paired totals, plus secondary profiles. No fitting or resampling."""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import t

CUTS = dict(correct=.8, persistence=.85, reversal=.55, gross=.035, net=.015,
            sacrifice=.025, renewal=.7, thin=.08, common=.004, facts=.004,
            raw=.025, enroll=.35, displacement=.35, release=.2, behavior=.60, ancestry=.20)
KEYS = dict(teachers=["k", "school"], academy=["k"], offers=["budget", "school", "role"],
            evolution=["kind", "founder", "generation"], beliefs=["scout", "panel"])


def read(path, table):
    df = pd.concat([pd.read_csv(path / str(i) / (table + ".csv"))
                    for i in range(310000, 310128)], ignore_index=True)
    assert df.seed.nunique() == 128
    return df


def write(folder, name, data):
    data.to_csv(folder / (name + ".csv"), index=False, float_format="%.8f", lineterminator="\n")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--src", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    args.out.mkdir(exist_ok=True, parents=True)
    paired = read(args.src, "primary")
    write(args.out, "worlds", paired[["seed", *CUTS]])
    rows = []
    for label, margin in CUTS.items():
        data = paired[label]
        assert len(data) == data.count() == 128
        rev = label == "ancestry"
        half = t.ppf(1 - .025 / len(CUTS), 127) * data.sem()
        mean = data.mean()
        lower, upper = mean - half, mean + half
        status = "pass" if ((upper < margin) if rev else (lower > margin)) else "miss"
        if data.nunique() == 1:
            lower = upper = np.nan
            status = "constant"
        rows.append(dict(test=label, rule=("<" if rev else ">") + str(margin),
                         mean=mean, lo=lower, hi=upper, status=status))
    summary = pd.DataFrame(rows)
    write(args.out, "primary", summary)
    print(summary.to_string(index=False))
    for table, keys in KEYS.items():
        df = read(args.src, table)
        assert (df.groupby(keys).size() == 128).all()
        df = df.drop(columns="seed").groupby(keys, sort=False, as_index=False).mean()
        write(args.out, table, df)


if __name__ == "__main__":
    main()
