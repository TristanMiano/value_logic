"""Integrate the actual work decisions and four public records in the W2 procurement game."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product

LOW, HIGH = F(1, 4), F(3, 4)
FEE = F(1, 200)
MODES = ("raw", "flag+price+action", "flag+action", "action")


def work(p):
    return LOW+(HIGH-LOW)*p


def terms(p, d):
    signal = (1-d)/2 + d*p
    high = p*(1+d)/(2*signal)
    low = p*(1-d)/(2*(1-signal))
    variance = (high-low)**2 * signal*(1-signal)
    gain = (HIGH-LOW)**2 * variance/2
    return signal, low, high, variance, gain


def tables(p, d, buy):
    """Distribution of each visible report in each truth state, using uniform price intervals."""
    _, low, high, _, _ = terms(p, d)
    cuts = sorted(set([0, work(low), work(p), work(high), 1]))
    out = {m: [defaultdict(F), defaultdict(F)] for m in MODES}
    trading = [F(0), F(0)]
    for truth, purchase, positive in product(range(2), repeat=3):
        if not purchase and positive:
            continue
        true_z = (1+d)/2 if truth else (1-d)/2
        mass = buy*(true_z if positive else 1-true_z) if purchase else 1-buy
        private = (high if positive else low) if purchase else p
        for i, (left, right) in enumerate(zip(cuts, cuts[1:])):
            price = (left+right)/2
            act = work(private) > price
            weight = mass*(right-left)
            if act:
                trading[truth] += weight*(work(truth)-price)
            keys = ((purchase, positive), (purchase, i, act), (purchase, act), (act,))
            for mode, key in zip(MODES, keys):
                out[mode][truth][key] += weight
    return out, trading


def measured_variance(p, rows):
    total = F(0)
    for key in rows[0].keys() | rows[1].keys():
        prob = p*rows[1][key] + (1-p)*rows[0][key]
        if prob:
            posterior = p*rows[1][key]/prob
            total += prob*(posterior-p)**2
    return total


def formulas(p, d, buy):
    signal, low, high, variance, _ = terms(p, d)
    crossing = work(high)-work(low)
    gap = d*crossing
    mu = work(p)
    action_variance = (p*(1-p)*gap)**2/(mu*(1-mu))
    return (buy*variance, buy*crossing*variance, buy*action_variance, buy**2*action_variance)


def exact_checks():
    cases = 0
    for i, j, cost in product(range(1, 10), range(1, 10), [FEE, F(1, 30), F(1, 5)]):
        p, d = F(i, 10), F(j, 10)
        _, _, _, _, gain = terms(p, d)
        buy = min(F(1), (gain/cost)**2)
        rows, _ = tables(p, d, buy)
        vals = [measured_variance(p, rows[m]) for m in MODES]
        assert tuple(vals) == formulas(p, d, buy)
        assert vals == sorted(vals, reverse=True)
        _, with_audit = tables(p, d, 1)
        _, no_audit = tables(p, d, 0)
        assert sum(w*(a-b) for w, a, b in zip([1-p, p], with_audit, no_audit)) == gain
        cases += 1
    print("Exact conditional work values and public posterior variances:", cases, "environments,", 4*cases, "channels")
    p, d = F(1, 2), F(1, 5)
    g = terms(p, d)[-1]
    b = min(F(1), (g/FEE)**2)
    print("Local case p, d, gross work gain per stake, buy probability:", p, d, g, b)
    print("Expected squared public-belief increments:", list(zip(MODES, map(str, formulas(p, d, b)))))


if __name__ == "__main__":
    exact_checks()
