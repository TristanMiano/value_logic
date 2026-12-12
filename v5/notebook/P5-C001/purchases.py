"""Integrate final payoffs from the worker records and solve finite pilot decisions."""

from fractions import Fraction as F
from functools import cache

from selection import check, path_probabilities


def price_policy(high, low, fee):
    signals = []
    downstream = []
    for law in (high, low):
        aa, bb, ab, ba = (path_probabilities(law, tasks) for tasks in ("AA", "BB", "AB", "BA"))
        assert aa == bb and ab == ba == (F(1, 4),) * 4
        assert aa[0] == aa[3] and aa[1] == aa[2]
        signals.append(aa[0] + aa[3])
        downstream.append([((left + right) / 4) for left, right in zip(aa + ab, bb + ba)])

    @cache
    def return_and_buy(agreements, disagreements):
        # Form the posterior predictive distribution of (repeat/switch, Y1, Y2)
        # from actual path probabilities. Integrate each ticket over its unit price.
        likelihoods = [p**agreements * (1 - p)**disagreements for p in signals]
        weights = [v / sum(likelihoods) for v in likelihoods]
        forecast = [sum(w * p for w, p in zip(weights, row)) for row in zip(*downstream)]
        assert sum(forecast) == 1
        case_values = []
        for orientation in (0, 1):
            def integrated(start, arms):
                yes = sum(forecast[index + start + orientation] for index in arms)
                total = sum(forecast[index + start + j] for index in arms for j in (0, 1))
                return yes**2 / (2 * total) if total else 0

            pooled = sum(integrated(start, (0, 4)) for start in (0, 2))
            split = sum(integrated(start, (arm,)) for start in (0, 2) for arm in (0, 4))
            case_values.append((pooled, split - fee))
        assert case_values[0] == case_values[1]
        pooled, split = case_values[0]
        return max(pooled, split), split > pooled, sum(w * s for w, s in zip(weights, signals))

    return return_and_buy


def marginal(value, agreements, disagreements):
    current, _, p = value(agreements, disagreements)
    return (p * value(agreements + 1, disagreements)[0]
            + (1 - p) * value(agreements, disagreements + 1)[0] - current)


def optimal_gain(value, cost, horizon):
    @cache
    def gain(a, b):
        if a + b == horizon:
            return F(0)
        probability = value(a, b)[2]
        future = probability * gain(a + 1, b) + (1 - probability) * gain(a, b + 1)
        return max(F(0), marginal(value, a, b) - cost + future)
    return gain(0, 0)


def main():
    for eta in [F(1, 100), F(1, 10), F(1, 4), F(49, 100)]:
        separation, high, low = check(2, eta, optional=True)
        h = separation / 2
        value = price_policy(high, low, F(1, 128))
        threshold = h**2 / 16 + 5 * h**4 / 6
        assert marginal(value, 0, 0) == threshold
        assert optimal_gain(value, threshold, 18) == 0
        assert optimal_gain(value, threshold * F(99, 100), 18) > 0
        if eta == F(1, 10):
            assert threshold == F(2347, 6377292)
            for share, number in [(1, 28), (F(1, 4), 109)]:
                assert (number - 1) * share * threshold < F(1, 100) < number * share * threshold
                print("Share", share, "first profitable cohort", number)
            assert 28 * 16 * h**4 / 7 < F(1, 100)

    _, high, low = check(2, F(1, 10), optional=True)
    value = price_policy(high, low, F(13, 50)**2 / 8)
    assert not value(1, 0)[1] and not value(0, 1)[1] and value(2, 0)[1]
    p = value(0, 0)[2]
    first = marginal(value, 0, 0)
    follow_up = first + p * marginal(value, 1, 0)
    contingent = follow_up / (1 + p)
    fixed = (follow_up + (1 - p) * marginal(value, 0, 1)) / 2
    cost = F(11, 100000)
    assert first < fixed < cost < contingent
    assert optimal_gain(value, cost, 2) == (1 + p) * (contingent - cost)
    print("Gain per expected trial, one / fixed two / contingent", *map(float, (first, fixed, contingent)))


if __name__ == "__main__":
    main()
