"""Exact changes in paid direction across bounded monotone pressure schedules."""

from fractions import Fraction as F
from itertools import product


def distribution(start, pressures):
    state = [F(i == start) for i in range(8)]
    for x in pressures:
        new = [F(0)]*len(state)
        plus, minus = (F(1,4)+x)/2, (F(1,4)-x)/2
        for i, mass in enumerate(state):
            new[min(i+1,7)] += mass*plus
            new[max(i-1,0)] += mass*minus
            new[i] += mass*(1-plus-minus)
        state = new
    return state


def decision(start, pressures):
    return sum(distribution(start, pressures)[4:])


if __name__ == "__main__":
    for a in (F(1,50), F(3,20)):
        for age in (4, 20, 100):
            for quiet in (0, 12):
                low = decision(2, [-a]*age + [F(0)]*quiet)
                high = decision(2, [a]*age + [F(0)]*quiet)
                neutral = decision(2, [F(0)]*(age+quiet))
                assert high == 1-decision(5, [-a]*age+[F(0)]*quiet)
                print("amplitude, active, withdrawal, low/high/width, absent-pressure switch",
                      float(a), age, quiet, [round(float(z), 6) for z in (low,high,high-low,neutral)])
        for seq in product((-a, F(0), a), repeat=4):
            assert decision(2, [-a]*4) <= decision(2, seq) <= decision(2, [a]*4)
        trajectory = []
        for quiet in range(41):
            low, high = (distribution(2, [s*a]*4 + [F(0)]*quiet) for s in (-1,1))
            threshold_gap = sum(high[4:]) - sum(low[4:])
            tv = sum(abs(p-q) for p, q in zip(low, high))/2
            trajectory.append((threshold_gap, tv, quiet))
        assert all(after[1] <= before[1] for before, after in zip(trajectory, trajectory[1:]))
        for label, sample in (("withdraw", trajectory[0]), ("peak", max(trajectory)),
                              ("end", trajectory[-1])):
            print(float(a), label, "quiet steps", sample[2], "purchase gap, full-state distance",
                  round(float(sample[0]), 6), round(float(sample[1]), 6))
