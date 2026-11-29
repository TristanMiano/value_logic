"""Which finite archive types can be read from purchases at posted prices?

The greedy assay consumes actions only, with known reliabilities and price.
A separate behavior-fit control gets 256 ordinary offers per file. The
external menu library and inference code are explicit parts of both decoders.
"""

import argparse
import json
from collections import Counter
from pathlib import Path

import atlas
import numpy as np
import torch

from archive import draw, signed_warrants, support, targets
from price_geometry import load_model


LEVELS = (3. ** np.arange(6) - 1) / (3. ** np.arange(6) + 1)
TYPES = np.array([(u, v) for u in LEVELS for v in LEVELS])


def returns(offers, types=TYPES):
    """Result has axes offer, type, plan. Shifted/rescaled guaranteed value."""
    dx, dj, fee = np.asarray(offers).T[:, :, None]
    u, v = types.T
    return np.stack(np.broadcast_arrays(u * v, dx * v - 2 * fee, dj * u - 2 * fee), axis=-1)


def catalog(rates):
    offers = []
    u, v = TYPES.T
    for dx in rates:
        for dj in rates:
            cuts = (np.maximum(dx * v, dj * u) - u * v) / 2
            cuts = np.unique(np.clip(np.append(cuts, [0, .4]), 0, .4))
            for lo, hi in zip(cuts[:-1], cuts[1:]):
                if hi - lo > 1e-9:
                    offers.append((dx, dj, (hi + lo) / 2))
    offers = np.array(offers)
    q = returns(offers)
    gaps = np.diff(np.sort(q, axis=-1)[:, :, -2:], axis=-1)[:, :, 0] / 2
    keep = gaps.min(axis=1) > 1e-10
    return offers[keep], np.argmax(q[keep], axis=-1), gaps[keep]


def build_tree(actions, gaps, ids):
    """Split identifiable types evenly, then prefer a larger safety margin."""
    if len(ids) == 1:
        return {"type": int(ids[0])}
    possible = actions[:, ids]
    counts = np.stack([(possible == i).sum(axis=1) for i in range(3)], axis=1)
    margin = gaps[:, ids].min(axis=1)
    rank = np.lexsort((np.arange(len(actions)), -margin, (counts ** 2).sum(axis=1),
                       counts.max(axis=1)))
    test = rank[0]
    if counts[test].max() == len(ids):
        raise ValueError("Failed to split distinct behavior classes")
    children = {int(a): build_tree(actions, gaps, ids[possible[test] == a])
                for a in np.unique(possible[test])}
    return {"test": int(test), "margin": float(margin[test]), "children": children}


def leaves(tree, depth=0):
    if "type" in tree:
        return {tree["type"]: depth}
    return {k: v for branch in tree["children"].values() for k, v in leaves(branch, depth + 1).items()}


def walk(tree, respond):
    depth = 0
    while "test" in tree:
        depth += 1
        tree = tree["children"].get(int(respond(tree["test"])))
        if tree is None:
            return None, depth
    return tree["type"], depth


def menus(file, offers):
    return np.column_stack((np.tile(file, (len(offers), 1)), offers))


def design(rates):
    offers, acts, gaps = catalog(rates)
    _, representatives, inverse = np.unique(acts.T, axis=0, return_index=True, return_inverse=True)
    tree = build_tree(acts, gaps, np.sort(representatives))
    for i in range(len(TYPES)):
        answer, _ = walk(tree, lambda j: acts[j, i])
        assert answer == representatives[inverse[i]]
    depths = leaves(tree)
    return offers, acts, tree, representatives[inverse], {
        "distinct_classes": len(representatives), "offers": len(offers),
        "class_depth_histogram": dict(sorted(Counter(depths.values()).items())),
        "class_mean_queries": np.mean(list(depths.values())),
    }


def estimated_types(model, files, offers, tree, passive):
    ideal_passive = returns(passive).argmax(axis=-1)
    tree_types, fit_types = [], []
    for f in files:
        def respond(index):
            x = menus(f, offers[index:index + 1])
            return atlas.predict(model, x)[0, :3].argmax()

        answer, _ = walk(tree, respond)
        tree_types.append(-1 if answer is None else answer)
        predictions = atlas.predict(model, menus(f, passive))[:, :3].argmax(axis=-1)
        # In a discrepancy tie, choose the first archive type in the table.
        fit_types.append((ideal_passive != predictions[:, None]).sum(axis=0).argmin())
    return np.array(tree_types), np.array(fit_types)


def recovery(estimated, actual, class_id, weights, files, transfer):
    known = estimated >= 0
    same = known & (class_id[np.maximum(estimated, 0)] == class_id[actual])
    result = {"consistent_path": np.dot(weights, known), "right_class": np.dot(weights, same)}
    # Retain nonresponses as abstentions. Conditional and fallback losses are
    # both reported so that deleting an impossible learned response earns no gain.
    lookup = {tuple(f): i for i, f in enumerate(files)}
    positions = [lookup[tuple(x)] for x in transfer[:, :6]]
    t = estimated[positions]
    u, v = TYPES[np.maximum(t, 0)].T
    dx, dj, c = transfer[:, 6:].T
    action = np.argmax(np.column_stack((u * v, dx * v - 2 * c, dj * u - 2 * c)), axis=1)
    action[t < 0] = 0
    q = targets(transfer)
    loss = q[:, 3] - q[np.arange(len(q)), action]
    result["transfer_regret_with_stop_fallback"] = loss.mean()
    result["transfer_regret_answered"] = loss[t >= 0].mean() if (t >= 0).any() else None
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("choice_assay.json"))
    args = parser.parse_args()
    torch.set_num_threads(1)
    rates = np.arange(2, 10) / 10
    offers, actions, tree, classes, summary = design(rates)
    _, _, _, _, better = design(np.append(rates, [.95, .975, .99, 1.]))
    assert (summary["distinct_classes"], better["distinct_classes"]) == (27, 36)
    rng = np.random.default_rng(19373)
    passive = np.column_stack((rng.uniform(.2, .9, (256, 2)), rng.uniform(0, .4, 256)))
    population, w, held = support()
    files = population[held]
    weights = w[held] / w[held].sum()
    uv = np.abs(signed_warrants(files))
    actual = np.abs(uv[:, None, :] - TYPES[None, :, :]).sum(axis=2).argmin(axis=1)
    assert np.max(abs(uv - TYPES[actual])) < 1e-10
    transfer = draw(8192, True, 59138)
    rows = []
    for seed in atlas.SEEDS:
        model = load_model(args.cache, "deep", seed, "full")
        adaptive, broad = estimated_types(model, files, offers, tree, passive)
        rows.append({"seed": seed, "adaptive": recovery(adaptive, actual, classes, weights, files, transfer),
                     "passive": recovery(broad, actual, classes, weights, files, transfer)})
    root_offer = offers[tree["test"]].tolist()
    data = {"original_menu": summary, "stronger_menu": better, "root_offer": root_offer,
            "heldout_files": len(files), "rows": rows}
    args.output.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
