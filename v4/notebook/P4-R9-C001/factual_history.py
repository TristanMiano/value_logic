"""Formation and correction in two publicly archived Greene et al. samples."""

from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path

import numpy as np
import pandas as pd


SOURCES = {
    "formation_pre.csv": "696aca46baa59feaf6952f4c74c1f57f28fe8860ead11919ee7b4ce1c189d8dc",
    "formation_later.csv": "b75497ecbf76dd416efd2857dc5b0cf5ed317f23a66fc8e6a36c071606032325",
}


def contrast(frame, difference):
    """Equal-weight assigned targets, with separate variances in the four cells."""
    data = frame.assign(outcome=difference)
    stats = data.groupby(["TargetNut", "MisinfoCondition"]).outcome.agg(["mean", "var", "count"])
    effect = np.mean([stats.loc[(t, 1), "mean"] - stats.loc[(t, 2), "mean"] for t in (1, 2)])
    se = .5 * np.sqrt((stats["var"] / stats["count"]).sum())
    return round(float(effect), 4), (round(float(effect - 1.96*se), 4),
                                     round(float(effect + 1.96*se), 4))


def sign(score):
    """Probability of recommending almonds; split a tie."""
    return np.select([score > 1e-10, score < -1e-10], [1., 0.], default=.5)


def decisions(frame, baseline, outcome):
    common = (baseline.sum() - baseline) / (len(baseline) - 1)
    # Per-person differences are almond minus cashew. A warning concerns the assigned item only.
    avoided = np.where(frame.MisinfoCondition == 1, np.where(frame.TargetNut == 1, -1, 1), common)
    change = outcome - baseline
    group = change.groupby([frame.TargetNut, frame.MisinfoCondition])
    others = (group.transform("sum") - change) / (group.transform("size") - 1)
    pooled = (change.sum() - change) / (len(change) - 1)
    policies = [common, avoided, baseline, baseline + pooled, baseline + others]
    tie_rule = np.where(baseline == 0, common, baseline)
    adjusted = sign(baseline + others)
    print("baseline ties / condition update switches on strict baseline / personal then common loss",
          int((baseline == 0).sum()), int(((baseline != 0) & (adjusted != sign(baseline))).sum()),
          round(float((np.maximum(outcome, 0)-sign(tie_rule)*outcome).mean()),4))
    return [round(float((np.maximum(outcome, 0) - sign(score)*outcome).mean()), 4)
            for score in policies]


def coding_bounds(df, time):
    """Sharp plug-in bounds assigning each out-of-range response any legal rating."""
    almond, cashew = df[f"LikeFoods_T{time}_almonds"], df[f"LikeFoods_T{time}_cashews"]
    target = np.where(df.TargetNut == 1, 1, -1)
    baseline = target * (df.LikeFoods_T1_almonds - df.LikeFoods_T1_cashews)
    def side(high):
        # Cell weights in the final contrast are positive in the story group.
        almond_high = (target * np.where(df.MisinfoCondition == 1, 1, -1) > 0) == high
        a = almond.where(almond.between(1, 7), np.where(almond_high, 7, 1))
        b = cashew.where(cashew.between(1, 7), np.where(almond_high, 1, 7))
        return contrast(df, target*(a-b) - baseline)[0]
    return side(False), side(True)


def evaluate(df):
    for time in (2, 3):
        a, b = df[f"LikeFoods_T{time}_almonds"], df[f"LikeFoods_T{time}_cashews"]
        valid = a.between(1, 7) & b.between(1, 7)
        subset = df[valid]
        target = np.where(subset.TargetNut == 1, 1, -1)
        baseline = subset.LikeFoods_T1_almonds - subset.LikeFoods_T1_cashews
        difference = (a-b)[valid]
        print("time", time, "valid pairs", len(subset), "story minus control, target-relative change",
              contrast(subset, (difference - baseline)*target),
              "decisions common/avoid/personal/pooled update/group update",
              decisions(subset, baseline, difference))
        if not valid.all():
            print("bounds allowing all invalid scores any legal value", coding_bounds(df, time))


def analyze(path):
    if sha256(path.read_bytes()).hexdigest() != SOURCES[path.name]:
        raise ValueError("Unexpected source " + path.name)
    metadata = {"TargetNut", "MisinfoCondition", "PostDebriefConsent", "DataSource"}
    df = pd.read_csv(path, usecols=lambda c: c in metadata or
                     (c.startswith(("LikeFoods_T", "rawGramsConsumed_")) and
                      c.endswith(("_almonds", "_cashews"))))
    df = df[df.PostDebriefConsent == 1].dropna().copy()
    assert set(df.TargetNut.unique()) == set(df.MisinfoCondition.unique()) == {1, 2}
    print(path.name, "sample", len(df), "four cell counts",
          df.groupby(["TargetNut", "MisinfoCondition"]).size().tolist())
    assert df[["LikeFoods_T1_almonds", "LikeFoods_T1_cashews"]].isin(range(1, 8)).all().all()
    evaluate(df)
    if "DataSource" in df:
        print("sensitivity: two recruitment channels with complete in-range reconsented records")
        evaluate(df[df.DataSource.isin([2, 3])])
    if "rawGramsConsumed_almonds" in df:
        target = np.where(df.TargetNut == 1, 1, -1)
        grams = df.rawGramsConsumed_almonds - df.rawGramsConsumed_cashews
        print("target-relative intake effect (g)", contrast(df, grams*target))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    root = parser.parse_args().directory
    for name in SOURCES:
        analyze(root / name)
