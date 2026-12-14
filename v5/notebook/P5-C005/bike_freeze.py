"""Build the pre-specified prediction table. P5-C005 by Codex (GPT-6)."""
import json
from pathlib import Path
import sys
from bike_data import col, days
from bike_market import FIFTHS, UNSEEN, frozen_rule

METHODS = (("one", "check", UNSEEN), ("fee", "check", FIFTHS),
           ("switch", "switch", UNSEEN))
NAMES = ("reg", "casual")
TARGETS = ("work", "peak", "level")
FILE = Path(__file__).with_name("bike_rules.json")


def train(d, names=NAMES, targets=TARGETS, methods=METHODS):
    assert all(row.when.year == 2011 for row in d)
    rules = {}
    for name in names:
        for label in targets:
            for key, how, bins in methods:
                f, a = frozen_rule(col(d, name), col(d, label), bins, how)
                rules[".".join((name, label, key))] = [a, f.tolist()]
    return rules


def replay(archive=None):
    old = days(archive, 2011)
    rules = {"359": train(old), **{str(k): train(old[:k], targets=("work",))
                                 for k in (28, 90, 180)}}
    assert len(old) == 359
    serialized = json.dumps(rules, sort_keys=True, separators=(", ", ": "))
    if FILE.exists():
        assert json.loads(FILE.read_text()) == rules
        print("reproduced", sum(map(len, rules.values())), "rules")
    else:
        print(serialized)


if __name__ == "__main__":
    replay(*sys.argv[1:])
