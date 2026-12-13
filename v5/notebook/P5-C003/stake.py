"""Learning from private purchases and receipts. See stake_plan.md."""
from argparse import ArgumentParser
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np

methods = ("local", "shared", "shift", "staged", "protect")
counts = (1536, 12288)
stops = (1, 4, 16, 64)
names = ("accuracy", "raw_mae", "extreme", "training", "operation", "regret",
         "worst", "forecast", "last_profit", "last_regret", "brier", "gap_cost")


def profit(t, x):
    u = np.vstack((t, 1 - x[:-1]))
    return (1. + x * (2 * u - x)) / 8


def losses(t, x, stakes):
    a = np.vstack((t, 1 - x[:-1]))
    a[:-1] -= stakes[:-1] * x[1:]
    return (np.maximum(0., a)**2 - 2 * a * x + x**2) / 8


def start(rng, t, size):
    # Current counts grouped by whether the previous trader bought.
    plus = rng.binomial(size, .5, size=t.size)
    n = np.stack((plus, size - plus))
    # Within each verdict, number whose verdict disagrees with its low cost.
    wrong = rng.binomial(n, .5 * (1 - t))
    return n, wrong


def batch(rng, t, x, ori, size):
    """Simulate full joint settlement counts, including simultaneous learning."""
    n, wrong = start(rng, t, size)
    k, next_x = np.zeros_like(x), np.zeros_like(x)
    for i in range(4):
        # New decisions depend only on verdict and fresh cost.
        y = ori[i] * x[i]
        prob = np.stack(((1 + y) * .5, (1 - y) * .5))
        buys = rng.binomial(n - wrong, prob)
        bad = rng.binomial(wrong, prob)
        buys += bad
        total = buys[0] + buys[1]
        k[i] = (total - 2 * (bad[0] + bad[1])) / np.maximum(total, 1)
        if i:
            # The upstream trader sees the successor's decision via transfer.
            next_x[i - 1] = abs(2 * (buys[0] + n[1] - buys[1]) / size - 1)
        if i == 3:
            break
        # Disagreement with low cost is possible only among purchases on
        # the high threshold branch or refusals on the low threshold branch.
        r = x[i] / (1 + x[i])
        trials = np.stack((np.where(y > 0, buys[0], buys[1]),
                           np.where(y > 0, n[1] - buys[1], n[0] - buys[0])))
        wrong = rng.binomial(trials, r)
        n = np.stack((total, size - total))
    return k, next_x


def local(rng, t, x, ori, stakes, budget):
    training = np.zeros_like(t)
    for size in (budget // 48, budget // 16, budget // 6):
        for _ in range(4):
            training += (size / budget) * profit(t, x).mean(axis=0)
            k, next_x = batch(rng, t, x, ori, size)
            x = np.clip(k - stakes * next_x, 0, 1)
    return x, training


def staged(rng, t, x, c, protect, budget):
    # The one learner's actual purchases are independent of incoming
    # agreement. In this arm fresh cases from each quarter can be marginalized.
    training = np.zeros_like(t)
    for i in range(4):
        training += profit(t, x).mean(axis=0) / 4
        n = rng.binomial(budget // 4, .5, size=t.size)
        u = t if i == 0 else 1 - x[i - 1]
        wrong = rng.binomial(n, (1 - u) / 2)
        raw = np.clip((n - 2 * wrong) / np.maximum(1, n), 0, 1)
        if protect:
            cut = c if i % 2 == 0 else 1 - c
            side = np.where(raw == cut, rng.choice((-1, 1), size=t.size),
                            np.sign(raw - cut))
            raw = cut + side * np.maximum(.125, np.abs(raw - cut))
        x[i] = raw
    return x, training


def trial(case):
    index, budget_index, repetitions, path = case
    method = methods[index]
    budget = counts[budget_index]
    rng = np.random.default_rng((711421, index, budget_index))
    c, gap, side = np.indices((3, 2, 2, repetitions))[:3].reshape(3, -1)
    c, gap, side = .25 * (1 + c), np.where(gap, .125, 1/32), 2 * side - 1
    t = original = c + gap * side
    training = operation = regret = worst = np.zeros_like(t)
    results = []
    for g in range(1, max(stops) + 1):
        ori = rng.choice((-1, 1), (4, t.size))
        x = np.full((4, t.size), .5)
        stakes = np.zeros_like(x)
        if method in ("shared", "shift"):
            cut = c
            if method == "shift":
                cut = c + rng.choice((-1, 1), t.size) / 16
            stakes[0], stakes[1] = cut / 4, (1 - cut) / 4
        if method in ("staged", "protect"):
            x, teach = staged(rng, t, x, c, method == "protect", budget)
        else:
            x, teach = local(rng, t, x, ori, stakes, budget)
        p = profit(t, x).mean(axis=0)
        loss = losses(t, x, stakes)
        assert loss.min() > -1e-12
        training = training + teach
        operation = operation + p
        regret = regret + loss.mean(axis=0)
        worst = np.maximum(worst, loss.max(axis=0))
        t = 1 - x[-1]
        if g in stops:
            accuracy = .5 + .5 * side * np.sign(t - c)
            row = np.array((accuracy, np.abs(t - original),
                            np.minimum(t, 1-t) < 1/32, training/g, operation/g,
                            regret/g, worst, t, p, loss.mean(axis=0),
                            (t-original)**2, gap*(1-accuracy)))
            results.append(row.reshape(len(names), 3, 2, 2, repetitions))
    results = np.array(results)
    # Store first and second moments separately for each stratum, plus maxima.
    moments = np.stack((results.mean(-1), (results**2).mean(-1), results.max(-1)))
    np.save(path / f"cell{index}_{budget_index}.npy", moments)
    return method, budget


def report(a, reps, detail):
    # Cells are independent with equal sample sizes.
    for j in range(len(counts)):
        for gap in (0, 1):
            for g in range(len(stops)):
                if g not in (0, 3) and not detail:
                    continue
                print("budget", counts[j], "gap", (1/32, 1/8)[gap], "groups", stops[g])
                print("arm       acc  se    MAE    extr    train    live   meanLoss meanMax maximum lastPay")
                for i, name in enumerate(methods):
                    v, w, mx = a[i, j, :, g, :, :, gap, :]
                    err = np.sqrt(np.maximum(w - v**2, 0).mean((1, 2)) / (6*(reps-1)))
                    y = v.mean((1, 2))
                    print(f"{name:7s} {y[0]:.4f} {err[0]:.4f} {y[1]:.4f} {y[2]:.4f} "
                          f"{y[3]:.6f} {y[4]:.6f} {y[5]:.6f} {y[6]:.6f} "
                          f"{mx[6].max():.6f} {y[8]:.6f}")


if __name__ == "__main__":
    p = ArgumentParser()
    p.add_argument("--work", type=Path)
    p.add_argument("--workers", type=int, default=4)
    p.add_argument("--detail", action="store_true")
    p.add_argument("--reps", type=int, default=512)
    p.add_argument("--archive", type=Path, default=Path(__file__).with_suffix(".npz"))
    args = p.parse_args()
    if args.work:
        args.work.mkdir(parents=True, exist_ok=True)
        jobs = [(i, j, args.reps, args.work) for j in range(2) for i in (1, 0, 2, 3, 4)]
        with ProcessPoolExecutor(args.workers) as pool:
            for completed in pool.map(trial, jobs):
                print(completed, flush=True)
        a = np.array([[np.load(args.work / f"cell{i}_{j}.npy")
                       for j in range(2)] for i in range(len(methods))])
        np.savez_compressed(args.archive, a=a, reps=args.reps)
    with np.load(args.archive) as src:
        report(src["a"], int(src["reps"]), args.detail)
