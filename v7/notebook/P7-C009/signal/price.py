"""Exploratory pricing repair. Integrate over all possible broker grades.

Replays the endpoint fits from desks.py. This is an analysis of the
existing experiment, not another sample. Codex (GPT-6), P7-C009.
"""
from fractions import Fraction as F

import numpy as np
from scipy.stats import binom

from desks import LAWS, blend, history, staff, utility


def margin(a, b, d, fee=.05):
    """Smallest honest minus error success count at .96 warranting a paid edit at .2."""
    ratio = b*(1-a)/(a*(1-b))
    return np.floor(np.log((d+fee)/(d-fee))/np.log(ratio)).astype(int)+1


def integrate(n, k, a, b, d):
    """Classify contract and pay iff observed count difference is at least k."""
    i = np.arange(n+1)
    binding = binom.pmf(i, n, b) @ binom.cdf(i-k, n, a)
    paper = binom.pmf(i, n, a) @ binom.cdf(i-k, n, b)
    return np.array([(1+binding-paper)/2, (binding*(d-.05)-paper*(d+.05))/2])


def main():
    a, b, d = F(19, 30), F(473, 675), F(191, 1620)
    fee = F(1, 20)
    r = b*(1-a)/(a*(1-b))
    assert r**2 < (d+fee)/(d-fee) < r**3
    # Verify the exact grade laws for every fitted institution before using
    # them to integrate the grade counts. The learned policy sees sample means.
    estimated = []
    for key in range(871000, 872024):
        rng = np.random.default_rng(key)
        laws = LAWS[rng.permutation(2)]
        users, orders = staff(rng, laws)
        means, _ = history(rng, laws, users, orders)
        truth, error = utility(laws, users, orders)[0]
        assert np.allclose(truth, (.5, 23/36), atol=1e-13, rtol=0)
        assert np.allclose(error, (1/3, 58/81), atol=1e-13, rtol=0)
        high = blend(means[1, 0], .96)
        low = blend(means[1, 0], .2)
        assert 0 < high[0] < high[1] < 1 and low[0]-low[1] > .05
        estimated.append(margin(*high, low[0]-low[1]))
    weights = np.bincount(estimated)/len(estimated)
    print("Estimated threshold probabilities from zero upwards", weights)
    for n in (16, 512):
        print("Samples per office", n, "columns: agreement with contract, net gain")
        def score(k):
            return integrate(n, k, float(a), float(b), float(d))
        print("Sign of difference", score(1))
        print("Known odds", score(3))
        print("Estimated odds", sum(p*score(k) for k, p in enumerate(weights)))


if __name__ == "__main__":
    main()
