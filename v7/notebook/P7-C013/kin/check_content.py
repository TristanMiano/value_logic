"""Recover bounds on the usefulness of the retired message itself. Codex (GPT-6)."""
import argparse
import csv
import itertools
from pathlib import Path

import numpy as np

from cases import CASES, GENOMES, MENU, READ, RULES, outcomes


def restored(law):
    """Restore work after the writer acts, with the same original reader and jobs."""
    correct = np.zeros(len(GENOMES))
    same = np.zeros_like(correct)
    for h,r,s in itertools.product((0,1), repeat=3):
        weight = (law.change if r!=s else 1-law.change) / 4
        entry = MENU[RULES[h^r]]
        live, retired = entry[:,r+1],entry[:,r+3]
        act = (READ >> (2*s+retired)) & 1
        correct += weight*(act==(h^s))
        same += weight*(live==retired)
    return correct,same


def check(folder):
    with (folder/"history.csv").open(encoding="utf8") as f:
        late = {row["case"]:row for row in csv.DictReader(f) if row["generation"]=="late"}
    for arm,law in CASES.items():
        data = outcomes(law)
        actual,same = restored(law)
        np.testing.assert_array_equal(same,1-data["W"]-data["R"]+2*data["paired"])
        assert np.all(np.abs(actual-same)<=1-data['A'])
        record = {k:float(late[arm][k]) for k in ("W","R","paired","A")}
        match = 1-record['W']-record['R']+2*record['paired']
        # Conservative size for all five half-units of rounding in 7-place exports.
        error = 1-record['A']+2.5e-7
        print(arm,match,max(0.,match-error),min(1.,match+error))


if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('out',type=Path)
    check(parser.parse_args().out)
