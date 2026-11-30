"""Price a previous game's rating when the local antichess record is still short."""

from argparse import ArgumentParser
from collections import Counter
from pathlib import Path

import numpy as np
from scipy.special import expit

from chess_archive import MODELS, blitz_profiles, games, headers, matrix, timestamp, train


MONTHS = ("2014-12", "2015-01", "2015-02")
LIMITS = (0, 1, 3, 5, 10, 20, 40, 80, np.inf)


def past_exposure(root):
    entries = []
    for month in MONTHS:
        for row in headers(root, "antichess_rated_" + month):
            entries.append((timestamp(row), row["White"].casefold(), row["Black"].casefold()))
    counts = Counter()
    prior = {}
    for stamp, white, black in sorted(entries):
        site = stamp[-1]
        assert site not in prior
        prior[site] = min(counts[white], counts[black])
        counts[white] += 1
        counts[black] += 1
    return prior


def forecasts(rows, prior, fitted):
    y = np.array([g.score for g in rows])
    n = np.array([prior[g.time[-1]] for g in rows])
    errs = [(expit(matrix(rows, fields) @ weights) - y)**2
            for fields, weights in zip(MODELS[2:], fitted)]
    return n, errs[0], errs[1]


def evaluate(gate, fee, panel):
    n, base, joint = panel
    buy = n < gate
    return float(np.mean(np.where(buy, joint + fee, base))), float(buy.mean())


def main(root):
    profiles = blitz_profiles(root)
    december, _ = games(root, MONTHS[0], profiles)
    february, _ = games(root, MONTHS[2], profiles)
    prior = past_exposure(root)
    fit = [train([g for g in december if g.date <= "2014.12.27"], fields) for fields in MODELS[2:]]
    validation = forecasts([g for g in december if g.date >= "2014.12.28"], prior, fit)
    test = forecasts(february, prior, fit)
    print("February covered scores variant-only, joint", test[1].mean(), test[2].mean())
    for fee in (0., .001, .005):
        gate = min(LIMITS, key=lambda limit: evaluate(limit, fee, validation)[0])
        loss, share = evaluate(gate, fee, test)
        print("fee, chosen exposure threshold, validation loss, February share, loss, net gain",
              fee, gate, round(evaluate(gate, fee, validation)[0], 7), round(share, 5),
              round(loss, 7), round(float(test[1].mean()) - loss, 7))
    for lo, hi in ((0, 1), (1, 5), (5, 20), (20, np.inf)):
        included = (test[0] >= lo) & (test[0] < hi)
        print("min prior appearances", lo, hi, int(included.sum()), "gross improvement from both",
              round(float(np.mean((test[1]-test[2])[included])), 7))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("archives", type=Path)
    main(parser.parse_args().archives)
