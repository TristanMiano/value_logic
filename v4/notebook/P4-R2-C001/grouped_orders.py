"""Value bounds for staggered orders and the option of a paid study before deployment."""

from fractions import Fraction

import numpy as np
from scipy.stats import binom

from grouped_work import count_law, likelihood_at_depth, majority_order, weights


def ordered_signals(m, length, raw):
    s = np.arange(length + 1)[:, None]
    chance = binom.pmf(s, length, np.arange(m + 1) / m)
    by_supplier = [chance @ np.array(weights(m, parity), dtype=float) for parity in (0, 1)]
    by_supplier.sort(key=lambda dist: -sum(dist[length // 2 + 1 :]))
    high, low = by_supplier
    high_pay, low_pay = (float(sum(dist[length // 2 + 1 :])) for dist in (high, low))
    assert abs(high_pay + low_pay - 1) < 5e-13
    if not raw:
        high = np.array([1 - high_pay, high_pay])
        low = np.array([1 - low_pay, low_pay])
    assert abs(high.sum() - 1) < 5e-13 and abs(low.sum() - 1) < 5e-13
    return high_pay - 0.5, high, low


def neighbors(p, panels):
    position = np.clip(p, 0.0, 1.0) * panels
    left = np.minimum(np.floor(position).astype(int), panels - 1)
    return left, position - left


def sequential_values(edge, high, low, counts, panels):
    grid = np.linspace(0, 1, panels + 1)
    mass = grid[:, None] * high + (1 - grid[:, None]) * low
    post = grid[:, None] * high / mass
    left, frac = neighbors(post, panels)
    # Each pair is the actual expected return of a policy under the two suppliers.
    hi_policy = np.zeros(panels + 1)
    lo_policy = np.zeros(panels + 1)
    upper = np.zeros(panels + 1)
    results = {}
    for remaining in range(1, max(counts) + 1):
        left_value = post * hi_policy[left] + (1 - post) * lo_policy[left]
        right_value = post * hi_policy[left + 1] + (1 - post) * lo_policy[left + 1]
        chosen = left + (right_value > left_value)
        earn_high = edge + np.sum(hi_policy[chosen] * high, axis=1)
        earn_low = -edge + np.sum(lo_policy[chosen] * low, axis=1)
        play = grid * earn_high + (1 - grid) * earn_low > 0
        hi_policy = np.where(play, earn_high, 0.0)
        lo_policy = np.where(play, earn_low, 0.0)
        # Convexity: chords between valid upper bounds are upper bounds everywhere.
        continuation = np.sum(mass * ((1 - frac) * upper[left] + frac * upper[left + 1]), axis=1)
        upper = np.maximum(0, edge * (2 * grid - 1) + continuation)
        lower = grid * hi_policy + (1 - grid) * lo_policy
        assert np.all(upper >= lower - 2e-12)
        if remaining in counts:
            results[remaining] = (hi_policy, lo_policy, upper)
    return results


def interpolate_policies(p, bounds):
    high, low, upper = bounds
    left, frac = neighbors(p, len(upper) - 1)
    left_policy = p * high[left] + (1 - p) * low[left]
    right_policy = p * high[left + 1] + (1 - p) * low[left + 1]
    return np.maximum(left_policy, right_policy), (1 - frac) * upper[left] + frac * upper[left + 1]


def study_choice(m, order_length, stages, bounds, fee):
    even_better = majority_order(m, order_length)[0] > 0.5
    v_lo, v_hi = None, None
    reads = None
    for t in reversed(range(len(stages))):
        _, p_even, success = stages[t]
        high = p_even if even_better else 1 - p_even
        stop_lo, stop_hi = interpolate_policies(high, bounds)
        if t == len(stages) - 1:
            v_lo, v_hi = stop_lo, stop_hi
            reads = np.zeros_like(high)
            continue
        pay_lo = -fee + success * v_lo[1:] + (1 - success) * v_lo[:-1]
        pay_hi = -fee + success * v_hi[1:] + (1 - success) * v_hi[:-1]
        pay = pay_lo > stop_lo + 1e-14
        reads = pay * (1 + success * reads[1:] + (1 - success) * reads[:-1])
        v_lo, v_hi = np.maximum(stop_lo, pay_lo), np.maximum(stop_hi, pay_hi)
    return tuple(float(value[0]) for value in (stop_lo, stop_hi, pay_lo, pay_hi, reads))


def exact_deploy(m, length, orders):
    laws = [count_law(m, length, s) for s in (0, 1)]
    pays = sorted((sum(law[length // 2 + 1 :]) for law in laws), reverse=True)
    high, low = pays
    value = {}
    for t in reversed(range(orders + 1)):
        for wins in range(t + 1):
            if t == orders:
                value[t, wins] = 0
                continue
            h = high**wins * (1 - high) ** (t - wins)
            l = low**wins * (1 - low) ** (t - wins)
            q = (h * high + l * low) / (h + l)
            draw = q - Fraction(1, 2)
            draw += q * value[t + 1, wins + 1] + (1 - q) * value[t + 1, wins]
            value[t, wins] = max(0, draw)
    return value[0, 0]


def main():
    counts = (2, 4, 8, 16, 32)
    for m in (9, 15):
        cap, length, panels = 720, 501, 1024
        stages = [likelihood_at_depth(m, t) for t in range(cap + 1)]
        for raw in (False, True):
            edge, high, low = ordered_signals(m, length, raw)
            deploy = sequential_values(edge, high, low, counts, panels)
            print(f"m={m}, {'raw counts' if raw else 'completion bit'}, one study worker cap {cap}, {panels} prior intervals")
            print("orders | immediate deployment [lower,upper] | forced first study [lower,upper] | study reads in lower policy")
            for orders in counts:
                a, b, c, d, reads = study_choice(m, length, stages, deploy[orders], 0.001)
                assert a <= b + 1e-12 and c <= d + 1e-12
                status = "study" if c > b else ("deploy" if d < a else "overlap")
                print(f"{orders:2} [{a:.7f},{b:.7f}] [{c:.7f},{d:.7f}] {reads:8.3f} {status}")
    exact = exact_deploy(5, 9, 8)
    edge, high, low = ordered_signals(5, 9, False)
    (a, b) = interpolate_policies(0.5, sequential_values(edge, high, low, (8,), 256)[8])
    assert a - 1e-12 <= float(exact) <= b + 1e-12
    print(f"Exact small sequential tree {float(exact):.10f}, interval [{a:.10f},{b:.10f}]")


if __name__ == "__main__":
    main()
