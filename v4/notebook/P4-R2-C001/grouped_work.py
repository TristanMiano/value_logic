"""How much same-worker work can identify an old supplier after a change of instrument?"""

from fractions import Fraction
from math import ceil, comb, factorial, log, log1p, sqrt

import numpy as np
from scipy.special import logsumexp, xlogy
from scipy.stats import binom


def weights(m, parity):
    return [
        Fraction(comb(m, j), 2 ** (m - 1)) if j % 2 == parity else Fraction(0)
        for j in range(m + 1)
    ]


def count_law(m, trials, parity):
    prior = weights(m, parity)
    return [
        comb(trials, s)
        * sum(
            w * Fraction(j, m) ** s * (1 - Fraction(j, m)) ** (trials - s)
            for j, w in enumerate(prior)
        )
        for s in range(trials + 1)
    ]


def first_distinction(m):
    even, odd = (count_law(m, m, parity) for parity in (0, 1))
    tau = Fraction(factorial(m), m**m)
    for t in range(m):
        assert count_law(m, t, 0) == count_law(m, t, 1)
    hellinger_sq = 0.0
    for s, (p, q) in enumerate(zip(even, odd)):
        center = (p + q) / 2
        reference = Fraction(comb(m, s), 2**m)
        assert p - q == 2 * (-1) ** s * tau * reference
        assert center >= reference / 16
        ratio_sq = float((tau * reference / center) ** 2)
        hellinger_sq += float(center) * ratio_sq / (1 + sqrt(1 - ratio_sq))
    assert float(tau) ** 2 / 2 <= hellinger_sq <= 16 * float(tau) ** 2
    min_workers = ceil(log(0.36) / (2 * log1p(-hellinger_sq)))
    return float(tau), hellinger_sq, min_workers


def check_drift_couplings(m):
    priors = [weights(m, parity) for parity in (0, 1)]
    reconstructed = [[Fraction(0)] * (m + 1) for _ in (0, 1)]
    for k in range(m):
        probability = Fraction(comb(m - 1, k), 2 ** (m - 1))
        shared_rate = Fraction(2 * k + 1, 2 * m)
        for parity in (0, 1):
            j = k + int(k % 2 != parity)
            reconstructed[parity][j] += probability
            assert abs(Fraction(j, m) - shared_rate) == Fraction(1, 2 * m)
    assert reconstructed == priors
    # An ordered, deterministic instrument can merge adjacent rate atoms.
    # The two source laws have no matching nontrivial cumulative masses.
    cumulative = []
    for distribution in priors:
        running = Fraction(0)
        values = set()
        for value in distribution:
            running += value
            if 0 < running < 1:
                values.add(running)
        cumulative.append(values)
    assert not cumulative[0].intersection(cumulative[1])
    old_high = [sum(dist[m // 2 + 1 :]) for dist in priors]
    gap = abs(old_high[0] - old_high[1])
    assert gap == Fraction(comb(m - 1, m // 2), 2 ** (m - 1))
    return float(gap)


def check_ordered_instrument(m):
    """An unknown positive affine scale preserves the sign of the first odd difference."""
    tau = Fraction(factorial(m), m**m)
    for slope, offset in ((Fraction(1), Fraction(0)), (Fraction(1, 2), Fraction(1, 4)),
                          (Fraction(2, 7), Fraction(1, 9))):
        rates = [offset + slope * Fraction(j, m) for j in range(m + 1)]
        distributions = [weights(m, parity) for parity in (0, 1)]
        for parity, prior in enumerate(distributions):
            mean = sum(w * r for w, r in zip(prior, rates))
            for degree in range(1, m, 2):
                assert sum(w * (r - mean)**degree for w, r in zip(prior, rates)) == 0
            top = sum(w * (r - mean)**m for w, r in zip(prior, rates))
            assert top == (-1 if parity == 0 else 1) * tau * (slope / 2)**m
        diff = [sum((a - b) * comb(m, s) * r**s * (1 - r)**(m - s)
                    for a, b, r in zip(*distributions, rates)) for s in range(m + 1)]
        assert sum(abs(x) for x in diff) / 2 == slope**m * tau


def likelihood_at_depth(m, t):
    """Unconditional count masses, posterior P(even) and the next job chance."""
    s = np.arange(t + 1)[:, None]
    j = np.arange(m + 1)
    rates = j / m
    log_prior = binom.logpmf(j, m, 0.5)
    log_joint = log_prior + xlogy(s, rates) + xlogy(t - s, 1 - rates)
    posterior = np.exp(log_joint - logsumexp(log_joint, axis=1)[:, None])
    count_mass = np.sum(binom.pmf(s, t, rates) * np.exp(log_prior), axis=1)
    assert abs(np.sum(count_mass) - 1) < 3e-12
    return count_mass, np.sum(posterior[:, ::2], axis=1), posterior @ rates


def tv_from_counts(m, t):
    count_mass, p_even, _ = likelihood_at_depth(m, t)
    return float(count_mass @ np.abs(2 * p_even - 1))


def first_long_worker(m, accuracy):
    lo = 0
    hi = ceil(2 * m**2 * log(2 / (1 - accuracy)))
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if (1 + tv_from_counts(m, mid)) / 2 >= accuracy:
            hi = mid
        else:
            lo = mid
    assert (1 + tv_from_counts(m, lo)) / 2 < accuracy
    assert (1 + tv_from_counts(m, hi)) / 2 >= accuracy
    return hi


def majority_order(m, order_length):
    j = np.arange(m + 1)
    conditional = binom.sf(order_length // 2, order_length, j / m)
    probs = [float(np.array(weights(m, parity), dtype=float) @ conditional)
             for parity in (0, 1)]
    assert abs(sum(probs) - 1) < 1e-13
    return probs


def rational_stopping(m, order_length, orders, fee, cap):
    """Independent exact small-tree comparison for the adaptive policy."""
    orders_pay = [
        sum(count_law(m, order_length, parity)[order_length // 2 + 1 :])
        for parity in (0, 1)
    ]
    answer = {}
    for t in reversed(range(cap + 1)):
        for s in range(t + 1):
            mass = [
                Fraction(comb(m, j), 2**m)
                * Fraction(j, m) ** s * (1 - Fraction(j, m)) ** (t - s)
                for j in range(m + 1)
            ]
            total = sum(mass)
            even = sum(mass[::2]) / total
            next_success = sum(w * Fraction(j, m) for j, w in enumerate(mass)) / total
            order_gain = orders * max(0, (even - Fraction(1, 2)) * (orders_pay[0] - orders_pay[1]))
            if t < cap:
                continuation = next_success * answer[t + 1, s + 1]
                continuation += (1 - next_success) * answer[t + 1, s] - fee
                order_gain = max(order_gain, continuation)
            answer[t, s] = order_gain
    return answer[0, 0]


def compare_policies(m, order_length, order_counts, fee, cap):
    p_even_pay, p_odd_pay = majority_order(m, order_length)
    gap = p_even_pay - p_odd_pay
    stages = [likelihood_at_depth(m, t) for t in range(cap + 1)]
    values = []
    for orders in order_counts:
        stop_oracle = None
        expected_reads = None
        best_fixed = (0.0, 0)
        for t in reversed(range(cap + 1)):
            mass, p_even, next_success = stages[t]
            stop = orders * np.maximum(0, (p_even - 0.5) * gap)
            fixed = float(mass @ stop) - fee * t
            if fixed > best_fixed[0]:
                best_fixed = (fixed, t)
            if t == cap:
                stop_oracle = stop
                expected_reads = np.zeros(t + 1)
                continue
            take = next_success * stop_oracle[1:] + (1 - next_success) * stop_oracle[:-1] - fee
            more = take > stop
            stop_oracle = np.maximum(stop, take)
            expected_reads = more * (1 + next_success * expected_reads[1:]
                                      + (1 - next_success) * expected_reads[:-1])
        assert stop_oracle[0] + 1e-12 >= best_fixed[0]
        assert stop_oracle[0] <= orders * abs(gap) / 4 + 1e-11
        values.append((orders, best_fixed[1], best_fixed[0],
                       float(expected_reads[0]), float(stop_oracle[0])))
    return values


def main():
    print("m | old threshold gap | first TV | first squared Hellinger | min short workers for .9 | one long depth for .9")
    for m in (5, 7, 9, 11, 13, 15):
        gap = check_drift_couplings(m)
        check_ordered_instrument(m)
        tau, h2, min_workers = first_distinction(m)
        print(f"{m:2} {gap:.7f} {tau:.9g} {h2:.9g} {min_workers:15,d} {first_long_worker(m,.9):4}")
    for m in (9, 15):
        order_length = 501
        fee = 0.001
        p_even, p_odd = majority_order(m, order_length)
        gap = abs(p_even - p_odd)
        tv = tv_from_counts(m, order_length)
        print(f"\nm={m}, one order = majority of {order_length}, P(pay|even,odd)=({p_even:.7f},{p_odd:.7f})")
        print(f"One settled supplier order: raw TV={tv:.7f}, value per future order raw={gap*tv/4:.7f}, binary={gap**2/4:.7f}")
        print("precommitted orders | best fixed reads/net | adaptive expected reads/net (one study worker, cap 720)")
        for n, t, value, er, ev in compare_policies(m, order_length, (1, 2, 4, 8, 16, 32), fee, 720):
            print(f"{n:3} {t:3} {value:.6f} {er:9.4f} {max(0, ev):.6f}")
    exact = rational_stopping(5, 9, 14, Fraction(1, 1000), 9)
    actual = compare_policies(5, 9, (14,), 0.001, 9)[0][-1]
    assert abs(actual - float(exact)) < 1e-12
    print(f"\nSmall stopping tree cross-check: {exact} ({float(exact):.9f})")


if __name__ == "__main__":
    main()
