"""Cost of retrieving a benefit or cost from a noisy archived donor state."""

import argparse
import json
from pathlib import Path

import atlas
from hidden_returns import ValueNet, mixed, parts, sample
from interchange_geometry import discover
import numpy as np
import torch
from value_interchange import features


SCALES = (0., .05, .20, .50)
CONDITIONS = (("ordinary", "realized"), ("ordinary", "mean"),
              ("separate", "realized"), ("ordinary", "initial"))


def panel(net, base, donor):
    h = features(net, base, 2)
    diff = features(net, donor, 2) - h
    w = net.out.weight.numpy().ravel().astype(float)
    legal = np.column_stack([(features(net, mixed(base, donor, i), 2) - h) @ w
                             for i in range(2)])
    return diff, legal, parts(donor)[:, 2:] - parts(base)[:, 2:]


def rms_dirty(d, targets, w, a, noise):
    reader = np.column_stack((a, w-a))
    gap = d @ reader - targets
    clean = np.mean(gap**2)
    variance = np.einsum("ij,ik,kj->j", reader, noise, reader).mean()
    assert variance > -1e-10
    return float(np.sqrt(max(0., clean+variance)))


def evaluate(net, x, z, test, other):
    d, y, _ = panel(net, x, z)
    td, ty, payoff = panel(net, test, other)
    w = net.out.weight.numpy().ravel().astype(float)
    c = d.T @ d / len(d)
    target = d.T @ (y[:,0]-y[:,1]) / (2*len(d))
    fitted, _ = discover(net, x, z, 2)
    methods = {name: proj @ w for name, proj in fitted.items()
               if name in ("whitened_physical", "orthogonal_physical", "oblique_leakage")}
    methods["half_head"] = w/2
    if net.separate:
        methods["actual_branches"] = np.r_[w[:32], np.zeros(32)]
    methods["clean_cash_fit"] = w/2 + np.linalg.lstsq(c, target, rcond=1e-9)[0]
    rows = []
    for name, unit_cov in (("isotropic", np.eye(len(w))*np.trace(c)/len(w)),
                           ("lawful_covariance", c)):
        for scale in SCALES:
            noise = scale**2 * unit_cov
            extra = np.linalg.lstsq(c+noise, target, rcond=1e-9)[0]
            trial = dict(methods, noise_aware=w/2+extra)
            results = {}
            for tag, a in trial.items():
                results[tag] = dict(
                    lawful=rms_dirty(td, ty, w, a, noise),
                    economic=rms_dirty(td, payoff, w, a, noise),
                    worst_unit_noise=float(max(np.linalg.norm(a), np.linalg.norm(w-a))))
            train_opt = rms_dirty(d, y, w, trial["noise_aware"], noise)
            assert all(train_opt <= rms_dirty(d, y, w, a, noise)+1e-7 for a in trial.values())
            rows.append(dict(noise=name, scale=scale, results=results))
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("noisy_editor.json"))
    args = parser.parse_args()
    torch.set_num_threads(1)
    x, z = (sample(8192, seed)[0] for seed in (82931, 39821))
    test, other = (sample(16384, seed)[0] for seed in (31734, 48933))
    rows = []
    with torch.no_grad():
        for seed in atlas.SEEDS:
            for architecture, condition in CONDITIONS:
                net = ValueNet(seed, architecture=="separate")
                net.load_state_dict(torch.load(args.cache/f"value-{architecture}-{condition}-{seed}.pt",
                                               weights_only=True))
                rows.append(dict(seed=seed, architecture=architecture, condition=condition,
                                 trials=evaluate(net, x, z, test, other)))
    args.output.write_text(json.dumps(rows, indent=2)+"\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
