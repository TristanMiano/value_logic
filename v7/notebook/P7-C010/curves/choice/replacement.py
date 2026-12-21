"""Exploratory matched-marginal replacement test after main forecasts."""

import json
from fractions import Fraction as Q

from market import COUNT, N, OUT, RUNS, summarize


def compare(row):
    alternatives = []
    for v in row["sites"]:
        a = Q(v["red_A"] - v["red_B"], COUNT)
        b = Q(v["blue_A"] - v["blue_B"], COUNT)
        same = Q(1, 2) + (abs(a) + abs(b) + abs(a + b)) / 4
        new = Q(v["full"])
        if a * b > 0:
            assert same > new
        elif a * b < 0:
            assert same <= new
        else:
            assert same == new
        if Q(v["pool"]) < Q(v["x"]) < new and Q(v["y"]) < new:
            assert new > same
        alternatives.append((same, new))
    first, second = map(max, zip(*alternatives))
    return dict(same=first, separate=second, same_gain=first-second,
                active_same=first > second, active_separate=first < second,
                fixed_same=Q(sum(a > b for a, b in alternatives), N),
                fixed_separate=Q(sum(a < b for a, b in alternatives), N),
                some_same=any(a > b for a, b in alternatives),
                some_separate=any(a < b for a, b in alternatives))


if __name__ == "__main__":
    report = {}
    for side, _, n in RUNS:
        lines = (OUT / f"market{side}.jsonl").read_bytes().splitlines()
        assert len(lines) == n
        report[side] = summarize([compare(json.loads(s)) for s in lines])
        print(side, report[side])
    (OUT / "replacement.json").write_bytes((json.dumps(report, indent=2) + "\n").encode())
