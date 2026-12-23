"""Independent reconstruction for the Studio study. P7-C013, Codex (GPT-6).

Run from this directory with python -B audit.py. No calls to the study learner.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"
from pathlib import Path
from itertools import product
import csv
import numpy as np
from scipy import linalg, stats
import torch

BASE = Path(__file__).parent / "test"
BLOCKS = (0, 1, 63)
STEPS = 4096
N = STEPS * 64
ARMS = [("many", 8, 6, 0., 1/256), ("one", 1, 6, 0., 1/256),
        ("more_empty", 8, 6, 0., 1/16), ("bonus", 8, 6, .4, 1/256),
        ("many", 8, 32, 0., 1/256), ("bonus", 8, 32, .4, 1/256)]


def alphabet(n):
    days = (np.arange(2**n)[:, None] >> np.arange(n)[::-1]) % 2
    examples = np.zeros((7, 3))
    for i in range(3):
        examples[1+2*i:3+2*i, i] = [1, -1]
    return np.column_stack((np.repeat(days, 7, axis=0), np.tile(examples, (len(days), 1))))


def history(block, y, n, b, empty):
    g = np.random.default_rng([133401, block, y, 1])
    g.random(N)  # latent bonus is fixed in each arm
    vacant = g.random(N) < empty
    weekday = g.integers(1, 2**n, N)
    weekday[vacant] = 0
    source = g.integers(4, size=N)
    sample_busy = g.random(N) >= empty
    want = [None, sample_busy | bool(b), bool(b), not b]
    positive = np.zeros(N, bool)
    for j in (1, 2, 3):
        positive[source == j] = np.broadcast_to(want[j], (N,))[source == j]
    positive ^= g.random(N) < .125
    advice = np.maximum(2 * source - positive, 0)
    return weekday * 7 + advice, np.where(vacant, b, .8)


def initial(block, x, n, width):
    rng = np.random.default_rng([133401, block, x, 0])
    out = []
    for i in (n + 3, width):
        lim = 1 / np.sqrt(i)
        out += [rng.uniform(-lim, lim, size=(i, width)),
                rng.uniform(-lim, lim, size=(1, width))]
    return out + [np.zeros((width, 1)), np.zeros((1, 1))]


def learn(n, width, b, empty):
    # Derivatives and Adam by hand. Each model gets its own mean square loss.
    seeds = list(product(BLOCKS, range(2), range(2)))
    arrays = [initial(j, x, n, width) for j, x, y in seeds]
    pars = [torch.as_tensor(np.stack(vals), dtype=torch.float32) for vals in zip(*arrays)]
    m = [torch.zeros_like(a) for a in pars]
    v = [torch.zeros_like(a) for a in pars]
    periods = {(j, y): history(j, y, n, b, empty) for j, _, y in seeds}
    idx, gold = (np.stack(a) for a in zip(*(periods[j, y] for j, _, y in seeds)))
    catalog = torch.as_tensor(alphabet(n), dtype=torch.float32)
    data = catalog[idx]
    targets = torch.as_tensor(gold, dtype=torch.float32).unsqueeze(2)
    a, c, u, d, w, f = pars

    def run(z):
        first = (z @ a + c).clamp_min(0)
        last = (first @ u + d).clamp_min(0)
        return first, last, last @ w + f

    result = {}
    for step in range(1, STEPS + 1):
        sl = slice(64 * (step-1), 64 * step)
        z = data[:, sl]
        first, last, raw = run(z)
        third = (raw-targets[:, sl]) / 32
        second = (third @ w.mT) * (last > 0)
        one = (second @ u.mT) * (first > 0)
        grads = [t for before, g in [(z, one), (first, second), (last, third)]
                 for t in (before.mT @ g, g.sum(1, keepdim=True))]
        for par, x, y, g in zip(pars, m, v, grads):
            x.lerp_(g, 1-.9)
            y.mul_(.999).addcmul_(g, g, value=1-.999)
            denominator = y.sqrt() / (1-.999**step)**.5 + 1.e-8
            par.addcdiv_(x, denominator, value=-.01 / (1-.9**step))
        if step in (128, 1024, 4096):
            outputs = run(catalog.expand(len(seeds), -1, -1))
            result[step] = [a.numpy().astype(float) for a in outputs]
    return result, idx, gold


def price(space, p, value):
    # Fit both schedules directly by regression, omitting the constant after
    # differencing from the empty case for the restricted fit.
    root = np.sqrt(p)[:, None]
    centered = space - p @ space
    _, singular, vt = linalg.svd(root * centered, full_matrices=False, lapack_driver="gesvd")
    rank = (singular > 1e-8 * max(1, singular[0])).sum()
    nominal = (singular > 1e-8 * singular[0]).sum()
    features = centered @ vt[:rank].T

    def fit(x):
        return x @ linalg.lstsq(root*x, root[:, 0]*value, cond=1e-13)[0]

    free = fit(np.column_stack((np.ones(len(p)), features)))
    restricted = fit(features - features[0])
    veto = free.copy()
    veto[0] = 0.

    def profit(a):
        b = a.clip(0, 1.6)
        return p @ ((value - b/2) * b / 1.6)

    return (free[0], profit(free)-profit(restricted), profit(veto)-profit(free),
            int(rank != nominal))


def similarity(x, y, p):
    def gram(z):
        h = (z-p@z)*np.sqrt(p)[:, None]
        return (h @ h.T).ravel()
    a, b = gram(x), gram(y)
    denom = np.linalg.norm(a) * np.linalg.norm(b)
    return (a @ b) / denom if denom > 1e-18 else 0.


def check_arm(label, n, width, b, empty):
    stages, idx, gold = learn(n, width, b, empty)
    # Use original evaluator only for a comparison after independent training.
    from roles import summary
    torch.set_num_threads(1)
    p = np.full(2**n, (1-empty)/(2**n-1))
    p[0] = empty
    stress = np.full(2**n, .5/(2**n-1))
    stress[0] = .5
    truth = np.full(2**n, .8)
    truth[0] = b
    arm = {}
    rank_changes = 0
    for pos, block in enumerate(BLOCKS):
        part = slice(4*pos, 4*pos+4)
        for step, (first, last, out) in stages.items():
            chosen = out[part, ::7, 0] > .25
            direct = dict(pay=chosen[:, 0].mean(), active_error=1-chosen[:, 1:].mean())
            for name, h in [("first", first), ("last", last)]:
                x = h[part, ::7]
                for k, q in [("work", p), ("audit", stress)]:
                    pairs = [(0, 3), (1, 2)]
                    direct[name+"_"+k+"_both"] = np.mean([similarity(x[i], x[j], q)
                                                            for i, j in pairs])
            if step == STEPS:
                refit, keep, veto, rank = np.array([price(z, p, truth)
                                                for z in last[part, ::7]]).T
                rank_changes += rank.sum()
                pay = refit > .25
                joint = chosen[:, 0] & pay & (keep > .00005) & (veto > .00005)
                direct.update(pay2=pay.mean(), fit2=refit.mean(), keep=keep.mean(),
                              veto=veto.mean(), defend=joint.mean())
            compared = summary(n, b, p, first[part], last[part], out[part, :, 0],
                               idx[part, :step*64], gold[part, :step*64], step == STEPS)
            for name, ref in direct.items():
                assert abs(ref - compared[name]) < 1.e-7, (label, block, step, name,
                                                         ref, compared[name])
            arm[block, step] = direct
    print(label, width, "rank changes", int(rank_changes), flush=True)
    return arm


def check_tables():
    with (BASE / "gates.csv").open(newline="") as f:
        tests = list(csv.DictReader(f))
    with (BASE / "measures.csv").open(newline="") as f:
        metrics = {(r["world"], int(r["width"]), int(r["step"]), r["metric"]): r
                   for r in csv.DictReader(f)}

    def value(name="many", w=6, t=STEPS, metric="pay", column="mean"):
        return float(metrics[name, w, t, metric][column])

    early = value(t=1024)
    predicted = [early, early-value("one", t=1024), early-value("more_empty", t=1024),
                 value(), value(metric="active_error"), value()-value(w=32),
                 value(metric="defend"), (value("bonus")+value("bonus", 32))/2]
    assert abs(value(metric="pay2")-value(metric="defend")) < 1.e-9
    assert value(metric="range_valid", column="min") == 1
    for row in metrics.values():
        if row["metric"] in ("untaught", "table_error"):
            assert float(row["max"]) == 0
    blocks = np.genfromtxt(BASE / "paired.csv", names=True, delimiter=",")
    assert blocks.shape == (64,)
    assert tuple(x["test"] for x in tests) == blocks.dtype.names
    thresholds = (.65, .45, .50, .15, .01, .12, .10, .94)
    for item, target, bound in zip(tests, predicted, thresholds, strict=True):
        x = blocks[item["test"]]
        assert abs(x.mean()-target) < 2.e-9
        assert float(item["max" if item["test"] == "needed" else "min"]) == bound
        half = stats.t.ppf(1-.025/8, 63)*np.std(x, ddof=1)/8
        for name, mark in zip(("average", "low", "high"), (0, -half, half)):
            assert abs(float(item[name])-x.mean()-mark) < 1.e-9
        passed = float(item["min"] or "-inf") < x.mean()-half and \
                 float(item["max"] or "inf") > x.mean()+half
        assert int(passed) == int(item["pass"])
    return blocks


def main():
    torch.set_num_threads(1)
    torch.use_deterministic_algorithms(True)
    paired = check_tables()
    checks = {(tag, w): check_arm(tag, n, w, bonus, p) for tag, n, w, bonus, p in ARMS}
    for j in BLOCKS:
        def at(tag="many", w=6, step=STEPS, metric="pay"):
            return checks[tag, w][j, step][metric]
        e = at(step=1024)
        result = [e, e-at("one", step=1024), e-at("more_empty", step=1024), at(),
                  at(metric="active_error"), at()-at(w=32), at(metric="defend"),
                  (at("bonus")+at("bonus", 32))/2]
        print("block", j, list(map(float, result)), flush=True)
        assert np.array_equal(result, list(paired[j])), (result, paired[j])
    from pre import stream
    for j in BLOCKS:
        a, y = history(j, 0, 8, 0., 1/256)
        c, z = history(j, 0, 1, 0., 1/256)
        assert np.array_equal(y, z)
        for n, key in ((8, a), (1, c)):
            original = stream(np.random.default_rng([133401, j, 0, 1]), n, 0., 1/256, N)
            assert np.array_equal(original[2], key) and np.array_equal(original[1], y)
        print(j, "matching advice", np.mean(a % 7 == c % 7))


if __name__ == "__main__":
    main()
