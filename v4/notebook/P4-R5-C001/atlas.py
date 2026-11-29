"""Train and measure the preregistered W5 networks on CPU.

Run in this directory: python atlas.py --output atlas_results.json
Optional --cache DIRECTORY saves reproducible weights for secondary probes.
"""

import argparse
import json
import os
from pathlib import Path

# Small matrices run more efficiently with a single BLAS thread.
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

import numpy as np
import torch
from torch import nn

from archive import ORIGINAL, SCALES, metrics, panels, reflected_originals, targets, threshold


SEEDS = (431, 1733, 5119)
ARCH = {"deep": (32, 32), "shallow": (107,), "linear": ()}


def make_model(widths, seed, inputs=9, outputs=4):
    torch.manual_seed(seed)
    layers = []
    for width in widths:
        layers.extend([nn.Linear(inputs, width), nn.ReLU()])
        inputs = width
    return nn.Sequential(*layers, nn.Linear(inputs, outputs))


def tensor(values):
    return torch.as_tensor(values, dtype=torch.float32)


def fit(model, x, y, seed, steps=2400):
    opt = torch.optim.Adam(model.parameters(), lr=.002)
    generator = torch.Generator().manual_seed(seed + 801)
    for _ in range(steps):
        batch = torch.randint(len(x), (256,), generator=generator)
        opt.zero_grad(set_to_none=True)
        loss = (model(x[batch]) - y[batch]).square().mean()
        loss.backward()
        opt.step()


def affines(model):
    return [(layer.weight.detach().numpy().astype(float).T,
             layer.bias.detach().numpy().astype(float))
            for layer in model if isinstance(layer, nn.Linear)]


def forward(layers, x):
    for weights, bias in layers[:-1]:
        x = np.maximum(x @ weights + bias, 0)
    weights, bias = layers[-1]
    return x @ weights + bias


def price_trace(layers, menu):
    """Interior breakpoints and coordinate slopes in unscaled economic units.

    Every preactivation is affine between the preceding layers' union of
    breakpoints. Endpoint signs therefore locate every new interior root.
    Directional derivatives on the final open intervals avoid subtracting
    nearly equal floating-point output values.
    """
    knots = np.array([0., .4])
    base = menu / SCALES

    def path(fees):
        rows = np.tile(base, (len(fees), 1))
        rows[:, -1] = fees / SCALES[-1]
        return rows

    for depth, (weights, bias) in enumerate(layers[:-1]):
        h = path(knots)
        for prior_w, prior_b in layers[:depth]:
            h = np.maximum(h @ prior_w + prior_b, 0)
        gates = h @ weights + bias
        i, j = np.nonzero(gates[:-1] * gates[1:] < 0)
        if len(i):
            lo, hi = gates[i, j], gates[i + 1, j]
            roots = knots[i] + np.diff(knots)[i] * lo / (lo - hi)
            knots = np.unique(np.concatenate([knots, roots]))
    midpoints = (knots[:-1] + knots[1:]) / 2
    h = path(midpoints)
    slope = np.zeros_like(h)
    slope[:, -1] = 1 / SCALES[-1]
    for weights, bias in layers[:-1]:
        z = h @ weights + bias
        slope = (slope @ weights) * (z > 0)
        h = np.maximum(z, 0)
    return knots, slope @ layers[-1][0] / 2


def compare_mass(mass):
    diff = mass[0] - mass[1:]
    return np.mean((diff > 1e-7).astype(float) + .5 * (np.abs(diff) <= 1e-7))


def geometry(layers, sweeps):
    scores, counts, total_mass = [], [], []
    for row, cut in zip(sweeps, threshold(sweeps)):
        knots, slopes = price_trace(layers, row)
        kinks = np.abs(np.diff(slopes[:, 3]))
        windows = np.abs(knots[None, 1:-1] - (cut + np.array([0, -.05, .05]))[:, None]) <= .0125
        mass = windows @ kinks
        scores.append(compare_mass(mass))
        counts.append(compare_mass(windows.sum(axis=1)))
        total_mass.append(mass)
    return {"alignment": float(np.mean(scores)), "cut_count_alignment": float(np.mean(counts)),
            "window_mean_mass": np.mean(total_mass, axis=0).tolist()}


def predict(model, menus):
    with torch.no_grad():
        return model(tensor(menus / SCALES)).numpy() / 2 + .5


def evaluate(model, test, sweeps):
    values = targets(test)
    result = metrics(values, predict(model, test))
    result.update(geometry(affines(model), sweeps))
    originals = np.column_stack((ORIGINAL, [.5, .5], [.5, .5], [.02, .02]))
    original_predictions = predict(model, originals)
    result["original_actions"] = original_predictions[:, :3].argmax(axis=1).tolist()
    result["original_predictions"] = original_predictions.tolist()
    groups, variants = reflected_originals()
    preds = predict(model, variants)
    result["orbit_accuracy"] = [metrics(targets(variants[groups == i]),
                                        preds[groups == i])["accuracy"] for i in (0, 1)]
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("atlas_results.json"))
    parser.add_argument("--cache", type=Path)
    args = parser.parse_args()
    if args.cache:
        args.cache.mkdir(parents=True, exist_ok=True)
    torch.set_num_threads(1)
    torch.use_deterministic_algorithms(True)
    train, test, sweeps = panels()
    x = tensor(train / SCALES)
    y = tensor(2 * (targets(train) - .5))
    shuffled = y[np.random.default_rng(30831).permutation(len(y))]
    current = y[:, :1].repeat(1, 4)
    result = {"torch": str(torch.__version__), "numpy": np.__version__, "rows": []}
    for name, widths in ARCH.items():
        conditions = ("initial", "full", "shuffled", "current") if widths else ("full",)
        for seed in SEEDS:
            for condition in conditions:
                model = make_model(widths, seed)
                if condition != "initial":
                    labels = {"full": y, "shuffled": shuffled, "current": current}[condition]
                    fit(model, x, labels, seed)
                row = dict(architecture=name, seed=seed, training=condition,
                           parameters=sum(p.numel() for p in model.parameters()))
                row.update(evaluate(model, test, sweeps))
                if args.cache:
                    torch.save(model.state_dict(), args.cache / f"{name}-{seed}-{condition}.pt")
                result["rows"].append(row)
                print(name, seed, condition, f"alignment {row['alignment']:.4f}", flush=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
