"""Optimal paid study lengths for different distributions of real job prices."""

from fractions import Fraction as F
from functools import cache
from math import atanh, ceil, sinh, tanh

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq


def price_coefficient(power):
    return 2 ** (power - 2) / power


def most_efficient(power, d):
    k, best, depth = 1, 0.0, 0
    step = atanh(d)
    while d / k > best * (1 + 1e-14):
        score = d * tanh(k * step) ** (power - 1) / k
        if score > best:
            best, depth = score, k
        k += 1
    return depth or 1, best


def best_study(power, amplitude, d, fee, owners):
    scale = price_coefficient(power) * owners * amplitude**power
    best = (0.0, 0, 0.0, 0.5)
    for k in range(1, ceil(scale * d / fee) + 1):
        z = tanh(k * atanh(d))
        reads = k * z / d
        net = scale * z**power - fee * reads
        if net > best[0] + 1e-14:
            best = (net, k, reads, (1 + z) / 2)
    return best


def bounded_value(d, power, scale, fee, cap):
    # Signed counts at level t are -t, -t+2, ..., t; neighbors above are adjacent.
    step = atanh(d)
    value = None
    reads = None
    for t in reversed(range(cap + 1)):
        z = np.tanh(np.arange(-t, t + 1, 2) * step)
        stop = scale * abs(z)**power
        if value is None:
            value = stop
            reads = np.zeros(t + 1)
        else:
            win = (1 + d * z) / 2
            take = (1 - win) * value[:-1] + win * value[1:] - fee
            reads = (take > stop) * (1 + (1 - win) * reads[:-1] + win * reads[1:])
            value = np.maximum(stop, take)
    return float(value[0]), float(reads[0])


def exact_trees(d, odds, cap):
    ratio = (1 + d) / (1 - d)

    @cache
    def terminal(k):
        r = odds * ratio**k
        return (r - 1) / (r + 1)

    @cache
    def summary(k, left):
        z = terminal(k)
        win = (1 + d * z) / 2
        # Each policy gives expected samples, final bias, final score times bias, and payoff.
        policies = [(F(0), z, k * z, z**4)]
        if left:
            for low in summary(k - 1, left - 1):
                for high in summary(k + 1, left - 1):
                    rec = [(1 - win) * a + win * b for a, b in zip(low, high)]
                    rec[0] += 1
                    policies.append(tuple(rec))
        return policies

    z0 = terminal(0)
    policies = summary(0, cap)
    for duration, z, kz, _ in policies:
        assert z == z0
        assert kz == d * duration
    return policies


def check_price_integral():
    for power in (1.3, 1.8, 2.0, 3.0, 4.0, 6.5):
        for delta in (0.07, 0.21):
            density = lambda r: (power - 1) * 2 ** (power - 2) * r ** (power - 2)
            actual = quad(lambda r: (delta - r) * density(r), 0, delta, epsabs=1e-13)[0]
            assert abs(actual - price_coefficient(power) * delta**power) < 2e-12


def main():
    check_price_integral()
    d, amplitude, fee = 0.1, 0.2, 0.001
    print("d=.1, job amplitudes +/-.2, read fee .001")
    print("price power | best payoff/read depth | expected reads | accuracy | continuous break-even owners | using only one read")
    for power in (1, 1.5, 2, 2.2, 3, 4, 6):
        k, efficiency = most_efficient(power, d)
        z = tanh(k * atanh(d))
        scale = price_coefficient(power) * amplitude**power
        print(f"{power:4.1f} {k:3} {k*z/d:9.3f} {(1+z)/2:.6f} "
              f"{fee/(scale*efficiency):13.5f} {fee/(scale*d**power):16.5f}")
    print("Power four, capped vs open studies")
    for owners in (100, 150, 200, 500):
        power = 4
        scale = price_coefficient(power) * owners * amplitude**power
        net, k, reads, correct = best_study(power, amplitude, d, fee, owners)
        print(f"{owners:3} orders: open {net:.7f}, boundary {k}, reads {reads:.3f}, correct {correct:.5f}")
        capped = [bounded_value(d, power, scale, fee, cap)[0] for cap in (25, 100, 400, 1600)]
        assert all(x <= y + 1e-12 for x, y in zip(capped, capped[1:] + [net]))
        print("  caps 25/100/400/1600: " + " / ".join(f"{x:.7f}" for x in capped))
    print("Weak-instrument limit for the first profitable study")
    for power in (2.2, 3, 4, 6):
        u = brentq(lambda x: sinh(2 * x) - 2 * (power - 1) * x, 1e-6, 8)
        asymptote = tanh(u) ** (power - 1) / u
        k, efficiency = most_efficient(power, 0.005)
        assert abs(efficiency / 0.005**2 - asymptote) < 0.0001
        print(f"power {power:g}: posterior accuracy {(1+tanh(u))/2:.7f}, "
              f"information efficiency / d^2 = {asymptote:.7f}, d=.005 depth {k}")
    total = 0
    for sensitivity in (F(1, 3), F(2, 5)):
        for initial_odds in (F(1, 3), F(1), F(3, 2)):
            policies = exact_trees(sensitivity, initial_odds, 4)
            total += len(policies)
            if initial_odds == 1:
                for fee in (F(1, 100), F(1, 30), F(1, 10)):
                    exact = max(work - fee * time for time, _, _, work in policies)
                    approx = bounded_value(float(sensitivity), 4, 1, float(fee), 4)[0]
                    assert abs(float(exact) - approx) < 1e-12
    print(f"Exact stopped-experiment identities: {total} finite policy trees")


if __name__ == "__main__":
    main()
