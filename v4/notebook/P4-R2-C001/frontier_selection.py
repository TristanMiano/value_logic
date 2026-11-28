"""Capital selection under two differently frequent physical jobs (W2)."""
from fractions import Fraction
from itertools import product
from math import comb, exp, floor, log

import numpy as np
from scipy.special import gammaln
from scipy.stats import binom

LOG3 = log(3)
TRIALS = 4096


def common_job_ratio(n, successes):
    """Log of uniform beta mixture likelihood over the fair-coin likelihood."""
    s = np.asarray(successes, dtype=np.float64)
    result = np.empty_like(s)
    interior = np.minimum(s, n - s) >= 32
    k = s[interior]
    if k.size:
        t = (2 * k - n) / n
        divergence = .5 * np.log1p(-t * t) + t * np.arctanh(t)
        def stirling(z):
            return 1 / (12 * z) - 1 / (360 * z**3)
        log_mass = (-n * divergence - .5 * np.log(2 * np.pi * k * (1 - k / n))
                    + stirling(float(n)) - stirling(k) - stirling(n - k))
        result[interior] = -np.log1p(n) - log_mass
    k = s[~interior]
    if k.size:
        log_count = gammaln(n + 1) - gammaln(k + 1) - gammaln(n - k + 1)
        result[~interior] = n * log(2) - log_count - np.log1p(n)
    return result


def check():
    paths = 0
    for n in range(1, 11):
        for seq in product((0, 1), repeat=n):
            s, ratio = 0, Fraction(1)
            for i, y in enumerate(seq):
                ratio *= 2 * Fraction((s if y else i - s) + 1, i + 2)
                s += y
            assert ratio == Fraction(2**n, (n + 1) * comb(n, s))
            assert abs(float(common_job_ratio(n, s)) - log(float(ratio))) < 1e-10
            paths += 1
    for n in (130, 500, 10000):
        k = np.arange(n + 1)
        exact = -np.log1p(n) - binom.logpmf(k, n, .5)
        assert np.max(abs(common_job_ratio(n, k) - exact)) < 1e-9
    print("exact binary paths", paths)


def study(a, limit=2**40):
    rng = np.random.default_rng(271828 + a)
    configs = ((0, False), (.3, False), (1, False), (0, True))
    state = [(np.zeros(TRIALS, dtype=int), np.zeros(TRIALS, dtype=int))
             for _ in configs]
    frequent_s = np.zeros(TRIALS, dtype=np.int64)
    former_n = 0
    offers = floor(log(limit) * a)
    for j in range(1, offers + 1):
        n = floor(exp(j / a))
        frequent_s += rng.binomial(n - former_n, .5, TRIALS)
        former_n = n
        x = common_job_ratio(n, frequent_s)
        prices, audit, outcome = rng.random((3, TRIALS))
        for (rho, hybrid), (m, k) in zip(configs, state):
            y = (2 * k - m) * LOG3
            best_correct = np.maximum(x, log(.01)) + y if hybrid else x + y
            quote = np.where(best_correct > 0, .75, .25)
            settle = (prices < quote) | (audit < rho)
            m += settle
            k += settle & (outcome < .75)
    frequent_s += rng.binomial(limit - former_n, .5, TRIALS)
    x = common_job_ratio(limit, frequent_s)
    for (rho, hybrid), (m, k) in zip(configs, state):
        y = (2 * k - m) * LOG3
        right = np.maximum(x, log(.01)) + y if hybrid else x + y
        wrong = np.mean(right <= 0)
        mixed = np.mean(abs(right) <= log(2))
        beta_regret = .5 * np.mean(((k + 1) / (m + 2) - .75)**2)
        print(f"{a} {offers} {rho:g} {int(hybrid)} {np.mean(m):.3f} "
              f"{wrong:.5f} {mixed:.5f} {wrong / 8:.5f} {beta_regret:.5f}")


if __name__ == "__main__":
    check()
    print("a offers audit hybrid mean_settled wrong within_factor_2 next_regret local_beta_regret")
    for intensity in (1, 2, 4):
        study(intensity)
