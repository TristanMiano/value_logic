"""Ground a learned physical direction using sign reflection or paid anchors.

The embedding is trained only on resolved parity outcomes of crossed files.
Its dot product is also the readout used after each counterfactual intervention.
"""

import argparse
import json
from pathlib import Path

import atlas
import numpy as np
from scipy.optimize import minimize
import torch
from torch import nn

from archive import COUNTS, draw, endpoints, panels
from outcome_judge import BIAS, feedback, law, scores


FILES = np.concatenate(list(COUNTS.values()))
LOOKUP = {tuple(f): i for i, f in enumerate(FILES)}
MIRROR = np.array([LOOKUP[n, m, p] for n, p, m in FILES])
ANCHOR = LOOKUP[3, 3, 0]


def ids(menus):
    return np.array([[LOOKUP[tuple(row[:3])], LOOKUP[tuple(row[3:6])]] for row in menus])


def true_geometry():
    low, high = endpoints(np.tile(FILES, (1, 2)))
    mid = (low[:, 0] + high[:, 0]) / 2
    width = (high[:, 0] - low[:, 0]) / 2
    return np.column_stack((mid, np.sqrt(.75) * width))


class Embedding(nn.Module):
    def __init__(self, dimension, seed):
        super().__init__()
        self.mapping = atlas.make_model((32, 32), seed, inputs=3, outputs=dimension)

    def forward(self, counts):
        v = self.mapping(counts)
        return v / torch.sqrt(1 + v.square().sum(dim=-1, keepdim=True))


def neural_embedding(index, labels, dimension, seed):
    model = Embedding(dimension, seed)
    x = atlas.tensor(FILES / 5)
    ix = torch.as_tensor(index, dtype=torch.long)
    y = atlas.tensor(labels)
    opt = torch.optim.Adam(model.parameters(), lr=.002)
    gen = torch.Generator().manual_seed(seed + 801)
    for _ in range(4000):
        batch = torch.randint(len(labels), (256,), generator=gen)
        e = model(x)
        left, right = ix[batch].T
        cross = (e[left] * e[right]).sum(dim=1)
        opt.zero_grad(set_to_none=True)
        (cross - y[batch]).square().mean().backward()
        opt.step()
    with torch.no_grad():
        return model(x).numpy().astype(float)


def weighted_completion(index, labels):
    n = len(FILES)
    counts = np.zeros((n, n))
    sums = np.zeros_like(counts)
    np.add.at(counts, tuple(index.T), 1)
    np.add.at(sums, tuple(index.T), labels)
    counts, sums = counts + counts.T, sums + sums.T
    observed = np.divide(sums, counts, out=np.zeros_like(sums), where=counts > 0)
    ev, basis = np.linalg.eigh(observed)
    initial = basis[:, -2:] * np.sqrt(np.maximum(ev[-2:], 0))
    weight = counts / counts.sum()
    def objective(flat):
        e = flat.reshape(n, 2)
        delta = e @ e.T - observed
        loss = np.sum(weight * delta**2) + 1e-6 * np.sum(e**2) / n
        grad = 4 * (weight * delta) @ e + 2e-6 * e / n
        return loss, grad.ravel()

    fit = minimize(objective, initial.ravel(), jac=True, method="L-BFGS-B",
                   options={"maxiter": 400, "ftol": 1e-14, "gtol": 1e-9})
    if not fit.success:
        raise RuntimeError(fit.message)
    return fit.x.reshape(n, 2)


def directions(e, calibration):
    odd = (e - e[MIRROR]) / 2
    _, singular, vt = np.linalg.svd(odd, full_matrices=False)
    best_unit = np.eye(e.shape[1])[np.argmax(np.sum(odd**2, axis=0))]
    top = vt[0].copy()
    for u in (top, best_unit):
        if e[ANCHOR] @ u < 0:
            u *= -1
    first = np.argmax(np.sum(e**2, axis=1))
    v = e[first] / np.linalg.norm(e[first])
    residual = e - (e @ v)[:, None] * v
    second = np.argmax(np.sum(residual**2, axis=1))
    anchors = np.array([first, second])
    probes = {"raw_first": np.eye(e.shape[1])[0], "best_single": best_unit,
              "reflection": top}
    for name, responses in calibration.items():
        u = np.linalg.pinv(e[anchors]) @ responses[anchors]
        probes[name] = u / max(1., np.linalg.norm(u))
    return probes, anchors, singular**2 / np.sum(singular**2)


def measure(e, u, index, menus, truth, edited_truth):
    left, right = index.T
    h = (e[left] * e[right]).sum(axis=1)
    projection = np.clip(e @ u, -1, 1)
    predicted = np.clip(np.column_stack((h, projection[left], projection[right])), -1, 1)
    report = scores(predicted, truth, menus)
    direction = u / max(1e-12, np.linalg.norm(u))
    edited = e[left] - 2 * (e[left] @ direction)[:, None] * direction
    new = (edited * e[right]).sum(axis=1)
    actual_change = edited_truth[:, 0] - truth[:, 0]
    report["edit_change_mae"] = np.mean(abs((new - h) - actual_change))
    report["edited_prediction_mae"] = np.mean(abs(new - edited_truth[:, 0]))
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("grounded_embedding.json"))
    args = parser.parse_args()
    torch.set_num_threads(1)
    train = draw(131072, False, 941137)
    _, test, _ = panels()
    index, exam = ids(train), ids(test)
    assert len(np.unique(index)) == len(FILES)
    train_y = feedback(law(train[:, :6], True), np.random.default_rng(41919))[:, 0]
    truth = law(test[:, :6], True)
    edited = test.copy()
    edited[:, [1, 2]] = edited[:, [2, 1]]
    edited_truth = law(edited[:, :6], True)
    ground = true_geometry()
    answer = ground[:, 0]
    readings = np.random.default_rng(64531).binomial(256, (1 + BIAS * answer) / 2)
    # Only the chosen two types' numeric answers are read by each decoder.
    calibration = {"two_exact": answer, "two_sampled": (2 * readings / 256 - 1) / BIAS}
    fits = [("known_geometry", 0, ground), ("weighted_rank_two", 0, weighted_completion(index, train_y))]
    for dim in (2, 8):
        for seed in atlas.SEEDS:
            fits.append((f"network_rank_{dim}", seed, neural_embedding(index, train_y, dim, seed)))
    rows = []
    for name, seed, e in fits:
        dirs, anchors, spectrum = directions(e, calibration)
        i, j = exam.T
        direct_change = np.sum((e[MIRROR[i]] - e[i]) * e[j], axis=1)
        expected_change = edited_truth[:, 0] - truth[:, 0]
        row = {"model": name, "seed": seed, "odd_first_energy_fraction": spectrum[0],
               "anchor_indices": anchors.tolist(), "current_mae": np.mean(abs((e[i] * e[j]).sum(1) - truth[:, 0])),
               "actual_file_edit_change_mae": np.mean(abs(direct_change - expected_change)),
               "unchanged_prediction_change_mae": np.mean(abs(expected_change)),
               "decoders": {k: measure(e, u, exam, test, truth, edited_truth) for k, u in dirs.items()}}
        rng = np.random.default_rng(97331)
        rotation, _ = np.linalg.qr(rng.standard_normal((e.shape[1], e.shape[1])))
        rotated = e @ rotation
        rotated_dirs, _, _ = directions(rotated, calibration)
        for k in ("best_single", "reflection"):
            updated = measure(rotated, rotated_dirs[k], exam, test, truth, edited_truth)
            row[f"rotated_{k}_edit_mae"] = updated["edit_change_mae"]
            if k == "reflection":
                assert abs(updated["edit_change_mae"] - row["decoders"][k]["edit_change_mae"]) < 1e-9
        rows.append(row)
    args.output.write_text(json.dumps({"rows": rows}, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
