"""Distinguish outcome entropy, causal control and value of longer planning for every rule."""

import numpy as np
from scipy.special import entr

from workshop import advance


def scores(width, horizon):
    initial = np.arange(1 << width)
    actions = [(initial & ~1) | a for a in (0, 1)]

    def pair(steps):
        return np.stack([advance(start, width, steps) & 1 for start in actions], axis=2)

    final = pair(horizon)
    single = pair(1)
    prob = final.mean(axis=(1, 2))
    entropy = (entr(prob) + entr(1 - prob)) / np.log(2)
    controllable = np.mean(final[:, :, 0] != final[:, :, 1], axis=1)
    exact = .5 + controllable/2
    short = np.zeros(256)
    for target in (0, 1):
        # A tie on the cheap prediction leads to a uniform action, the same as the novice.
        predicted = single == target
        prefer_one = (1 + predicted[:, :, 1].astype(int) - predicted[:, :, 0].astype(int))/2
        short += .5 * ((1 - prefer_one)*(final[:, :, 0] == target)
                       + prefer_one*(final[:, :, 1] == target)).mean(axis=1)
    return entropy, controllable, short, exact


def main():
    entropy, control, short, exact = scores(9, 3)
    for rule in (0, 170, 204, 90, 110):
        print(rule, "entropy, control, one-step, correct horizon, extra foresight",
              *(round(float(x), 6) for x in
                (entropy[rule], control[rule], short[rule], exact[rule], exact[rule]-short[rule])))
    gap = exact-short
    ties = np.flatnonzero(np.isclose(gap, gap.max()))
    print("max foresight premium", gap.max(), "rules", ties.tolist())
    print("max entropy with zero control", int(np.sum(np.isclose(entropy, 1) & (control == 0))))
    print("rules with zero, positive extra foresight", int(np.sum(gap == 0)), int(np.sum(gap > 0)))
    assert np.all(exact >= short) and exact[204] == short[204] == 1
    assert control[170] == 0 and entropy[170] == 1


if __name__ == "__main__":
    main()
