"""Can the last hidden layer price a draw? Exploratory reanalysis of Phase VIII.

Use Python 3.10+ and NumPy. Run from a policy_value_isomorph checkout or supply
its root directory as the only argument. The checkout needs the saved .npz
files and metadata, no model training or PyTorch installation.

    python penultimate_test.py /path/to/policy_value_isomorph

Data revision
https://github.com/TristanMiano/policy_value_isomorph/tree/29507dd72a325b0ebb82159333ceaf1acc6f4efe

Use the first partition and first initialization of each of the 16 confirmation
originals. Hold the archived networks fixed. Fit separate ordinary affine probes
on distinct continuing candidate boards to the two players' exact uniform-play
win probabilities. Price a draw as 1 minus the two estimates. With an intercept
this equals regressing on the draw indicator's conditional mean directly.

Each decision consists of one chosen move, followed by uniform play on both
sides. No repeated replanning. Rows are equally weighted across the 16 models.
This experiment measures accessible information under specified readouts.
It does not identify each unit's meaning or establish how the agent would
compute an alternative reward unaided.
"""

import json
import sys
from functools import lru_cache
from pathlib import Path

import numpy as np

BLOCKS = range(220, 236)
ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
DATA = ROOT / "experiments" / "phase_viii"
LINES = np.array([
    (0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6),
    (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6),
])
tree = {}


@lru_cache(None)
def outcomes(s):
    """Exact uniform-play probabilities of X win, draw and O win."""
    for a, b, c in LINES:
        if s[a] and s[a] == s[b] == s[c]:
            return np.array([s[a] == 1, False, s[a] == -1], float)
    if 0 not in s:
        return np.array([0.0, 1.0, 0.0])
    player = 1 if s.count(0) % 2 else -1
    tree[s] = [s[:i] + (player,) + s[i+1:] for i, x in enumerate(s) if x == 0]
    return np.mean([outcomes(x) for x in tree[s]], axis=0)


@lru_cache(None)
def original_value(s):
    """Original constantV objective, from the previous mover's perspective."""
    if s not in tree:
        return np.sqrt(0.5)
    return -0.9 * np.mean([original_value(t) for t in tree[s]])


# Follow the repository's GameGraph ordering and mover-relative Afterstate
# representation. Features comprise 18 occupancy flags, seat, and a normalized
# histogram of the 27 possible line patterns. No move identity is included.
outcomes((0,) * 9)
states = sorted(
    set(tree).union(*map(set, tree.values())),
    key=lambda s: (-s.count(0), "".join("O.X"[v+1] for v in s)),
)
idx = {s: i for i, s in enumerate(states)}
assert len(states) == 5478 and len(tree) == 4520
edges = [(idx[s], idx[c]) for s in tree for c in tree[s]]
parents, after = np.asarray(edges).T
continuing = np.array([s in tree for s in states])
last = np.array([-1 if s.count(0) % 2 else 1 for s in states])
board = np.asarray(states) * last[:, None]
me, other = board == 1, board == -1
codes = (me + 2 * other)[:, LINES] @ np.array([1, 3, 9])
hist = np.array([np.bincount(v, minlength=27) for v in codes])
inputs = np.column_stack([me, other, last == -1, hist / 3]).astype("f")
# Outcomes indexed by last mover win, draw, next mover win.
Y = np.array([outcomes(s)[::sign] for s, sign in zip(states, last)])
old_target = np.array([original_value(s) for s in states])


def forward(weights, name):
    x = inputs
    for j in range(3):
        z = x @ weights[f"{name}_w{j}"] + weights[f"{name}_b{j}"]
        if j == 2:
            return x.astype(float), z.astype(float)
        x = np.maximum(z, 0)


def probe(x, tr):
    # Center first to keep the bias separate from redundant features.
    design = x.astype(float) - x.astype(float)[tr].mean(axis=0)
    baseline = Y[tr].mean(axis=0)
    def fit(cols):
        w = np.linalg.lstsq(design[tr], Y[tr][:, cols] - baseline[cols], rcond=1e-7)[0]
        return baseline[cols] + design @ w
    wins = fit([0, 2])
    # No clipping. This is the same affine draw estimate as a direct fit.
    p_draw = 1 - wins.sum(axis=1)
    direct = fit([1])[:, 0]
    np.testing.assert_allclose(p_draw, direct, atol=1e-5)
    return p_draw


def evaluate(block):
    folder = DATA / "fits" / "tictactoe" / f"{block}_0"
    source = DATA / "sources" / "tictactoe" / f"block_{block}"
    with np.load(source / "data_0.npz", allow_pickle=False) as archive:
        part = archive["partition"]
    with np.load(folder / "weights_0.npz", allow_pickle=False) as weights:
        h, z = forward(weights, "constantV_8_2_0")
        random_h, _ = forward(weights, "constantV_8_2_1")
        copying_h, _ = forward(weights, "frequencyV_8_2_0")
    score = z[:, 0, None]

    # Before adding the probes, reproduce the archived per-root squared error.
    errors = (score[after, 0] - old_target[after]) ** 2
    roots = (part == 2) & continuing
    total = np.bincount(parents, errors, minlength=len(states))
    counts = np.bincount(parents, minlength=len(states))
    mse = np.mean(total[roots] / counts[roots])
    reference = json.loads((folder / "meta.json").read_text())["0_constantV_8_2_0"]
    assert abs(mse - reference["held_mse"]) < 1e-6, (block, mse, reference)

    # A candidate goes to the latest split of ANY legal parent. This ensures
    # no test candidate also appears as a training candidate. Ignore terminal
    # boards and use distinct boards for fitting and evaluating the probes.
    split = np.full(len(states), -1)
    np.maximum.at(split, after, part[parents])
    tr, te = (split == 0) & continuing, (split == 2) & continuing
    # Use held-out decision boards with >=2 legal moves, all nonterminal.
    groups = [[idx[u] for u in cs] for s, cs in tree.items()
              if part[idx[s]] == 2 and len(cs) > 1 and all(u in tree for u in cs)]
    ids = np.asarray([cs + [cs[-1]] * (9 - len(cs)) for cs in groups])
    valid = np.arange(9)[None, :] < np.array(list(map(len, groups)))[:, None]
    assert np.all(te[ids])
    draw = Y[ids, 1]

    def chosen(p):
        # Break ties uniformly. Report the true expected draw rate.
        v = p[ids]
        best = valid & (v == v.max(axis=1, keepdims=True))
        return np.mean((draw * best).sum(axis=1) / best.sum(axis=1))

    # The piecewise linear scalar comparison has up to eight slopes.
    knots = np.quantile(score[tr], np.arange(1, 8) / 8)
    spline = np.column_stack([score, np.maximum(0, score - knots)])
    features = {
        "Scalar alone, affine": score,
        "Scalar alone, 8 slopes": spline,
        "Score and stopping logit": z,
        "Eight final hidden units": h,
        "Fixed random hidden layer": random_h,
        "Move-copying hidden layer": copying_h,
        "Original 46 inputs": inputs,
    }
    values = {}
    for name, x in features.items():
        pred = probe(x, tr)
        residual = np.mean((Y[te, 1] - pred[te]) ** 2)
        baseline = np.mean((Y[te, 1] - Y[tr, 1].mean()) ** 2)
        values[name] = [1 - residual / baseline, chosen(pred)]
    values["Unchanged original choice"] = [np.nan, chosen(score[:, 0])]
    values["Uniform choice"] = [np.nan, chosen(np.zeros(len(Y)))]
    values["Best one-move choice"] = [np.nan, draw.max(axis=1).mean()]
    return values, [tr.sum(), te.sum(), len(ids)]


def run():
    results, counts = zip(*(evaluate(b) for b in BLOCKS))
    print("Original MSE reproduced for all 16 fits.")
    print("Mean training boards, test boards, decisions:", np.mean(counts, axis=0))
    print("Percent. SD is across fits. Negative R2 means worse than training mean.")
    print(f"{'Readout':30s} {'Draw R2':>10s} {'Draw rate':>12s} {'Rate SD':>10s}")
    target = np.array([r["Eight final hidden units"][1] for r in results])
    for key in results[0]:
        data = 100 * np.array([r[key] for r in results])
        r2, rate = data.mean(axis=0)
        print(f"{key:30s} {r2:10.3f} {rate:12.3f} {data[:,1].std(ddof=1):10.3f}")
    for key in ("Scalar alone, 8 slopes", "Score and stopping logit",
                "Fixed random hidden layer", "Original 46 inputs"):
        diff = 100 * (target - np.array([r[key][1] for r in results]))
        print(f"Hidden minus {key}: {diff.mean():+.3f} points, "
              f"better in {sum(diff > 0)} of {len(diff)} fits.")


if __name__ == "__main__":
    run()
