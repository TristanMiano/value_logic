"""Rational Pareto integration for an optimally purchased, bounded, binary study."""

from bisect import bisect_right
from collections import defaultdict
from fractions import Fraction as F
from functools import cache


def active_piece(pieces, price):
    starts = [part[0] for part in pieces]
    return pieces[bisect_right(starts, price) - 1][1:]


def stopped_experiment(d, initial, width, fee, cap, alpha):
    """Policy in units of terminal squared bias: normalized read fee x=8c/(S w²)."""
    odds = (1 + initial) / (1 - initial)
    ratio = (1 + d) / (1 - d)

    @cache
    def z(k):
        r = odds * ratio**k
        return (r - 1) / (r + 1)

    thresholds = {}

    @cache
    def envelope(t, k):
        stop = z(k)**2
        if t == cap:
            thresholds[t, k] = 0
            return ((F(0), stop, F(0)),)
        down, up = envelope(t + 1, k - 1), envelope(t + 1, k + 1)
        prob = (1 + d * z(k)) / 2
        points = sorted({row[0] for row in down + up})
        parts = []
        for i, left in enumerate(points):
            a, n = active_piece(down, left)
            b, m = active_piece(up, left)
            value = (1 - prob) * a + prob * b
            reads = 1 + (1 - prob) * n + prob * m
            cross = (value - stop) / reads
            if cross > left:
                parts.append((left, value, reads))
            if i == len(points) - 1 or cross <= points[i + 1]:
                thresholds[t, k] = max(left, cross)
                parts.append((thresholds[t, k], stop, F(0)))
                break
        return tuple(parts)

    root = envelope(0, 0)
    max_cost = 8 * fee / width**2
    points = sorted({F(0), max_cost} | {x for x in thresholds.values() if 0 < x < max_cost})
    reports = [defaultdict(F), defaultdict(F)]
    expected_reads = F(0)
    for lower, upper in zip(points, points[1:]):
        cost = (lower + upper) / 2
        stake_mass = (upper / max_cost)**alpha - (lower / max_cost)**alpha
        paid = cost < thresholds[0, 0]
        conditional_reads = []
        for world, outcomes in zip((-1, 1), reports):
            plus = (1 + world * d) / 2
            active = {0: F(1)}
            reads = F(0)
            for t in range(cap + 1):
                new = defaultdict(F)
                for k, mass in active.items():
                    if t == cap or cost >= thresholds[t, k]:
                        outcomes[paid, k] += stake_mass * mass
                    else:
                        reads += mass
                        new[k - 1] += (1 - plus) * mass
                        new[k + 1] += plus * mass
                active = new
            conditional_reads.append(reads)
        prior = (1 + initial) / 2
        averaged = (1 - prior) * conditional_reads[0] + prior * conditional_reads[1]
        assert averaged == active_piece(root, cost)[1]
        expected_reads += stake_mass * averaged
    assert all(sum(law.values()) == 1 for law in reports)
    return reports, z, expected_reads


def public_variance(reports, initial):
    prior = (1 + initial) / 2
    total = F(0)
    for report in set(reports[0]) | set(reports[1]):
        low = (1 - prior) * reports[0].get(report, 0)
        high = prior * reports[1].get(report, 0)
        if low + high:
            posterior = (high - low) / (low + high)
            total += (low + high) * (posterior - initial)**2
    return total


def compress(reports, channel):
    new = [defaultdict(F), defaultdict(F)]
    for raw, coarse in zip(reports, new):
        for (paid, k), mass in raw.items():
            for key, probability in channel(paid, k):
                coarse[key] += mass * probability
    return new


def experiment(d, initial, width, fee, cap, alpha=2):
    law, z, reads = stopped_experiment(d, initial, width, fee, cap, alpha)
    thresholds = {k: (1 + width * z(k)) / 2 for raw in law for _, k in raw}
    intervals = sorted({F(0), F(1)} | set(thresholds.values()))

    def price_report(paid, k, flag):
        for low, high in zip(intervals, intervals[1:]):
            yield (paid if flag else None, low, high <= thresholds[k]), high - low

    def trade_report(paid, k, flag):
        p = thresholds[k]
        return [((paid if flag else None, True), p), ((paid if flag else None, False), 1 - p)]

    noise = F(1, 20)
    channels = {
        "raw": lambda paid, k: [(k, 1)],
        "up": lambda paid, k: [(k > 0, 1)],
        "noisy": lambda paid, k: [(k > 0, 1 - noise), (k <= 0, noise)],
        "flag,price,trade": lambda paid, k: price_report(paid, k, True),
        "price,trade": lambda paid, k: price_report(paid, k, False),
        "flag,trade": lambda paid, k: trade_report(paid, k, True),
        "trade": lambda paid, k: trade_report(paid, k, False),
    }
    result = {name: public_variance(compress(law, channel), initial) for name, channel in channels.items()}
    assert result["raw"] >= result["flag,price,trade"] >= result["price,trade"] >= result["trade"]
    assert result["flag,price,trade"] >= result["flag,trade"] >= result["trade"]
    assert result["raw"] >= result["up"] >= result["noisy"] > 0
    marginal_price = (1 + width * initial) / 2
    assert result["trade"] == (width * result["raw"] / 2)**2 / (marginal_price * (1 - marginal_price))
    buys = [sum(mass for (paid, _), mass in raw.items() if paid) for raw in law]
    assert buys[0] == buys[1]
    if initial == 0:
        assert buys[0] == min(1, (width**2 * d**2 / (8 * fee))**alpha)
    return buys[0], reads, result


def main():
    count = 0
    print("w=.5, fee=.005, alpha=2; gain in conditional squared public bias")
    print("d prior-bias cap buy-fraction mean-reads raw raised noisy-raised flag+price+trade price+trade flag+trade trade")
    for d in (F(1, 5), F(2, 5)):
        for initial in (F(0), F(1, 3), F(-1, 2)):
            for cap in (1, 3, 6, 10):
                bought, reads, result = experiment(d, initial, F(1, 2), F(1, 200), cap)
                count += 1
                if initial in (0, F(1, 3)) and cap in (1, 10):
                    numbers = (bought, reads, *result.values())
                    print(f"{float(d):.1f} {float(initial):.3f} {cap:2} " +
                          " ".join(f"{float(x):.8g}" for x in numbers))
    print(f"{count} exact endogenous purchase mixtures with 7 disclosures each")


if __name__ == "__main__":
    main()
