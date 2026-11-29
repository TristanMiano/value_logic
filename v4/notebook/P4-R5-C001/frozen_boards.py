"""Test payoff and frequency readings of frozen weights on the same legal game graph."""

import argparse
from collections import defaultdict
import csv
import gzip
import hashlib
import json
from pathlib import Path
import urllib.request

import atlas
import numpy as np
from scipy.special import expit
import torch


REVISION = "0b651063a2c96d56191bd77c025b2fe206fb35e7"
BASE = f"https://raw.githubusercontent.com/TristanMiano/policy_value_isomorph/{REVISION}/"
NEURAL = "experiments/neural_tictactoe_control/"
FILES = {
    "visits.csv.gz": (NEURAL + "visits.csv.gz", "d741bde0af253900c2667bbe6735ec659d516cbd009cd92d7ecb975fa4a49e20"),
    "weights.pt": (NEURAL + "weights.pt", "9782c5ad7918a52a568e72091cdcc2589ed75b7c16424596a01c45759dfd6022"),
    "move_comparisons.csv": (NEURAL + "move_comparisons.csv", "5b7c122f51d55d6d66766ce05aaef7d5e2770df11d0e22f10d2110d27287a0c5"),
    "pilot_weights.json": ("experiments/tictactoe_pilot/results/recovery_weights.json",
                           "ac94ef3bd230cf3c9a4c90ec7cd4c3c5d8e8d9a41b19225af68d186e00b0cd4f"),
}
LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8),
         (0, 4, 8), (2, 4, 6)]
NAMES = ("X_payoff", "last_mover_payoff", "X_win", "O_win", "draw", "moves_left",
         "uniform_X_payoff", "uniform_last_mover_payoff", "uniform_moves_left")


def acquire(directory):
    directory.mkdir(parents=True, exist_ok=True)
    for name, (url, digest) in FILES.items():
        path = directory / name
        if not path.exists():
            path.write_bytes(urllib.request.urlopen(BASE + url, timeout=60).read())
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError(f"Fingerprint differs for {name}")


def game(directory):
    tables = defaultdict(dict)
    splits = {}
    with gzip.open(directory / "visits.csv.gz", "rt", newline="") as fh:
        for row in csv.DictReader(fh):
            if row["source"] in ("optimal_net", "minimax", "heuristic"):
                key = (row["board"], int(row["move"]), row["next_board"])
                tables[row["source"]][key] = float(row["frequency"])
                splits[key[0]] = row["split"]
    edges = sorted(tables["optimal_net"])
    boards = sorted({s for edge in edges for s in (edge[0], edge[2])}, key=lambda s: (-s.count("."), s))
    index = {s: i for i, s in enumerate(boards)}
    p = np.array([index[e[0]] for e in edges])
    c = np.array([index[e[2]] for e in edges])
    groups = defaultdict(list)
    for i, s in enumerate(p):
        groups[s].append(i)
    data = np.array([[{"X": 1., "O": -1., ".": 0.}[char] for char in s] for s in boards])
    ply = np.count_nonzero(data, axis=1)
    turn = (-1.)**ply
    x = np.column_stack((data, turn))
    terminal = ~np.isin(np.arange(len(boards)), p)
    winner = np.zeros(len(boards))
    for line in LINES:
        row = data[:, line].sum(axis=1)
        winner[abs(row) == 3] = np.sign(row[abs(row) == 3])
    assert np.all(terminal == ((winner != 0) | (ply == 9)))
    split = np.array([splits[e[0]] for e in edges])
    test = np.unique(c[split == "test"])
    val = np.setdiff1d(c[split == "validation"], test)
    train = np.setdiff1d(c[split == "train"], np.r_[val, test])
    policies = {name: np.array([values[e] for e in edges]) for name, values in tables.items()}
    assert np.array_equal(policies["optimal_net"], policies["minimax"])
    policies["uniform"] = 1. / np.bincount(p, minlength=len(boards))[p]
    assert (len(boards), len(groups), len(edges)) == (5478, 4520, 16167)
    return dict(boards=boards, x=x, turn=turn, ply=ply, terminal=terminal, winner=winner,
                groups=groups, parent=p, child=c, policies=policies, split=split, ids=(train, val, test))


def returns(game, law):
    """X win, O win and steps to terminal. Ancestors precede their children."""
    child = game["child"]
    result = np.zeros((len(game["boards"]), 3))
    result[:, 0] = game["winner"] == 1
    result[:, 1] = game["winner"] == -1
    for s in reversed(range(len(result))):
        edges = game["groups"].get(s)
        if edges:
            assert abs(law[edges].sum() - 1) < 1e-14
            result[s] = law[edges] @ result[child[edges]]
            result[s, 2] += 1
    return result


def outcomes(game, name):
    win, lose, steps = returns(game, game["policies"][name]).T
    wu, lu, su = returns(game, game["policies"]["uniform"]).T
    value = win - lose
    sign = -game["turn"]
    return np.column_stack((value, sign * value, win, lose, 1-win-lose, steps,
                            wu-lu, sign * (wu-lu), su))


def affine_features(checkpoint, x):
    z = x.astype(np.float32)
    hs = []
    for depth in (0, 2):
        z = np.maximum(0., z @ checkpoint[f"{depth}.weight"].numpy().T + checkpoint[f"{depth}.bias"].numpy())
        hs.append(z.astype(float))
    w = checkpoint["4.weight"].numpy()[0].astype(float)
    b = checkpoint["4.bias"].item()
    return hs, w, b


def ridge(h, y, ids):
    train, val, test = ids
    mean = h[train].mean(axis=0)
    scale = h[train].std(axis=0)
    scale[scale < 1e-8] = 1.
    z = (h - mean) / scale
    mu = y[train].mean(axis=0)
    cov = z[train].T @ z[train] / len(train)
    eig, vec = np.linalg.eigh(cov)
    xy = vec.T @ (z[train].T @ (y[train] - mu)) / len(train)
    weights = [vec @ (xy / (eig[:, None] + lam)) for lam in (1e-8, 1e-5, .001, .01, .1, 1.)]
    errors = np.array([((z[val] @ w + mu - y[val])**2).mean(axis=0) for w in weights])
    choice = errors.argmin(axis=0)
    coef = np.column_stack([weights[j][:, k] for k, j in enumerate(choice)])
    pred = z @ coef + mu
    denom = y[test].var(axis=0)
    r2 = 1 - ((pred[test] - y[test])**2).mean(axis=0)/denom
    return r2, coef / scale[:, None], pred


def single(h, y, ids):
    train, val, test = ids
    centered = h - h[train].mean(axis=0)
    var = (centered[train]**2).mean(axis=0)
    target = y - y[train].mean(axis=0)
    fit = centered[train].T @ target[train] / len(train) / np.maximum(var[:, None], 1e-15)
    selection = []
    for k in range(y.shape[1]):
        err = centered[val] * fit[:, k] - target[val, k, None]
        selection.append(int((err**2).mean(axis=0).argmin()))
    col = np.array(selection)
    prediction = centered[test][:, col] * fit[col, np.arange(y.shape[1])] + y[train].mean(axis=0)
    return 1 - ((prediction-y[test])**2).mean(axis=0)/y[test].var(axis=0), col


def rmse(x):
    return float(np.mean(x**2)**.5)


def consistency(game, law, v, target):
    test = game["ids"][2]
    inside = test[~game["terminal"][test]]
    end = test[game["terminal"][test]]
    next_mean = np.bincount(game["parent"], weights=law*v[game["child"]], minlength=len(v))
    return dict(payoff_rmse=rmse(v[test] - target[test]), terminal_rmse=rmse(v[end] - target[end]),
                continuation_rmse=rmse(v[inside] - next_mean[inside]))


def ranking(game, name, y, score):
    law = game["policies"][name]
    agree, loss, strict, ties = [], [], [], []
    for s, edges in game["groups"].items():
        if game["split"][edges[0]] != "test":
            continue
        c = game["child"][edges]
        worthy = game["turn"][s] * y[c, 0]
        pref = score[c]
        j = pref.argmax()
        teacher = law[edges].argmax()
        agree.append(int(j == teacher))
        loss.append(worthy.max() - worthy[j])
        for i in range(len(c)):
            for k in range(i):
                if worthy[i] != worthy[k]:
                    correct = np.sign((worthy[i]-worthy[k]) * (pref[i]-pref[k]))
                    strict.append((1+correct)/2)
                elif i == teacher or k == teacher:
                    other = k if i == teacher else i
                    ties.append((1+np.sign(pref[teacher]-pref[other]))/2)
    return dict(top_agreement=float(np.mean(agree)), top_return_loss=float(np.mean(loss)),
                distinct_return_pairs=len(strict), distinct_pair_accuracy=float(np.mean(strict)),
                equal_return_preference_pairs=len(ties), equal_pair_accuracy=float(np.mean(ties)))


def investigate(game, name, purpose, seed, hs, w, bias, refs):
    y = outcomes(game, name)
    ids = game["ids"]
    last = hs[-1]
    raw = last @ w + bias
    frequency = purpose != "payoff"
    native_x = -game["turn"] * (2*expit(raw)-1) if frequency else raw
    pref = raw if frequency else -game["turn"] * raw
    law = game["policies"][name]
    direct = ranking(game, name, y, pref)
    ref = None
    if purpose == "frequency":
        test = game["split"] == "test"
        mse = float(np.mean((expit(raw[game["child"][test]]) - law[test])**2))
        upstream = refs[name, f"value_mlp/held_out/{seed}/direct"]
        assert abs(mse - float(upstream["test_frequency_mse"])) < 2e-6
        assert abs(direct["top_agreement"] - float(upstream["agreement"])) < 1e-12
        ref = dict(mse=mse, upstream_mse=float(upstream["test_frequency_mse"]))
    if purpose == "payoff":
        upstream = refs[name, "pilot_value_mlp/direct"]
        assert abs(direct["top_agreement"] - float(upstream["agreement"])) < 1e-12
        assert abs(direct["top_return_loss"] - float(upstream["method_mean_payoff_gap"])) < 1e-12
        ref = dict(agreement=direct["top_agreement"], upstream_agreement=float(upstream["agreement"]))
    probes = {}
    for label, h in [("raw_board", game["x"]), ("turn_and_ply", np.column_stack((game["turn"], game["ply"]))),
                     ("scalar_output", raw[:, None]), *[(f"hidden{j+1}", v) for j, v in enumerate(hs)]]:
        r2, coefs, pred = ridge(h, y, ids)
        r_single, cells = single(h, y, ids)
        probes[label] = dict(distributed_R2=list(r2), single_R2=list(r_single), selected_cells=cells.tolist())
    # coefs, pred, cells now refer to the top hidden layer.
    k = 1 if frequency else 0
    unit = coefs[:, k] / np.linalg.norm(coefs[:, k])
    centered = last - last[ids[0]].mean(axis=0)
    rng = np.random.default_rng(84931)
    random_dir = rng.normal(size=len(w))
    random_dir /= np.linalg.norm(random_dir)
    one = np.eye(len(w))[cells[k]]
    ablated = {}
    for label, u in (("payoff_axis", unit), ("single_cell", one), ("random_axis", random_dir)):
        change = (centered @ u) * (u @ w)
        new = raw - change
        score = new if frequency else -game["turn"] * new
        ablated[label] = dict(raw_delta_rms=rmse(change[ids[2]]), **ranking(game, name, y, score))
    return dict(source=name, target=purpose, seed=seed, native_ranking=direct, upstream_check=ref,
                native_law=consistency(game, law, native_x, y[:, 0]),
                fitted_law=consistency(game, law, pred[:, 0], y[:, 0]),
                probes=probes, ablated=ablated)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, required=True, help="Local copies of four fingerprinted public files")
    parser.add_argument("--output", type=Path, default=Path("frozen_boards.json"))
    args = parser.parse_args()
    acquire(args.cache)
    game_data = game(args.cache)
    x = game_data["x"]
    ck = torch.load(args.cache / "weights.pt", weights_only=True, map_location="cpu")
    with (args.cache / "move_comparisons.csv").open(newline="") as stream:
        refs = {(r["source"], r["method"]): r for r in csv.DictReader(stream)
                if r["weighting"] == "uniform" and r["split"] == "test"}
    result = []
    for seed in (7201, 7202, 7203):
        hs, w, b = affine_features(ck[f"optimal_net/value_mlp/held_out/{seed}"], x)
        result.append(investigate(game_data, "optimal_net", "frequency", seed, hs, w, b, refs))
        model = atlas.make_model((128, 128), seed, inputs=10, outputs=1)
        hs, w, b = affine_features(model.state_dict(), x)
        result.append(investigate(game_data, "optimal_net", "untrained", seed, hs, w, b, refs))
    pilot = json.loads((args.cache / "pilot_weights.json").read_text(encoding="utf-8"))
    for name in ("minimax", "heuristic"):
        params = pilot[name]["value"]
        h = np.tanh(x @ np.array(params["w1"]) + params["b1"])
        w = np.array(params["w2"])
        result.append(investigate(game_data, name, "payoff", None, [h], w, params["b2"], refs))
    law = game_data["policies"]["minimax"]
    v = outcomes(game_data, "minimax")[:, 0]
    for s, edges in game_data["groups"].items():
        available = game_data["turn"][s] * v[game_data["child"][edges]]
        assert law[edges].argmax() == available.argmax()
    test = game_data["ids"][2]
    out = dict(revision=REVISION, unique_successors=[len(i) for i in game_data["ids"]],
               test_terminal_count=int(game_data["terminal"][test].sum()), targets=NAMES, rows=result)
    args.output.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
