"""Value of the title or physical record of one actual practice round on outside jobs."""

from fractions import Fraction as F
from functools import cache

import numpy as np

from workshop import PROBES, advance, best_test, fee, jobs, partition, score


def analyze():
    initial = np.array([s for s in range(128) if s.bit_count() == 3])
    final = np.stack([advance((initial & ~1) | a, 7, 2) for a in (0, 1)], axis=2)
    courses = jobs(7, 3, 2)
    courses["everyone wins"] = (np.ones(final.shape, dtype=np.int64), 1)
    outside = jobs(9, 4, 3)

    for work, (payoff, unit) in outside.items():
        n_rules, n_external, _ = payoff.shape
        denominator = n_rules * len(initial) * n_external * unit

        @cache
        def optimal_total(members):
            return int(payoff[list(members)].sum(axis=0).max(axis=1).sum())

        def value_of_reading(group, signal):
            return sum(optimal_total(tuple(group[signal == s])) for s in np.unique(signal))

        def play(probe, course=None):
            gross = dict(title=0, board=0, direct=0)
            for group in partition(probe):
                targets = courses[course][0][group] if course else None
                moves = targets.sum(axis=0).argmax(axis=1) if course else None
                for i in range(len(initial)):
                    if course:
                        a = moves[i]
                        gross["title"] += value_of_reading(group, targets[:, i, a])
                        gross["board"] += value_of_reading(group, final[group, i, a])
                    else:
                        gross["direct"] += max(value_of_reading(group, final[group, i, a])
                                               for a in (0, 1))
            return {key: F(value, denominator) for key, value in gross.items()}

        print(work)
        direct = {p: play(p)["direct"] for p in PROBES}
        best = best_test(direct)
        print("  direct practice and optimal probe", best, float(direct[best]), float(direct[best]-fee(best)))
        for course, job in courses.items():
            probe = best_test({p: score(p, job) for p in PROBES})
            result = play(probe, course)
            early = score(probe, (payoff, unit))
            assert early <= result["title"] <= result["board"] <= direct[probe]
            print(" ", course, probe, *(round(float(v), 6) for v in (early, result["title"], result["board"])))
        optimal_total.cache_clear()


if __name__ == "__main__":
    analyze()
