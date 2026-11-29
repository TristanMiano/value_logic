"""Secondary direct-value atlas experiment, specified in frontier.md.

All model heads are trained from the same pairs of value labels. No arm sees
individual plan values, action labels, or the true threshold as an input.
"""

import argparse
import json
from pathlib import Path

import atlas
import numpy as np
import torch
from torch import nn
from torch.nn.functional import softplus

from archive import SCALES, draw, panels, targets, threshold
from price_geometry import windows


class PriceHinges(nn.Module):
    def __init__(self, seed, convex):
        super().__init__()
        torch.manual_seed(seed)
        self.context = nn.Sequential(nn.Linear(8, 24), nn.ReLU(), nn.Linear(24, 24), nn.ReLU())
        self.base = nn.Linear(24, 1)
        self.loc = nn.Linear(24, 12)
        with torch.no_grad():
            self.loc.bias.copy_(torch.linspace(.05, .95, 12))
            self.loc.weight.mul_(.2)
        self.slope = nn.Parameter(torch.tensor(-.4))
        w0 = float(np.log(np.expm1(.8 / 12))) if convex else .8 / 12
        self.raw_weights = nn.Parameter(torch.full((12,), w0))
        self.convex = convex

    def weights(self):
        return softplus(self.raw_weights) if self.convex else self.raw_weights

    def forward(self, x):
        hidden = self.context(x[:, :8])
        c = x[:, 8:]
        hinges = torch.relu(c - self.loc(hidden))
        return self.base(hidden) + self.slope * c + (hinges @ self.weights())[:, None]


def fit(model, x, paired_x, y, paired_y, seed, paired_loss):
    opt = torch.optim.Adam(model.parameters(), lr=.002)
    generator = torch.Generator().manual_seed(seed + 801)
    for _ in range(4800):
        idx = torch.randint(len(x), (256,), generator=generator)
        prediction = model(x[idx])[:, 0]
        other = model(paired_x[idx])[:, 0]
        e, other_e = prediction - y[idx], other - paired_y[idx]
        loss = (e.square().mean() + other_e.square().mean()) / 2
        if paired_loss:
            loss = loss + .05 * ((e - other_e) / (.025 / .4)).square().mean()
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()


def shape_results(model, sweeps):
    cuts = threshold(sweeps)
    if isinstance(model, PriceHinges):
        with torch.no_grad():
            x = atlas.tensor((sweeps / SCALES)[:, :8])
            positions = .4 * model.loc(model.context(x)).numpy().astype(float)
            jumps = model.weights().numpy().astype(float) / .8
        traces = [(points, jumps) for points in positions]
    else:
        layers = atlas.affines(model)
        traces = []
        for row in sweeps:
            knots, slopes = atlas.price_trace(layers, row)
            traces.append((knots[1:-1], np.diff(slopes[:, 0])))
    scores, raw, mass, negative = [], [], [], []
    for (points, jumps), cut in zip(traces, cuts):
        mask = windows(cut, points)
        measured = mask @ np.abs(jumps)
        scores.append(atlas.compare_mass(measured))
        raw.append(atlas.compare_mass(mask.sum(axis=1)))
        mass.append(measured)
        interior = (points > 0) & (points < .4)
        negative.append(np.maximum(0, -jumps[interior]).sum())
    return {"alignment": np.mean(scores), "cut_count_alignment": np.mean(raw),
            "mean_window_mass": np.mean(mass, axis=0).tolist(),
            "mean_concave_slope_mass": np.mean(negative)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("learned_price_shape.json"))
    parser.add_argument("--cache", type=Path)
    args = parser.parse_args()
    torch.set_num_threads(1)
    train, test, _ = panels()
    partner = train.copy()
    partner[:, -1] += np.where(train[:, -1] < .2, .025, -.025)
    x, xx = [atlas.tensor(a / SCALES) for a in (train, partner)]
    y, yy = [atlas.tensor(2 * (targets(a)[:, 3] - .5)) for a in (train, partner)]
    new = draw(12288, True, 731155)
    cuts = threshold(new)
    sweeps = new[(cuts > .07) & (cuts < .33)][:512]
    truth = targets(test)[:, 3]
    rows = []
    for seed in atlas.SEEDS:
        for kind in ("plain", "free_hinges", "convex_hinges"):
            for paired in (False, True):
                model = (atlas.make_model((32, 32), seed, outputs=1) if kind == "plain" else
                         PriceHinges(seed, kind == "convex_hinges"))
                fit(model, x, xx, y, yy, seed, paired)
                with torch.no_grad():
                    estimate = .5 + model(atlas.tensor(test / SCALES))[:, 0].numpy() / 2
                result = {"architecture": kind, "paired_loss": paired, "seed": seed,
                          "parameters": sum(p.numel() for p in model.parameters()),
                          "value_mae": np.mean(abs(estimate - truth)), **shape_results(model, sweeps)}
                rows.append(result)
                if args.cache:
                    torch.save(model.state_dict(), args.cache / f"shape-{kind}-{seed}-{int(paired)}.pt")
                print(kind, seed, paired, result["alignment"], flush=True)
    args.output.write_text(json.dumps({"rows": rows}, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
