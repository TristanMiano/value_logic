"""Interventions on frozen value networks. All fits use discovery cases only."""

import argparse
import json
from pathlib import Path

import atlas
from hidden_returns import ValueNet, mixed, parts, sample
import numpy as np
from scipy.optimize import brentq
import torch


def mean_square(x):
    return float(np.mean(np.square(x)))


def rmse(x):
    return mean_square(x)**.5


def features(net, x, depth):
    return net.hidden(atlas.tensor(x), depth).numpy().astype(float)


def continuation(net, h, depth):
    return net.resume(atlas.tensor(h), depth).numpy().astype(float)


def head_projection(h, w, gross, cost):
    """Choose a=P w on its sphere by solving equality-constrained least squares."""
    h = h - h.mean(axis=0)
    target = ((gross - gross.mean()) + h @ w - (cost - cost.mean())) / 2
    center = w / 2
    radius = np.linalg.norm(center)
    covariance = h.T @ h / len(h)
    vals, vecs = np.linalg.eigh(covariance)
    rhs = vecs.T @ (h.T @ (target - h @ center) / len(h))
    gaps = vals - vals[0]
    bottom = gaps < 1e-12
    feasible = np.zeros_like(rhs)
    feasible[~bottom] = rhs[~bottom] / gaps[~bottom]
    if np.linalg.norm(rhs[bottom]) < 1e-12 and np.linalg.norm(feasible) <= radius:
        feasible[np.flatnonzero(bottom)[0]] = np.sqrt(max(0., radius**2 - feasible @ feasible))
    else:
        def secular(t):
            return np.linalg.norm(rhs / (gaps + t)) - radius
        hi = max(1., np.linalg.norm(rhs) / radius)
        root = brentq(secular, 1e-20, hi * 2, xtol=1e-16)
        feasible = rhs / (gaps + root)
    a = center + vecs @ feasible
    unit = a / np.linalg.norm(a)
    return np.outer(unit, unit)


def coordinate_groups(h, w, gross, cost):
    columns = (h - h.mean(axis=0)) * w
    target = ((gross - gross.mean()) + columns.sum(axis=1) - (cost - cost.mean())) / 2
    cov = columns.T @ columns / len(h)
    rhs = columns.T @ target / len(h)
    diag = np.diag(cov)
    single = np.zeros(len(w))
    single[np.argmin(diag - 2 * rhs)] = 1.
    mask = np.zeros(len(w))
    for _ in range(8 * len(w)):
        signs = 1 - 2 * mask
        increment = diag + 2 * signs * (cov @ mask - rhs)
        j = np.argmin(increment)
        if increment[j] >= -1e-12:
            break
        mask[j] = 1 - mask[j]
    return np.diag(single), np.diag(mask)


def physical_projection(net, x, z, depth):
    h = features(net, x, depth)
    d = features(net, z, depth) - h
    g = features(net, mixed(x, z, 0), depth) - h
    c = features(net, mixed(x, z, 1), depth) - h
    t = (g + d - c) / 2
    gram = (d.T @ d - d.T @ t - t.T @ d) / len(d)
    val, vec = np.linalg.eigh(gram)
    basis = vec[:, val < -1e-12]
    return basis @ basis.T


def role_network(net, x, z, depth):
    hb, hd = features(net, x, depth), features(net, z, depth)
    hg = features(net, mixed(x, z, 0), depth)
    hc = features(net, mixed(x, z, 1), depth)
    return hb, hd, hg, hc, continuation(net, hb, depth)


def diagnostic(net, data, x, z, P, depth):
    h, hd, hg, hc, base = data
    d = hd - h
    dg = d @ P
    rows = []
    for role, (patched, legal) in enumerate(((h + dg, hg), (hd - dg, hc))):
        after = continuation(net, patched, depth)
        actual = continuation(net, legal, depth)
        delta = parts(z)[:, role + 2] - parts(x)[:, role + 2]
        denom = rmse(legal - h)
        rows.append(dict(role=("benefit", "cost")[role],
                         true_delta_rmse=rmse(after - base - delta),
                         physical_output_rmse=rmse(after - actual),
                         hidden_relative_rmse=rmse(patched - legal) / denom if denom > 1e-10 else None,
                         hidden_absolute_rmse=rmse(patched - legal),
                         negative_fraction=float(np.mean(patched < -1e-6))))
    return rows


def build_panels():
    x, z = (sample(4096, seed)[0] for seed in (589701, 425630))
    stakes = x.copy()
    stakes[:, [2, 5]] = z[:, [2, 5]]
    facts = z.copy()
    facts[:, [2, 5]] = x[:, [2, 5]]
    same = z.copy()
    pb = parts(x)
    pd = parts(z)
    same[:, 2] = pb[:, 2] / pd[:, 0]
    same[:, 5] = -pb[:, 3] / pd[:, 1]
    ok = np.all((same[:, [2, 5]] >= .25) & (same[:, [2, 5]] <= 1.75), axis=1)
    x2, z2 = (sample(131072, seed)[0] for seed in (589702, 425631))
    shifts = parts(z2)[:, 2:] - parts(x2)[:, 2:]
    cancel = np.flatnonzero((abs(shifts.sum(axis=1)) < .025) & (abs(shifts[:, 0]) > .15))[:4096]
    return {"independent": (x, z), "stakes_only": (x, stakes), "facts_only": (x, facts),
            "equal_components": (x[ok], same[ok]), "cancel_total": (x2[cancel], z2[cancel])}


def run(net, panels, fit_x, fit_z, condition, kind, seed):
    ph = parts(fit_x)
    rng = np.random.default_rng(635918)
    rows, probes = [], []
    for depth in (1, 2):
        h = features(net, fit_x, depth)
        h1 = np.column_stack((h, np.ones(len(h))))
        fit = np.linalg.lstsq(h1, ph, rcond=1e-8)[0]
        test = panels["independent"][0]
        q = np.column_stack((features(net, test, depth), np.ones(len(test)))) @ fit
        probes.append(dict(depth=depth, rmse=list(np.mean((q - parts(test))**2, axis=0)**.5)))
        P = physical_projection(net, fit_x, fit_z, depth)
        methods = {"physical": P}
        if kind == "separate":
            methods["known_branch"] = np.diag([1.] * 32 + [0.] * 32)
        if depth == 2:
            w = net.out.weight.numpy().flatten().astype(float)
            methods["head"] = head_projection(h, w, *ph[:, 2:].T)
            perm = rng.permutation(len(ph))
            methods["wrong_labels"] = head_projection(h, w, *ph[perm, 2:].T)
            one, group = coordinate_groups(h, w, *ph[:, 2:].T)
            methods["single"] = one
            methods["group"] = group
            methods["random_group"] = np.diag(rng.permutation(np.diag(group)))
            methods["all"] = np.eye(h.shape[1])
        for panel, (x, z) in panels.items():
            data = role_network(net, x, z, depth)
            for method, proj in methods.items():
                if panel != "independent" and method not in ("head", "physical", "known_branch"):
                    continue
                for result in diagnostic(net, data, x, z, proj, depth):
                    rows.append(dict(depth=depth, panel=panel, method=method,
                                     rank=int(round(np.trace(proj))), **result))
    return dict(architecture=kind, training=condition, seed=seed, probes=probes, interventions=rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("value_interchange.json"))
    args = parser.parse_args()
    torch.set_num_threads(1)
    panels = build_panels()
    fit_x, fit_z = (sample(8192, seed)[0] for seed in (589700, 425629))
    rows = []
    with torch.no_grad():
        for seed in atlas.SEEDS:
            for kind in ("ordinary", "separate"):
                conditions = ("realized", "mean") if kind == "separate" else ("realized", "mean", "initial", "shuffled")
                for condition in conditions:
                    net = ValueNet(seed, kind == "separate")
                    net.load_state_dict(torch.load(args.cache / f"value-{kind}-{condition}-{seed}.pt",
                                                   weights_only=True))
                    rows.append(run(net, panels, fit_x, fit_z, condition, kind, seed))
    out = {"panel_sizes": {k: len(v[0]) for k, v in panels.items()}, "fit_size": len(fit_x), "rows": rows}
    args.output.write_text(json.dumps(out, separators=(",", ":")) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
