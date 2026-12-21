"""P7-C010. Read only Hex development keys 0 through 5, save reproducible summaries."""
import csv
from io import StringIO
from itertools import product
import json
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "hex"))
from credit import centered, find_task
from verify import physical, bits

MASK = np.arange(512)
TAKE = (MASK[:, None] >> np.arange(9)) & 1
FIVE = TAKE.sum(1) == 5


def read(root, key, name):
    assert key in range(6) and name in ("pupil", "test")
    with np.load(root / "data" / f"{key}_{name}.npz") as data:
        truth = np.unpackbits(data["truth"], axis=-1)
        counts = (truth*FIVE) @ TAKE
        x = np.dstack([data["histogram"][:, :, :-1], counts/256])
        # All job columns in the contract search except the duplicate.
        y = np.delete(data["demand"].astype(float), 8, axis=-1)
        return x, y, data["boards"], truth


def position(packed, truth):
    # From the board identity recover a naming of the nine holes consistent
    # with the stored truth table. Equivalent permutations need not be unique.
    fixed = np.unpackbits(packed)
    holes = np.flatnonzero(fixed[:169])
    red = np.flatnonzero(fixed[169:338])
    blue = np.setdiff1d(np.arange(169), np.r_[holes, red])
    natural = bits(physical(np.r_[holes, red, blue], 13, 9, 0)[0][-1], 9)
    for perm in product(*(np.flatnonzero(natural@TAKE == n) for n in truth@TAKE)):
        if len(set(perm)) == 9 and np.array_equal(natural[TAKE @ (1 << np.array(perm))], truth):
            grid = np.full(169, "B")
            grid[red] = "R"
            grid[holes[list(perm)]] = list("012345678")
            return ["".join(line) for line in grid.reshape(13, 13)]
    raise ValueError("no physical realization")


def witness(x, y, packed, truth):
    def integer(a):
        scale = 1
        while np.any(a*float(scale) != np.rint(a*float(scale))):
            scale *= 2
        z = np.frompyfunc(int, 1, 1)(a*float(scale))
        assert np.array_equal(z/float(scale), a)
        return (9*z-z.sum(1, keepdims=True)).astype(object), 9*scale

    u, sx = integer(x)
    v, sy = integer(y)
    u, v = u.reshape(-1, 8), v.reshape(-1, 15)
    return dict(x_scale=sx, y_scale=sy, gram=(u.T@u).tolist(),
                cross=(u.T@v).tolist(), norms=(v*v).sum(0).tolist(),
                positions=[position(packed[n], truth[n]) for n in (10, 1424)])


def compare(x, y, probe, truth, dimension, weight, rank):
    # Last signed band omitted as an affine redundancy. Feature 8 restores
    # the number of disputed sites assigned Red, through a single event.
    n = len(x)*9
    X = centered(x[..., :dimension]).reshape(n, -1)
    Y = centered(y).reshape(n, -1)
    size = np.linalg.norm(Y, axis=0)
    Y = Y/size
    s, v = np.linalg.eigh(X.T@X)
    assert s[0] > 1.e-10*s[-1]
    a = v/np.sqrt(s)
    b = a.T@X.T@Y
    weights = np.full(15, (1-weight)/14)
    weights[0] = weight
    lam, u = np.linalg.eigh((b*weights)@b.T)
    dirs = u[:, -rank:]
    coefficients = a@dirs@(dirs.T@b)
    if dimension == 7 and rank == 1:
        hist = np.dstack([x[..., :7], 1-x[..., :7].sum(-1)])
        r, value, _ = find_task(hist, y, weights)
        score = centered(hist).reshape(n, -1) @ r
        score /= np.linalg.norm(score)
        np.testing.assert_allclose(value, lam[-1], atol=1e-11)
        np.testing.assert_allclose(X@coefficients, np.outer(score, score@Y), atol=1e-11)

    # Judge on job 0 only (Red perfect, Blue uniform), test split.
    pred = centered(probe[..., :dimension])@coefficients[:, 0]*size[0]
    actual = centered(truth)[..., 0]
    r2 = 1-((pred-actual)**2).sum()/(actual**2).sum()
    i, j = np.triu_indices(9, 1)
    d, q = actual[:, i]-actual[:, j], pred[:, i]-pred[:, j]
    substantial = abs(d) > 1.e-6
    tie = abs(q) < 1.e-10
    missed = np.where(tie, .5, (d*q < 0).astype(float))
    loss = (missed*abs(d)).sum()/abs(d).sum()
    selected = (pred.max(1, keepdims=True)-pred) < 1.e-10
    gain = ((selected*actual).sum(1)/selected.sum(1)).sum()/actual.max(1).sum()
    stamp = None
    if rank == 1:
        floor = .99*lam[-1]
        # Ignoring job 0 entirely would cost too much.
        assert floor > lam[-2] and floor > np.linalg.eigvalsh(
            (b[:, 1:]*weights[1:])@b[:, 1:].T)[-1]
        # Each row is one contrast in the discovery eigenbasis.
        contrasts = (probe[:, i, :dimension]-probe[:, j, :dimension])@a@u
        first = contrasts[..., -1]**2
        rest = (contrasts[..., :-1]**2)@((lam[-1]-floor)/(floor-lam[:-1]))
        assert np.all((first+rest == 0) | (abs(first-rest) > 1e-9*(first+rest)))
        forced = first > rest
        assert not np.any(tie & forced)
        stamp = (forced*np.sign(q)*np.sign(d))[substantial]

    return [lam[-rank:].sum(), (dirs.T@b[:, 0])@(dirs.T@b[:, 0]),
            r2, missed[substantial].mean(), loss, gain], stamp


def main(root, write):
    output = StringIO()
    table = csv.writer(output, lineterminator="\n")
    table.writerow(["key", "features", "smart_weight", "grades", "fit_all", "fit_smart",
                    "test_r2", "misorder", "lost_stakes", "first_gain"])
    forced = StringIO()
    signs = csv.writer(forced, lineterminator="\n")
    signs.writerow(["key", "untied", "equal_good", "equal_bad", "priority_good",
                    "priority_bad", "good_to_bad", "bad_to_good"])
    for key in range(6):
        x, y, ids, _ = read(root, key, "pupil")
        z, t, packed, truth = read(root, key, "test")
        assert not set(map(bytes, ids)).intersection(map(bytes, packed))
        if key == 0:
            record = json.dumps(witness(x, y, packed, truth), indent=2)+"\n"
        results = []
        for dim, weight, m in ((7, 1/15, 1), (7, 1/15, 2), (7, 4/5, 1), (8, 1/15, 2)):
            metrics, stamp = compare(x, y, z, t, dim, weight, m)
            if stamp is not None:
                results.append(stamp)
            table.writerow([key, dim, "1/15" if weight < .5 else "4/5", m,
                            *[f"{a:.7f}" for a in metrics]])
        lo, hi = results
        signs.writerow([key, len(lo), (lo > 0).sum(), (lo < 0).sum(), (hi > 0).sum(),
                        (hi < 0).sum(), ((lo > 0) & (hi < 0)).sum(), ((lo < 0) & (hi > 0)).sum()])
    for name, body in [("witness.json", record), ("capacity.csv", output.getvalue()),
                       ("pressure.csv", forced.getvalue())]:
        path = HERE / name
        if write:
            path.write_text(body, encoding="utf-8", newline="\n")
        else:
            assert path.read_text(encoding="utf-8") == body
        print(name, "written" if write else "matches")


if __name__ == "__main__":
    main(Path(sys.argv[1]), "--write" in sys.argv[2:])
