"""A finite census of editable tastes on an expanding binary settlement tree."""

import numpy as np
from scipy.stats import hypergeom


def layers(depth, m):
    # Entry j is P(j plus preferences at the frontier | the founder was plus).
    laws = [np.array([0., 1.])]
    for _ in range(depth):
        parent = laws[-1]
        one = (1 - m) * parent + m * parent[::-1]
        both = np.convolve(one, one)
        both /= both.sum()
        laws.append(both)
    return laws


def success(conditional):
    return .5 * np.maximum(conditional, conditional[::-1]).sum()


def sampled(law, k):
    n = len(law) - 1
    if k == n:
        return law
    j = np.arange(n + 1)
    # Conditioning on the full count makes an unlabeled uniform sample hypergeometric.
    return np.array([law @ hypergeom.pmf(i, n, j, k) for i in range(k + 1)])


def report(depth, m):
    theta = 1 - 2 * m
    laws = layers(depth, m)
    for t in [3, 6, depth]:
        n = 2 ** t
        law = laws[t]
        per_capita = np.linspace(-1, 1, n + 1)
        mean, second = law @ per_capita, law @ (per_capita ** 2)
        assert abs(mean - theta ** t) < 1e-9
        formula = theta ** (2 * t) * (1 + (1 - theta ** 2)
                         * sum((2 * theta ** 2) ** (-j) for j in range(1, t + 1)))
        assert abs(second - formula) < 1e-9
        archived_eight = .5 + theta ** (t - 3) * (success(laws[3]) - .5)
        panel = sampled(law, 8)
        assert abs(panel.sum() - 1) < 1e-9
        print(m, "depth", t, "single, eight nearby, eight dispersed, census, second moment",
              [round(v, 6) for v in ((1 + mean)/2, archived_eight, success(panel),
                                      success(law), second)])
        if n >= 32:
            print("  32 dispersed", round(success(sampled(law, 32)), 6))


if __name__ == "__main__":
    for flip_rate in [.1, .2]:
        report(10, flip_rate)
