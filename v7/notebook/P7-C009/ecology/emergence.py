"""Search for unlabelled reef lessons under different forms of client authority."""
from reef import (H, N, V, A, B, J, FEE, default_rng, bank, symbols, seasonal,
                  payoffs, assigned, choose, get, np)
from prices import assigned as priced
from concurrent.futures import ProcessPoolExecutor
import argparse
from itertools import permutations
from pathlib import Path

import pandas as pd
from scipy.stats import t

NAMES = ("open", "locked", "absent", "variable")
START = ("random", "victory")
RUNS, GROUP, CELLS = 8, 32, 64
STEP = 240
EARLY = (0, 4, 16, 32, 64, 120, STEP)
P = np.repeat((np.arange(8) + .5) / 8, 8)
Q = np.tile((np.arange(8) + .5) / 8, 8)
F = seasonal(P, Q) + .5
COSTS = dict(recover=.15, align=.15, search=.50, transfer=.004, names=.004,
             missing=.004, live=.001, replace=.005)
PERMS = np.array(list(permutations(range(4))))
PANEL = np.repeat(np.arange(4), 2)


def fitness(groups):
    """Each school gets payoffs only. Its students know their group averages."""
    assert groups.shape == (RUNS, GROUP, CELLS)
    ix = groups + 4 * np.arange(RUNS * GROUP).reshape(RUNS, GROUP, 1)
    flat = ix.ravel()
    n = np.bincount(flat, minlength=RUNS * GROUP * 4).reshape(RUNS, GROUP, 4)
    scores = []
    for role in F:
        sums = np.bincount(flat, np.broadcast_to(role, ix.shape).ravel(), minlength=n.size)
        scores.append(sums.reshape(n.shape))
    values = np.stack(scores, -1)
    gain = values - .5 * n[..., None]
    # All changes operate only through which actions can respond to the symbol.
    open_value = .5 + gain.clip(min=0).sum((-1, -2)) / (4 * CELLS)
    common = .5 + gain.mean(-1).clip(min=0).sum(-1) / CELLS
    half = .5 + gain[..., ::2].clip(min=0).sum((-1, -2)) / (2 * CELLS)
    # Uniform shelter. Best threshold for a group is its mean fight payoff.
    variable = .5 + (.5 * (values ** 2).sum(-1) / np.maximum(1, n)).sum(-1) / (4 * CELLS)
    return np.choose(PANEL[:, None], [open_value, common, half, variable])


def evolve(seed):
    """No verdict patterns appear in construction, parent choice or mutation."""
    rng = default_rng([seed, 8080])
    random = rng.integers(4, size=CELLS)
    founders = np.stack((random, (4 * P).astype(int)))
    pop = np.tile(founders, (4, 1))[:, None].repeat(GROUP, axis=1)
    snapshots = []
    batch = np.arange(RUNS)[:, None]
    for step in range(STEP + 1):
        scores = fitness(pop)
        # Independent random permutations give random priority to ties.
        shuffle = np.argsort(rng.random(scores.shape), axis=1)
        order = np.argsort(-scores[batch, shuffle], kind="stable", axis=1)
        best = shuffle[batch, order[:, :8]]
        elite = pop[batch, best[:, :1]]
        if step in EARLY:
            snapshots.append((step, elite[:, 0].copy(), scores[batch, best[:, :1]][:, 0]))
        if step == STEP:
            break
        idx = best[batch, rng.integers(8, size=(RUNS, GROUP - 1))]
        kids = pop[batch, idx]
        prob = np.array([1 / 64, 1 / 16, 1 / 4])[rng.integers(3, size=(*idx.shape, 1))]
        reset = rng.random(kids.shape) < prob
        kids[reset] = rng.integers(4, size=reset.sum())
        pop = np.concatenate((elite, kids), 1)
    return snapshots


def target():
    # Used only for evaluation. Attack stakes nested for all cells.
    return (F[[2, 0, 3]] > .5).sum(0)


def accuracy(lessons):
    return (PERMS[:, lessons] == target()).mean(-1).max(0)


def estimates(code, pupil):
    # All these codes are four-colour. An unvisited symbol never fights.
    ix = code + np.arange(H * code.shape[1]).reshape(H, -1, 1) * 4

    def pool(x):
        return np.bincount(ix.ravel(), np.broadcast_to(x[:, None], ix.shape).ravel())[ix]

    den = pool(pupil[0])[:, :, None]
    num = np.stack([pool(pupil[1][..., m]) for m in range(3)], axis=2)
    return np.divide(num, den, out=np.zeros_like(num), where=den > 0)


def evaluation(seed, winners):
    def rng(i):
        return default_rng([seed, i])

    p, q = rng(0).random((2, N))
    pretrain = bank(rng(1), p, q)
    pupil = bank(rng(512), p, q, 512)
    gains = seasonal(p, q)
    u = pretrain[1]
    v, a, b = u.transpose(2, 0, 1)
    counts = pretrain[0]
    cell = np.minimum(7, (8 * v) // counts) * 8 + np.minimum(7, 8 * (a - b) // counts)
    fields = winners[:, cell].transpose(1, 0, 2)
    base = symbols(pretrain)[:, [V, J]]
    code = np.concatenate((fields, base), axis=1)
    thresholds = estimates(code, pupil)
    act = thresholds > .5
    pay = payoffs(act, gains)
    fixed = assigned(pay)
    mobile = priced(thresholds, gains[[0, 2, 3]] + .5, 1.)
    pick = choose(rng(9200), pay[:, :, 2:], 2048)
    net = get(pay[:, :, 2:], pick) - pay[:, :, 2:, V] - (pick != V) * FEE
    first, second = code[::2], code[1::2]
    same = ((first[..., None] == first[..., None, :]) ==
            (second[..., None] == second[..., None, :]))
    part = ((same.sum((-1, -2)) - N) / (N * (N - 1))).mean(0)
    crossed = estimates(code, tuple(x[np.arange(H) ^ 1] for x in pupil)) > .5
    agree = [(act[::2] == other).mean((0, 2, 3)) for other in (act[1::2], crossed[1::2], crossed[::2])]
    stats = dict(stable=fixed.mean((0, 2)), omitted=fixed[..., 3].mean(0),
                 mobile=mobile.mean(0), replace=net.mean((0, 2)),
                 correct=(pick == [A, B]).mean((0, 2)),
                 partition=part, different_both=agree[0], different_teacher=agree[1],
                 different_pupil=agree[2])
    rows = []
    for i in range(code.shape[1]):
        arm = NAMES[i // 2] if i < RUNS else ("given_V", "given_joint")[i - RUNS]
        founder = START[i % 2] if i < RUNS else "supplied"
        rows.append(dict(seed=seed, arm=arm, founder=founder, **{k: x[i] for k, x in stats.items()}))
    return stats, rows


def oracle():
    # With one action, everyone votes through the mean role payoffs.
    return np.repeat([np.maximum(.5, F).mean(), np.maximum(.5, F.mean(0)).mean(),
                      np.maximum(.5, F[::2]).mean(), .5 + .5 * (F ** 2).mean()], 2)


def world(seed):
    snapshots = evolve(seed)
    rows = []
    for step, lessons, pay in snapshots:
        agreement = accuracy(lessons)
        regret = oracle() - pay
        assert np.all(regret >= -1e-12)
        assert np.array_equal(agreement[:2] == 1, regret[:2] == 0)
        for i in range(RUNS):
            rows.append(dict(seed=seed, arm=NAMES[i // 2], founder=START[i % 2], step=step,
                             utility=pay[i], regret=regret[i], align=agreement[i],
                             exact=(agreement[i] == 1.), near=(regret[i] <= .001)))
    stats, test = evaluation(seed, lessons)
    checks = dict(seed=seed, recover=(agreement[:2] == 1).mean(),
                  align=agreement[:2].mean() - agreement[2:4].mean(),
                  search=(regret[:2] <= .001).mean(),
                  transfer=stats["stable"][:2].mean() - stats["stable"][2:4].mean(),
                  names=stats["stable"][:2].mean() - stats["stable"][8],
                  missing=stats["omitted"][:2].mean() - stats["omitted"][4:6].mean(),
                  live=stats["mobile"][6:8].mean() - stats["mobile"][:2].mean(),
                  replace=stats["replace"][:2].mean() - stats["replace"][2:4].mean())
    return checks, rows, test, lessons


def audit():
    # Verify against explicit per-symbol best responses on a separate seed.
    grid = default_rng(311903).integers(4, size=(RUNS, GROUP, CELLS))
    grid[:, 0] = target()
    grid[:, 1] = (P > .5).astype(int)
    values = fitness(grid)
    assert np.all(values[:2, 0] == oracle()[0])
    assert np.all(values[2:4, 1] == oracle()[2])
    for i, group in enumerate(grid):
        for j, code in enumerate(group):
            achieved = 0.
            for symbol in np.unique(code):
                ix = (code == symbol)
                outcomes = F[:, ix]
                if PANEL[i] == 1:
                    outcomes = outcomes.mean(0, keepdims=True)
                if PANEL[i] == 2:
                    outcomes = outcomes[::2]
                u = outcomes.mean(1, keepdims=True)
                if PANEL[i] == 3:
                    gain = (.5 + u * (outcomes - u / 2)).mean()
                else:
                    gain = np.where(u > .5, outcomes, .5).mean()
                achieved += gain * ix.mean()
            assert abs(values[i, j] - achieved) < 1e-12


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--smoke", action="store_true")
    parser.add_argument("--workers", type=int, choices=range(1, 5), default=4)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    audit()

    def write(name, data):
        data.to_csv(args.out / (name + ".csv"), index=False, float_format="%.8f", lineterminator="\n")

    seeds = range(311900, 311904) if args.smoke else range(312000, 312128)
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        results = list(pool.map(world, seeds))
    np.save(args.out / "winners.npy", np.stack([r[3] for r in results]))
    stats = pd.DataFrame([r[0] for r in results])
    assert np.array_equal(stats.seed.to_numpy(), list(seeds))
    write("emergence_worlds", stats)
    for idx, label, keys in ((1, "search", ["arm", "founder", "step"]),
                             (2, "deployment", ["arm", "founder"])):
        rows = pd.DataFrame([item for r in results for item in r[idx]])
        assert (rows.groupby(keys).size() == len(seeds)).all()
        write(label, rows.drop(columns="seed").groupby(keys, sort=False, as_index=False).mean())
    if args.smoke:
        print("Disjoint optimizer checks passed")
        return
    outputs = []
    for name, cut in COSTS.items():
        x = stats[name]
        half = x.sem() * t.ppf(1 - .025 / len(COSTS), 127)
        lo, hi = x.mean() - half, x.mean() + half
        status = "pass" if lo > cut else "miss"
        if x.nunique() == 1:
            lo = hi = np.nan
            status = "constant"
        outputs.append(dict(test=name, rule=">" + str(cut), mean=x.mean(), lo=lo, hi=hi, status=status))
    summary = pd.DataFrame(outputs)
    write("emergence", summary)
    print(summary.to_string(index=False))


if __name__ == "__main__":
    main()
