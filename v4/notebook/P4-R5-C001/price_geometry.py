"""Secondary tests of the price atlas. Run atlas.py with --cache first."""

import argparse
import json
from itertools import combinations
from pathlib import Path

import atlas
import numpy as np
import torch

from archive import SCALES, draw, metrics, panels, targets, threshold


HALF_WIDTH = .0125


def fee_rows(row, fees):
    out = np.tile(row, (len(fees), 1))
    out[:, -1] = fees
    return out


def net_at(layers, row, prices):
    return .5 + atlas.forward(layers, fee_rows(row, prices) / SCALES) / 2


def envelope(layers, row):
    knots, slopes = atlas.price_trace(layers, row)
    left = net_at(layers, row, knots[:-1])[:, :3]
    extra = []
    for a, b in combinations(range(3), 2):
        grad = slopes[:, a] - slopes[:, b]
        dx = np.full(len(grad), np.inf)
        np.divide(left[:, b] - left[:, a], grad, out=dx, where=np.abs(grad) > 1e-14)
        inside = (dx > 1e-12) & (dx < np.diff(knots) - 1e-12)
        extra.extend((knots[:-1] + dx)[inside])
    split = np.unique(np.append(knots, extra))
    mid = (split[:-1] + split[1:]) / 2
    best = net_at(layers, row, mid)[:, :3].argmax(axis=1)
    parent = np.searchsorted(knots, mid, side="right") - 1
    return split, slopes[parent, best], best


def windows(cut, points):
    return np.abs(points[None, :] - (cut + np.array([0, -.05, .05]))[:, None]) <= HALF_WIDTH


def trace_stats(layers, sweeps):
    measurements = []
    for row, cut in zip(sweeps, threshold(sweeps)):
        split, slopes, best = envelope(layers, row)
        mass = windows(cut, split[1:-1]) @ np.abs(np.diff(slopes))
        buys = best != 0
        changes = split[1:-1][buys[1:] != buys[:-1]]
        splits = np.unique(np.append(split, cut))
        mid = (splits[1:] + splits[:-1]) / 2
        menu = fee_rows(row, mid)
        verdict = net_at(layers, row, mid)[:, :3].argmax(axis=1)
        truth = targets(menu)
        regret = truth[:, 3] - truth[np.arange(len(mid)), verdict]
        # The oracle and chosen action are affine on each final interval.
        mean_regret = np.dot(np.diff(splits), regret) / .4
        knots, _ = atlas.price_trace(layers, row)
        local = [cut - HALF_WIDTH, cut, cut + HALF_WIDTH]
        local.extend(knots[np.abs(knots - cut) < HALF_WIDTH])
        row_error = np.abs(net_at(layers, row, local)[:, 3] - targets(fee_rows(row, local))[:, 3])
        measurements.append((atlas.compare_mass(mass), mean_regret, len(changes) == 1,
                             any(abs(x - cut) <= HALF_WIDTH for x in changes),
                             float(np.max(row_error)), mass[0]))
    arr = np.array(measurements)
    return {"envelope_alignment": arr[:, 0].mean(), "uniform_fee_regret": arr[:, 1].mean(),
            "one_purchase_switch": arr[:, 2].mean(), "switch_in_window": arr[:, 3].mean(),
            "median_local_uniform_error_direct": np.median(arr[:, 4]),
            "direct_error_below_h_over_4": np.mean(arr[:, 4] < HALF_WIDTH / 4),
            "envelope_central_mean_mass": arr[:, 5].mean()}


def load_model(cache, name, seed, condition):
    model = atlas.make_model(atlas.ARCH[name], seed)
    model.load_state_dict(torch.load(cache / f"{name}-{seed}-{condition}.pt", weights_only=True))
    return model


def fit_fee_head(train, seed):
    """Three learned gross returns, exact published common price and max."""
    torch.manual_seed(seed)
    model = atlas.make_model((32, 32), seed, inputs=8, outputs=3)
    opt = torch.optim.Adam(model.parameters(), lr=.002)
    generator = torch.Generator().manual_seed(seed + 801)
    x = atlas.tensor((train / SCALES)[:, :-1])
    fees = atlas.tensor(train[:, -1, None] * np.array([[0, 2, 2]]))
    y = atlas.tensor(2 * (targets(train) - .5))
    for _ in range(2400):
        batch = torch.randint(len(x), (256,), generator=generator)
        net = model(x[batch]) - fees[batch]
        preds = torch.cat([net, net.amax(dim=1, keepdim=True)], dim=1)
        opt.zero_grad(set_to_none=True)
        (preds - y[batch]).square().mean().backward()
        opt.step()
    return model


def fee_head(model, menus):
    with torch.no_grad():
        gross = .5 + model(atlas.tensor((menus / SCALES)[:, :-1])).numpy() / 2
    cut = gross[:, 1:].max(axis=1) - gross[:, 0]
    net = gross - menus[:, -1, None] * np.array([[0, 1, 1]])
    return cut, np.column_stack((net, net.max(axis=1)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("price_geometry.json"))
    args = parser.parse_args()
    torch.set_num_threads(1)
    train, test, original_sweeps = panels()
    new = draw(8192, True, 172171)
    cuts = threshold(new)
    new_sweeps = new[(cuts > .07) & (cuts < .33)][:256]
    data = {"traces": [], "fee_head": []}
    for seed in atlas.SEEDS:
        for name in ("deep", "shallow", "linear"):
            for condition in (("full", "initial", "shuffled") if name != "linear" else ("full",)):
                layers = atlas.affines(load_model(args.cache, name, seed, condition))
                for panel, sweeps in (("frozen", original_sweeps), ("second", new_sweeps)):
                    row = dict(seed=seed, architecture=name, training=condition, panel=panel)
                    row.update(trace_stats(layers, sweeps))
                    data["traces"].append(row)
        model = fit_fee_head(train, seed)
        torch.save(model.state_dict(), args.cache / f"fee-{seed}.pt")
        _, predictions = fee_head(model, test)
        row = dict(seed=seed, parameters=sum(p.numel() for p in model.parameters()),
                   **metrics(targets(test), predictions))
        for panel, sweeps in (("frozen", original_sweeps), ("second", new_sweeps)):
            calculated, _ = fee_head(model, sweeps)
            actual = threshold(sweeps)
            # Exactly one unit slope change at a predicted threshold inside the
            # allowed fee interval. Outer knots cannot enter any of our windows.
            mass = [windows(a, np.array([b])).astype(float).ravel() for a, b in zip(actual, calculated)]
            row[panel] = {"alignment": np.mean([atlas.compare_mass(x) for x in mass]),
                          "switch_in_window": np.mean(np.abs(actual - calculated) <= HALF_WIDTH),
                          "threshold_mae": np.mean(np.abs(actual - calculated))}
        data["fee_head"].append(row)
    args.output.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
