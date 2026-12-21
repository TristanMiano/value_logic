"""Can merging behaviorally equivalent addresses restore a lost direction of selection?"""
from emergence import (RUNS, GROUP, CELLS, F, START, STEP, accuracy, oracle,
                       evolve, evaluation, default_rng, np)
import argparse
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import pandas as pd
from scipy.stats import t

ARMS = ("use", "local", "blind", "missing")
LONG = 960
RECORDS = (0, 4, 16, 32, 64, 120, STEP, 480, LONG)
MARGINS = dict(typical=.75, wait=.30, information=.05, privacy=.25, teach=.005, deploy=.008)
FOUNDER = np.tile(np.arange(2), 4)


def reactions(codes):
    """Value, full feedback, partial feedback and active addresses."""
    ix = codes + 4 * np.arange(codes.size // CELLS).reshape(*codes.shape[:-1], 1)
    address = ix.ravel()
    num = 4 * (codes.size // CELLS)

    def counts(adv):
        val = np.bincount(address, np.broadcast_to(adv, codes.shape).ravel(), minlength=num)
        return val.reshape(*codes.shape[:-1], 4)

    v, a, b = [counts(F[j] - .5) for j in (0, 2, 3)]
    active = np.bincount(address, minlength=num).reshape(*v.shape) > 0
    gain = (2 * v.clip(min=0) + a.clip(min=0) + b.clip(min=0)).sum(-1)
    # Compress the *observed* action triples, ignoring address numbers.
    partial = 2 * (v > 0) + (a > 0)
    full = partial + 4 * (b > 0)
    return .5 + gain / (4 * CELLS), full, partial, active


def aliases(profile, active):
    """Return the lowest occupied address with the same profile, per address."""
    same = (profile[..., :, None] == profile[..., None, :]) & active[..., None, :]
    return same.argmax(-1)


def blind_maps(rng, full, active):
    """Random active-pair merging using only the number of distinct responses."""
    canonical = aliases(full, active)
    count = ((canonical == np.arange(4)) & active).sum(-1)[:, None]
    mask = np.broadcast_to(active[:, None, :], (2, GROUP - 1, 4)).copy()
    ids = np.broadcast_to(np.arange(4), mask.shape).copy()
    for _ in range(3):
        again = mask.sum(-1) > count
        if not again.any():
            break
        priorities = rng.random(mask.shape)
        order = np.argsort(np.where(mask, priorities, np.inf), axis=-1)
        old, new = order[..., :1], order[..., 1:2]
        ids = np.where((ids == old) & again[..., None], new, ids)
        mask &= ~((np.arange(4) == old) & again[..., None])
    assert np.all(mask.sum(-1) == count)
    return ids


def history(seed, initial):
    rng = default_rng([seed, 940])
    winner = initial[FOUNDER].copy()
    snapshots = []
    for step in range(LONG + 1):
        n = len(winner)
        if step in RECORDS and step != STEP:
            snapshots.append((step, winner.copy()))
        if step == LONG:
            break
        base = winner.copy()
        children = np.broadcast_to(base[:, None, :], (n, GROUP - 1, CELLS)).copy()
        if step < STEP:
            _, full, partial, active = reactions(winner)
            for a, b, profile in ((0, 2, full), (6, 8, partial)):
                rename = aliases(profile[a:b], active[a:b])
                merged = np.take_along_axis(rename, winner[a:b], axis=1)
                children[a:b] = merged[:, None]
                if step in RECORDS and a == 0:
                    assert np.array_equal(reactions(merged)[0], reactions(winner[a:b])[0])
            rename = blind_maps(rng, full[4:6], active[4:6])
            children[4:6] = np.take_along_axis(rename, children[4:6], axis=-1)
        batch = np.arange(n)[:, None]
        cols = np.arange(GROUP - 1)
        pos = rng.integers(CELLS, size=(n, GROUP - 1))
        children[batch, cols, pos] = rng.integers(4, size=pos.shape)
        all_proposals = np.concatenate((base[:, None], children), axis=1)
        value = reactions(all_proposals)[0]
        # Break ties across parent and all neighbors uniformly.
        tied = value == value.max(1, keepdims=True)
        selected = (tied * rng.random(value.shape)).argmax(1)
        winner = all_proposals[np.arange(n), selected]
        if step == STEP - 1:
            snapshots.append((STEP, winner.copy()))
            winner = winner[2:4]  # only Local continues past 240
    return snapshots


def diagnostic(winners):
    value, full, _, active = reactions(winners)
    coverage = ((aliases(full, active) == np.arange(4)) & active).sum(-1)
    fit = accuracy(winners)
    assert np.array_equal(value == oracle()[0], fit == 1)
    return value, fit, coverage


def world(seed):
    earlier = evolve(seed)
    original = earlier[-1][1]
    records = history(seed, earlier[0][1][:2])
    steps = []
    for step, programs in records:
        if step == STEP:
            winners = programs
        if step == LONG:
            longer = programs
        value, fit, coverage = diagnostic(programs)
        for i in range(len(programs)):
            arm = ARMS[i // 2] if step <= STEP else "local"
            steps.append(dict(seed=seed, arm=arm, founder=START[i % 2], step=step,
                              value=value[i], align=fit[i], exact=(fit[i] == 1),
                              coverage=coverage[i]))
    baseline = original.copy()
    baseline[2:4] = longer
    # Match deployment worlds and initial streams. Binomial sampling can
    # consume different numbers of draws. The pair is at the world level.
    stats, test = evaluation(seed, winners)
    prior, oldtest = evaluation(seed, baseline)
    for i in range(RUNS):
        test[i]["arm"] = ARMS[i // 2]
    for i in (2, 3):
        oldtest[i]["arm"] = "long"
    test = test + oldtest[:4]
    fit = accuracy(winners)
    exact = (fit == 1).reshape(4, 2).mean(1)
    rows = dict(seed=seed, typical=exact[0], wait=exact[0] - (accuracy(longer) == 1).mean(),
                information=exact[0] - exact[2], privacy=exact[0] - exact[3],
                teach=(stats["stable"][:2] - prior["stable"][:2]).mean(),
                deploy=(stats["replace"][:2] - prior["replace"][:2]).mean())
    for previous_step, previous, _ in earlier:
        old_value, old_fit, old_coverage = diagnostic(previous[:2])
        for i in (0, 1):
            steps.append(dict(seed=seed, arm="open", founder=START[i], step=previous_step,
                              value=old_value[i], align=old_fit[i], exact=(old_fit[i] == 1),
                              coverage=old_coverage[i]))
    return rows, steps, test, winners


def audit_lemma():
    # Explicit trap once arbitrary mixtures can express unrepresented profiles.
    # Two copies of each payoff pair give eight states, two client roles.
    matrix = np.repeat([[3, -1], [-1, 3], [1, -3], [-3, 1]], 2, axis=0)
    labels = np.repeat([0, 1], 4)
    def quality(partition):
        sums = np.stack([matrix[partition == colour].sum(0) for colour in (0, 1)])
        return sums.clip(min=0).sum()
    assert quality(labels) == 8
    assert quality(matrix[:, 0] > 0) == 16
    for idx in range(8):
        neighbor = labels.copy()
        neighbor[idx] = 1 - neighbor[idx]
        assert quality(neighbor) == 6
        isolated = np.arange(8) == idx
        assert quality(isolated) == 4
    # Exact grid identity and best single-cell neighbor after coalescence.
    np.testing.assert_array_equal(F.mean(0) - .5, (F[0] - .5) * (1 - (F[2] - F[3]) / 2))
    grid = default_rng(312903).integers(4, size=(128, CELLS))
    start, full, _, active = reactions(grid)
    merged = np.take_along_axis(aliases(full, active), grid, axis=1)
    np.testing.assert_array_equal(start, reactions(merged)[0])
    for here, old in zip(merged, start):
        changes = np.broadcast_to(here, (CELLS, 4, CELLS)).copy()
        changes[np.arange(CELLS), :, np.arange(CELLS)] = np.arange(4)
        assert reactions(changes)[0].max() > old


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--smoke", action="store_true")
    parser.add_argument("--workers", type=int, choices=range(1, 5), default=4)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    audit_lemma()

    def write(name, data):
        data.to_csv(args.out / (name + ".csv"), index=False, float_format="%.8f", lineterminator="\n")

    seeds = range(312900, 312904) if args.smoke else range(313000, 313128)
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        results = list(pool.map(world, seeds))
    np.save(args.out / "repair_winners.npy", np.stack([r[3] for r in results]))
    stats = pd.DataFrame([r[0] for r in results])
    assert np.array_equal(stats.seed.to_numpy(), list(seeds))
    write("repair_worlds", stats)
    for idx, label, keys in ((1, "repair_steps", ["arm", "founder", "step"]),
                             (2, "repair_use", ["arm", "founder"])):
        rows = pd.DataFrame([item for res in results for item in res[idx]])
        assert (rows.groupby(keys).size() == len(seeds)).all()
        write(label, rows.drop(columns="seed").groupby(keys, sort=False, as_index=False).mean())
    if args.smoke:
        print("Repair checks passed")
        return
    items = []
    for name, cut in MARGINS.items():
        x = stats[name]
        half = x.sem() * t.ppf(1 - .025 / len(MARGINS), 127)
        lo, hi = x.mean() - half, x.mean() + half
        status = "pass" if lo > cut else "miss"
        if x.nunique() == 1:
            lo = hi = np.nan
            status = "constant"
        items.append(dict(test=name, rule=">" + str(cut), mean=x.mean(), lo=lo, hi=hi, status=status))
    summary = pd.DataFrame(items)
    write("repair", summary)
    print(summary.to_string(index=False))


if __name__ == "__main__":
    main()
