"""Rebuild public decisions, market witnesses and held-back profits from P7-C001."""
from pathlib import Path
import csv
import sys
import numpy as np

HERE = Path(__file__).resolve().parent
PRIOR = HERE.parent / "P7-C001"
M = .15


def save(path, rows):
    it = iter(rows)
    first = next(it)
    def nice(x):
        if isinstance(x, (float, np.floating)):
            assert np.isfinite(x)
            return "%.11g" % x
        return x
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, list(first), lineterminator="\n")
        w.writeheader()
        for row in (first, *it):
            assert row.keys() == first.keys()
            w.writerow({k:nice(x) for k, x in row.items()})


def read(work, first, n, widths=(32,), *, world="count"):
    sys.path.insert(1, str(PRIOR))
    from erase_test import FEES, FEASIBLE, namefile
    raw = []
    for w in widths:
        block = []
        for s in range(first, first+n):
            with np.load(namefile(work, world, s, w)) as data:
                # Prices of both lessons are paid on each use, before any procedure.
                t = data["returns"].sum(0)[:, [4, 0]].transpose(2, 4, 0, 1, 3)
                block.append(np.where(FEASIBLE, t-FEES, -np.inf))
        raw.append(block)
    x = np.stack(raw)   # width, id, sponsor A/B/C, sign, market/test, practice, plan
    y = x[..., 0, :, :].round(11).argmax(-1)
    payoff = lambda g, i, j: np.take_along_axis(x[..., g, i, :], y[..., j, None], -1)[..., 0]
    l = payoff(0, 1, 0)-payoff(0, 0, 0)
    h = payoff(0, 1, 1)-payoff(0, 0, 1)
    t = payoff(0, 1, 1)-payoff(0, 0, 0)
    assert np.all((l < t+1.e-10) & (t < h+1.e-10))
    # Tie treatment agrees with the prior offices in numerical near-ties.
    l = np.clip(l, 0, M)
    h = np.maximum(l, np.clip(h, 0, M))
    x0, x1 = payoff(1, 0, 0), payoff(1, 1, 1)
    return np.stack((l, h, t, x1-x0, x0), -1)


def steady(x):
    l, h = x[..., 0], x[..., 1]
    w = (h-l)/M
    p = np.divide(l, M-h+l, where=w<1-1.e-12, out=np.full_like(w, .5))
    # A wholly frozen office gets a fair initial draw.
    return w, p, .5*M*p*(1-p)*w**2


def gross(cut, difference):
    cut = np.clip(cut, 0, M)
    return cut*(difference-cut/2)/M


def baseline(x):
    w, p, s = steady(x)
    return gross(p*M, x[..., 3])-s


def prepare(work, label):
    if label == "development":
        arr = read(work, 7101, 96, (8, 32, 96))
    elif label == "buyers":
        arr = read(work, 12001, 448)  # 192 in the market and 256 for evaluation
    else:
        raise ValueError(label)
    np.save(work/(label+".npy"), arr)
    print(label, arr.shape)


if __name__ == "__main__":
    prepare(Path(sys.argv[1]), sys.argv[2])
