"""Recover optimal value changes using the work a learned policy purchases.

Uniform-price logging observes only the deployment's decision. External
oracle rewards are used separately to evaluate the theorem's regret premise.
"""

import argparse
from fractions import Fraction
import json
from pathlib import Path

import atlas
import numpy as np
import torch

from archive import draw, targets, threshold
from price_geometry import envelope, fee_rows, load_model, net_at


LENGTH = .4


def exact_areas(layers, files):
    rows = []
    for row, cut in zip(files, threshold(files)):
        split, _, best = envelope(layers, row)
        buy = np.dot(np.diff(split), best != 0)
        pieces = np.unique(np.append(split, np.clip(cut, 0, LENGTH)))
        mid = (pieces[1:] + pieces[:-1]) / 2
        chosen = best[np.searchsorted(split, mid, side="right") - 1]
        truth = targets(fee_rows(row, mid))
        loss = truth[:, 3] - truth[np.arange(len(mid)), chosen]
        regret = np.dot(np.diff(pieces), loss) / LENGTH
        endpoints = fee_rows(row, np.array([0, LENGTH]))
        delta = -np.diff(targets(endpoints)[:, 3])[0]
        direct = -np.diff(net_at(layers, row, [0, LENGTH])[:, 3])[0]
        rows.append([delta, buy, regret, direct])
    return np.array(rows)


def logs(model, files, seed):
    rng = np.random.default_rng(seed)
    size = 8192
    indices = rng.integers(len(files), size=size)
    batch = files[indices].copy()
    batch[:, -1] = rng.uniform(0, LENGTH, size)
    bought = atlas.predict(model, batch)[:, :3].argmax(axis=1) != 0
    uniform = LENGTH * bought.mean()
    # An office quotes lower prices more often on files that its public
    # policy at .08 would investigate. Conditional probabilities are logged.
    at_base = batch.copy()
    at_base[:, -1] = .08
    wants = atlas.predict(model, at_base)[:, :3].argmax(axis=1) != 0
    p_low = np.where(wants, .9, .1)
    low = rng.random(size) < p_low
    batch[:, -1] = rng.uniform(0, LENGTH / 2, size) + (~low) * LENGTH / 2
    bought = atlas.predict(model, batch)[:, :3].argmax(axis=1) != 0
    density = np.where(low, p_low, 1 - p_low) * 2 / LENGTH
    return {"independent_quotes": uniform, "selected_quotes_naive": LENGTH * bought.mean(),
            "selected_quotes_reweighted": np.mean(bought / density),
            "uniform_95_sampling_radius": LENGTH * np.sqrt(np.log(40) / (2 * size))}


def sharpness():
    rows = []
    length = Fraction(1, 2)
    for d in (Fraction(1, 8), Fraction(1, 32), Fraction(1, 128), Fraction(1, 512)):
        width = length + 2 * d
        error = d * d / (2 * width)
        ambiguity = length * d / width
        ratio_sq = ambiguity ** 2 / (2 * length * error)
        assert ratio_sq == length / width
        rows.append({"d": str(d), "regret": str(error), "worst_unavoidable_error": str(ambiguity),
                     "fraction_of_upper_bound": float(ratio_sq) ** .5})
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("work_value.json"))
    args = parser.parse_args()
    torch.set_num_threads(1)
    files = draw(512, True, 83141)
    result = {"panel_size": len(files), "random_quotes": 8192, "lower_examples": sharpness(), "rows": []}
    for seed in atlas.SEEDS:
        for training in ("full", "initial", "shuffled"):
            model = load_model(args.cache, "deep", seed, training)
            data = exact_areas(atlas.affines(model), files)
            delta, area, regret, direct = data.mean(axis=0)
            bound = np.sqrt(2 * LENGTH * regret)
            assert abs(delta - area) <= bound + 1e-9
            result["rows"].append({"seed": seed, "training": training, "actual_value_difference": delta,
                                   "learned_demand_area": area, "absolute_error": abs(delta - area),
                                   "direct_value_difference": direct, "mean_regret": regret,
                                   "proved_bias_bound": bound, **logs(model, files, seed + 8923)})
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
