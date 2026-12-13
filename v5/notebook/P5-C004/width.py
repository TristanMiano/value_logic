"""Exploratory follow-up to board_plan, after the six-bit price miss."""
import numpy as np
from boards import SEED, cases, cli
from firm import TRAIN, CAL, TEST, VALID, design, lloyd, readout

BUDGETS = (1, 2, 3, 4, 5, 6)


def run(work, block, population):
    f, Y, board, u = design(work, block, population)
    v = Y["old"].astype(float)
    goals = np.c_[v, Y['both'], Y['uci']]
    levels = (u - u[TRAIN].mean(0))/u[TRAIN].std(0)
    occ = board[:, :84].astype(float)
    defs = dict(broad=v*np.sqrt(f["broad"]), uniform=v, smooth=v*np.sqrt(
                .25*f['broad']+.75*f['oracle']), levels=levels,
                west=v[:, :16], raw=occ)
    arms = list(defs)
    data = []
    for width in BUDGETS:
        trials = []
        for i, x in enumerate(defs.values()):
            rng = np.random.default_rng([SEED, block, 1842+i, width])
            code = lloyd(x, rng, width)
            q, base = readout(code, goals)
            def summary(subset):
                mse = np.square(goals[subset] - q[subset]).mean(0)
                ref = np.square(goals[subset]-base).mean(0)
                return np.array([[mse[s].mean(), ref[s].mean()] for s in [
                    slice(0, 48), slice(0, 16), slice(48, 72), slice(72, 74)]])
            occupancy = np.bincount(code[TEST]) / len(q[TEST])
            entropy = -np.dot(occupancy, np.log2(occupancy.clip(1e-30)))
            val = summary(VALID)
            tst = summary(TEST)
            trials.append((val, tst, entropy))
        data.append(trials)
    np.savez(work / f'width_{block}.npz', arms=arms, widths=BUDGETS,
             score=[[np.stack(t[:2]) for t in trials] for trials in data],
             bits=[[t[2] for t in trials] for trials in data])
    print(block, flush=True)


if __name__ == "__main__":
    work, blocks = cli()
    data = cases(work)
    for b in blocks:
        run(work, b, data)
