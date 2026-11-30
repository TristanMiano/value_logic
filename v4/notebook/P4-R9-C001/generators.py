"""Selection on a generator of roles and on a searcher's reported candidate."""

from math import log1p


def coverage(n, p, red_value, blue_value):
    return red_value * (1 - (1 - p) ** n) + blue_value * (1 - p ** n)


def best_independent(n, red_value, blue_value):
    a, b = (v ** (1 / (n - 1)) for v in (red_value, blue_value))
    return a / (a + b)


def screen(n, population):
    """Population entries are (prior mass, probability a random test exposes it)."""
    pass_rate = sum(prior * (1 - risk) ** n for prior, risk in population)
    expected_trials = sum(prior * (1 - (1 - risk) ** n) / risk
                          for prior, risk in population)
    posterior = [prior * (1 - risk) ** n / pass_rate for prior, risk in population]
    return pass_rate, expected_trials / pass_rate, posterior


if __name__ == "__main__":
    for n in [2, 4, 10]:
        for values in [(1, 1), (9, 1)]:
            p = best_independent(n, *values)
            print("seats, values, optimal red probability, independent, coordinated",
                  n, values, p, coverage(n, p, *values), sum(values))
    print("some unexposed among 64 equally vulnerable candidates:",
          1 - (1 - .8 ** 12) ** 64)
    for n in [6, 12, 24, 36]:
        print("exposures tested, pass rate, cost to first pass, posterior types",
              n, *screen(n, [(.1, .02), (.9, .20)]))
    for n in [12, 29, 59]:
        print("fresh trials without a discovery, one-sided 95% upper bound",
              n, 1 - .05 ** (1 / n))
    print("expected log growth on matched/mismatched outcomes, blind fair family:",
          .5 * log1p(1) + .5 * log1p(-.5),
          log1p(.25))
