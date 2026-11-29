"""Learn to select and interpret a fresh probe from realized training outcomes.

One training channel is ever queried: the reference, with known bias .65.
Models get no return, posterior, warrant or next-action labels during fitting.
The fixed conditional law per file is documented in frontier.md.
"""

import argparse
import json
from pathlib import Path

import atlas
import numpy as np
import torch

from archive import ORIGINAL, SCALES, draw, endpoints, panels, signed_warrants
from torch import nn


BIAS = .65


def law(files, correlated=False):
    means = signed_warrants(files)
    x, j = means.T
    cross = x * j
    if correlated:
        low, high = endpoints(files)
        x, j = ((low + high) / 2).T
        wx, wj = ((high - low) / 2).T
        cross = x * j + .75 * wx * wj
    return np.column_stack((cross, x, j))


def feedback(moments, rng):
    cross, mx, mj = moments.T
    x = np.where(rng.random(len(mx)) < (1 + mx) / 2, 1., -1.)
    # For x drawn above the denominator is positive almost surely.
    conditional_j = (mj + x * cross) / (1 + x * mx)
    j = np.where(rng.random(len(x)) < (1 + conditional_j) / 2, 1., -1.)
    h = x * j
    measured = j * np.where(rng.random(len(x)) < (1 + BIAS) / 2, 1., -1.)
    return np.column_stack((h, h * measured, measured))


class Shared(nn.Module):
    def __init__(self, seed):
        super().__init__()
        self.channel = atlas.make_model((32, 32), seed, inputs=3, outputs=1)

    def forward(self, counts):
        left = self.channel(counts[:, :3]).tanh()
        right = self.channel(counts[:, 3:]).tanh()
        return torch.cat([left * right, left, right], dim=1)


def learn(train, observed, seed, condition):
    counts = atlas.tensor(train[:, :6] / 5)
    if condition == "shared":
        model = Shared(seed)
    else:
        model = nn.Sequential(atlas.make_model((32, 32), seed, inputs=6, outputs=3), nn.Tanh())
    if condition == "shuffled":
        observed = observed[np.random.default_rng(68243).permutation(len(observed))]
    y = atlas.tensor(observed)
    measurement_scale = atlas.tensor([1, BIAS, BIAS])
    optim = torch.optim.Adam(model.parameters(), lr=.002)
    generator = torch.Generator().manual_seed(seed + 801)
    for _ in range(3000):
        batch = torch.randint(len(counts), (256,), generator=generator)
        predicted = model(counts[batch]) * measurement_scale
        error = predicted - y[batch]
        if condition in ("shared", "current"):
            error = error[:, 0]
        optim.zero_grad(set_to_none=True)
        error.square().mean().backward()
        optim.step()
    return model


def plan(moments, menus):
    h, x, j = moments.T
    dx, dj, fee = menus[:, 6:].T
    signed = np.column_stack((h, dx * j, dj * x))
    costs = fee[:, None] * np.array([[0, 1, 1]])
    return (1 + np.abs(signed)) / 2 - costs, np.sign(signed), signed, costs


def scores(prediction, truth, menus):
    q, _, actual, costs = plan(truth, menus)
    est, orientation, _, _ = plan(prediction, menus)
    a = est.argmax(axis=1)
    take = (np.arange(len(a)), a)
    optimum = q.max(axis=1)
    obtained = (1 + orientation[take] * actual[take]) / 2 - costs[take]
    return {"optimal_choice": np.mean(optimum - q[take] < 1e-9),
            "choice_regret": np.mean(optimum - q[take]), "executed_regret": np.mean(optimum - obtained),
            "moment_mae": np.mean(abs(prediction - truth), axis=0).tolist()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("outcome_judge.json"))
    parser.add_argument("--correlated", action="store_true", help="tagged correlated-corner extension")
    args = parser.parse_args()
    torch.set_num_threads(1)
    train = draw(131072, False, 941137)
    _, test, _ = panels()
    obs = feedback(law(train[:, :6], args.correlated), np.random.default_rng(41919))
    original = np.column_stack((ORIGINAL, [.5, .5], [.5, .5], [.02, .02]))
    anchor_file = np.array([[3, 3, 0, 3, 3, 0, .5, .5, .02]])
    all_rows = np.concatenate([test, original, anchor_file])
    actual = law(all_rows[:, :6], args.correlated)
    results = []
    for seed in atlas.SEEDS:
        for condition in ("shared", "audit", "current", "shuffled"):
            model = learn(train, obs, seed, condition)
            with torch.no_grad():
                raw = model(atlas.tensor(all_rows[:, :6] / 5)).numpy().astype(float)
            if condition == "current":
                raw[:, 1:] = 0  # No rule connecting H to either live sign is supplied to this control.
            orientations = ["as_fitted", "one_anchor"] if condition == "shared" else ["as_fitted"]
            for orientation in orientations:
                pred = raw.copy()
                if orientation == "one_anchor":
                    pred[:, 1:] *= np.sign(raw[-1, 1])  # Known sign of g(3,3,0).
                row = {"seed": seed, "training": condition, "orientation": orientation}
                row.update(scores(pred[:len(test)], actual[:len(test)], test))
                focal = pred[len(test):-1]
                estimated, signs, _, _ = plan(focal, original)
                selected = estimated.argmax(axis=1)
                row["original_actions"] = selected.tolist()
                row["original_interpretation"] = signs[np.arange(2), selected].tolist()
                row["original_estimated_moments"] = focal.tolist()
                results.append(row)
    data = {"train_episodes": len(train), "live_training_channel": "reference only",
            "correlated_filing_law": args.correlated, "rows": results}
    args.output.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
