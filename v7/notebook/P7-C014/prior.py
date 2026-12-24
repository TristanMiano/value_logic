"""P7-C014. Codex (GPT-6). Retrospective checks on C012 and C011.

Run as a standalone script with one destination CSV path. CPU NumPy and
PyTorch. C012 uses the original simulation, C011 only its archived weights.
"""
from copy import deepcopy
from itertools import combinations
from pathlib import Path
import csv
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
FOUNDERS = ROOT / "P7-C012" / "founders"
sys.path.insert(0, str(FOUNDERS))
from beam import Judge, contracts, schedule

STAGES = ("one", "only", "both", "usual", "eighth")
OLD = dict(age=(0, 4), cover=(3, 7), actual=(0, 7), left=(1, 7),
           right=(2, 7), nav=(0, 5), clock=(0, 6))
FEES = (.01, .02, .05, .10, .15, .20, .40, .60, .70, .80, 1., 1.5, 2., 2.51, 3., 4.)


def replay():
    # Replicate the relevant branches of C012 founders/study.py, measure().
    assert schedule("one") == [0, 5]
    assert schedule("both") == [0, 5, 6, 7]
    assert schedule("replace") == [1, 2, 3, 5, 6, 7]
    rows = []
    for seed in range(715820, 715820 + 28):
        net = Judge(seed + 5000, contracts(seed, 32))
        assert not np.any(net.examine())
        one = net.career("one").examine()
        only = deepcopy(net).career("one").examine()
        both = net.career("both").examine()
        usual = deepcopy(net).scale(1.).examine()
        eighth = deepcopy(net).scale(.125).examine()
        oracle = net.y.detach().numpy().astype(float).reshape(-1, 2, 2, 4)
        rows.append(np.stack([one, only, both, usual, eighth, oracle]).reshape(6, 32, 2, 8))
    return np.concatenate(rows, axis=1)


def panels():
    values = replay()
    with (FOUNDERS / "estimates.csv").open(encoding="utf-8") as stream:
        means = {r["key"]: float(r["mean"]) for r in csv.DictReader(stream)}
    pairs = list(combinations(range(8), 2))
    i, j = np.array(pairs).T
    bids = values[..., j] - values[..., i]
    print("Largest absolute learned bid", np.max(np.abs(bids[:-1])))
    assert np.abs(bids).max() < max(FEES)
    distance = np.abs(bids[:, :, 0] - bids[:, :, 1])
    delta = values[-1, :, 0, 5] - values[-1, :, 1, 5]
    np.testing.assert_allclose(distance[-1].mean(axis=1), 6 * delta / 7, rtol=1e-6)
    for k, stage in enumerate(STAGES):
        for name, trade in OLD.items():
            delta = distance[k, :, pairs.index(trade)]
            np.testing.assert_allclose(delta.mean(), means[stage + "_" + name + "_gap"],
                                       atol=2e-5, rtol=0)

    def summary(menu, trades, gaps, fee=""):
        p = gaps[..., [pairs.index(t) for t in trades]].mean(axis=-1)
        first, only, both, usual, eighth, oracle = p.mean(axis=1)
        return dict(menu=menu, offers=len(trades), fee_radius=fee, one=first, only=only,
                    both=both, usual=usual, eighth=eighth, oracle=oracle, pairs=p.shape[1],
                    grew_vs_one=int((p[2] > p[0]).sum()),
                    grew_vs_only=int((p[2] > p[1]).sum()),
                    min_change_vs_one=(p[2] - p[0]).min())

    groups = {
        "all": pairs, "C012": list(OLD.values()), "retire": [OLD["age"]],
        "backups": [OLD["left"], OLD["right"]],
        "one_support": list(combinations(schedule("one"), 2)),
        "both_support": list(combinations(schedule("both"), 2)),
        "insured_support": list(combinations(schedule("replace"), 2)),
        "dark": list(combinations(range(4), 2)),
        "lit": list(combinations(range(4, 8), 2)),
        "cross": [(a, b) for a, b in pairs if a < 4 <= b],
    }
    rows = {name: summary(name, trades, distance) for name, trades in groups.items()}
    decrease = rows["retire"]["one"] - rows["retire"]["both"]
    increase = rows["backups"]["both"] - rows["backups"]["one"]
    print("Critical weight on retirement", increase / (increase + decrease))
    yield from rows.values()
    for fee in FEES:
        # Exact choice disagreement under a common price uniform on [-fee, fee].
        clipped = bids.clip(-fee, fee)
        gaps = np.abs(clipped[:, :, 0] - clipped[:, :, 1]) / (2 * fee)
        for name in ["all", "C012", "one_support", "both_support"]:
            yield summary(name, groups[name], gaps, fee)


def committees():
    # Reconstruct the C011 over-scaled execution arm in renew/mandates.py.
    with np.load(ROOT / "P7-C011/renew/tables/offices.npz") as archive:
        g = archive["g"][[0, 2]].astype(float)   # clear, past in houses.NAMES
    x = ((np.arange(32)[:, None] >> np.arange(5)) & 1).astype(float)
    h = g[..., 5:].reshape(2, 448, 6, 7)
    t = np.tanh(np.einsum("...ha,ia->...hi", h[..., :5], x - .5) + h[..., 5:6])
    v = np.einsum("...a,ia->...i", g[..., :5], x - .5) + np.sum(t * h[..., 6:7], axis=-2)
    e = np.array([.1, .2, .3, .2, .2])
    z = v @ np.where(x[:, None, :] == x[None, :, :], 1 - e, e).prod(axis=-1)
    w = 1.35 * z
    assert max(np.ptp(v, axis=-1).max(), np.ptp(w, axis=-1).max()) < 4
    d = w[1] - w[0]
    d -= d.mean(axis=-1, keepdims=True)
    weight = np.zeros((448, 1))
    for _ in range(32):
        target = z[0] + weight * (z[1] - z[0])
        weight = np.clip(((d * (target - w[0])).mean(axis=-1, keepdims=True) + .025 * weight)
                         / ((d * d).mean(axis=-1, keepdims=True) + .025), 0., 1.)
    old, other = v[..., x[:, 2] == 1] - v[..., x[:, 2] == 0]
    new = old + weight * (other - old)
    switch = (old <= .20).all(axis=1) & (new > .20).all(axis=1)
    dormant = (other > .20).all(axis=1)
    assert switch.sum() == 243 and np.all(~switch | dormant)
    a, b = old[switch], new[switch]
    print("Switched / other already buys / both", switch.sum(), dormant.sum(), (switch & dormant).sum())
    print("Originally positive, negative, mixed", (a > 0).all(1).sum(), (a < 0).all(1).sum(),
          ((a.min(1) < 0) & (a.max(1) > 0)).sum())
    print("Max abs start within .05, .02", *((np.abs(a).max(1) <= eps).sum() for eps in [.05, .02]))
    print("Minimum gain, negative to buying", (b - a).min(), (a < 0).sum())


if __name__ == "__main__":
    committees()
    data = list(panels())
    with Path(sys.argv[1]).open("w", encoding="utf-8", newline="") as out:
        writer = csv.DictWriter(out, list(data[0]), lineterminator="\n")
        writer.writeheader()
        for row in data:
            writer.writerow({k: ("%.10g" % v if isinstance(v, (float, np.floating)) else v)
                             for k, v in row.items()})
