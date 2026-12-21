"""Independent calculation from constrained decisions and literal posterior integrals."""

import sys
from pathlib import Path
import json
from hashlib import sha256
from fractions import Fraction as Q
from itertools import combinations

from market import OUT, N, COUNT
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from check import openings


def recompute(f):
    """Sum path probabilities over a branching tree with no padded records."""
    counts = [[0, 0] for _ in range(N)]

    def descend(free, completions):
        wins = [m for m in completions if (f >> m) & 1]
        if not wins or len(wins) == len(completions):
            return
        numbers = {i: sum((m >> i) & 1 for m in wins) for i in free}
        tied = [i for i in free if numbers[i] == max(numbers.values())]
        for role, move in enumerate((min(tied), max(tied))):
            counts[move][role] += len(completions) // 2
            descend(free - {move}, [m for m in completions if ((m >> move) & 1) == 1 - role])

    descend(set(range(N)), list(range(COUNT)))
    return counts


def actions(a, b, labels):
    """Literal utility of each feasible action at known stakes and with an unknown fee."""
    pure, later = 0, 0
    for code in set(labels):
        s = sum(p for p, k in zip(a, labels) if k == code)
        t = sum(p for p, k in zip(b, labels) if k == code)
        if not s + t:
            continue
        pure += max(s, t)
        cutoff = Q(s, s + t)
        # Integrate choosing A until cutoff and B thereafter.
        later += s * cutoff + (s + t) * (cutoff - cutoff**2) + t * (1 - cutoff)
    return Q(pure, 2 * COUNT**2), later / (2 * COUNT**2)


def verify_trial(row):
    a, b = row["boards"]
    op = [set(openings(N, v["f"])) for v in (a, b)]
    assert all(op) and op[0].isdisjoint(op[1])
    assert a["blank"] == b["blank"] and a["f"].bit_count() == b["f"].bit_count()
    for t, u, v in zip(row["sites"], recompute(a["f"]), recompute(b["f"])):
        assert u == [t["red_A"], t["blue_A"]] and v == [t["red_B"], t["blue_B"]]
        def table(x, y):
            return [(x if i else COUNT - x) * (y if j else COUNT - y)
                    for i in (0, 1) for j in (0, 1)]
        p, q = table(*u), table(*v)
        codes = {"x": "0011", "y": "0101", "pool": "0112",
                 "signed": "1021", "full": "0123"}
        values = {k: actions(p, q, labels) for k, labels in codes.items()}
        for k, (pay, _) in values.items():
            assert pay == Q(t[k])
        assert values["full"][1] == Q(t["future"])
        assert max(r[1] for k, r in values.items() if k != "full") == Q(t["future_simple"])
        merged = [actions(p, q, [i if k == j else k for k in range(4)])
                  for i, j in combinations(range(4), 2)]
        assert max(r[1] for r in merged) == Q(t["future_any"])


if __name__ == "__main__":
    summary = json.loads((OUT / "summary.json").read_bytes())
    assert summary == json.loads(Path(__file__).with_name("summary.json").read_bytes())
    for side, d in summary.items():
        source = (OUT / f"market{side}.jsonl").read_bytes()
        assert sha256(source).hexdigest() == d["sha256"]
        lines = source.splitlines()
        assert len(lines) == d["groups"]
        for line in lines:
            verify_trial(json.loads(line))
        print(side, len(lines), "complete groups verified")
