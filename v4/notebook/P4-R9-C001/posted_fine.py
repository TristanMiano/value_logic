"""Reconstruct the published ten-center, twenty-week panel and its phase contrasts."""

from argparse import ArgumentParser
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations
from pathlib import Path

import fitz

SHA = "55b0b122a4a2b702b8214482e9f8fabf492c4ed50d6747a5de0c091eaa4d9f89"


def rows(path):
    if sha256(path.read_bytes()).hexdigest() != SHA:
        raise ValueError("Use the linked Gneezy and Rustichini PDF")
    with fitz.open(path) as doc:
        body = doc[5].get_text().split("Test group:", 1)[1].split("Note", 1)[0]
    entries = [int(s) for s in body.splitlines() if s.strip().isdigit()]
    if len(entries) != 220:
        raise ValueError("Unexpected table layout")
    records = [entries[i:i+22] for i in range(0, len(entries), 22)]
    assert [r[0] for r in records] == list(range(1, 11))
    assert records[0][16:18] == [14, 15]  # weeks 15/16, printed full-page table
    return records


def mean(xs):
    xs = list(xs)
    return sum(xs, F(0)) / len(xs)


def difference(change, treated, keep):
    return mean(change[i] for i in keep if i in treated) - mean(change[i] for i in keep if i not in treated)


def main(source):
    raw = rows(source)
    treated, keep = set(range(6)), set(range(10))
    phases = {"base": (0,4), "early": (4,8), "all_fine": (4,16),
              "last_fine": (12,16), "after": (16,20), "pre1": (0,2), "pre2": (2,4)}
    for scaled in [False, True]:
        values = {k: [mean(r[2+i:2+j]) / (r[1] if scaled else 1) for r in raw]
                  for k, (i,j) in phases.items()}
        for k in ["base", "early", "all_fine", "last_fine", "after"]:
            print("per child" if scaled else "per center", k, "fee and control",
                  float(mean(values[k][:6])), float(mean(values[k][6:])))
        for first, last in [("pre1","pre2"), ("base","all_fine"), ("base","after"),
                            ("last_fine","after")]:
            change = [b-a for a,b in zip(values[first], values[last])]
            observed = difference(change, treated, keep)
            null = [difference(change, set(c), keep) for c in combinations(sorted(keep), 6)]
            loo = [difference(change, treated, keep - {i}) for i in keep]
            print(first, last, "contrast, min/max dropping one, sharp two-sided label fraction",
                  [round(float(x), 6) for x in [observed, min(loo), max(loo)]],
                  F(sum(abs(x) >= abs(observed) for x in null), len(null)))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    main(parser.parse_args().pdf)
