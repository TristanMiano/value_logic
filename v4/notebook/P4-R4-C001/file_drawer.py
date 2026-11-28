"""A finite buyer of independently recoverable project receipts in the TESS survey."""
from collections import Counter
import csv
from fractions import Fraction as Q
from io import StringIO
from math import ceil, floor
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "P4-R3-C001"))
from source_cache import read_source

SOURCE = "https://dataverse.harvard.edu/api/access/datafile/10900612"
DIGEST = "ea6eb21537e98a8f54a9526c19c462851b14931a1876d79a6198f82d83909b18"
STAGES = ("unwritten", "unsubmitted", "submitted", "stage incomplete")


def project_stage(row):
    if row["published"] == "1":
        return "published"
    if row["write_up"] == "0":
        return "unwritten"
    if row["submit_journal"] == "0":
        return "unsubmitted"
    if row["published"] == "0":
        assert row["submit_journal"] == "1"
        return "submitted"
    return "stage incomplete"


def inventories():
    data = read_source("w4_tess_2025_applicants.tab", SOURCE, DIGEST, user_agent="ValueLogic research")
    rows = list(csv.DictReader(StringIO(data.decode("utf-8-sig")), delimiter="\t"))
    groups = {name: Counter() for name in ("accepted", "persevering")}
    people = {name: set() for name in groups}
    for row in rows:
        if row["scenario"] not in ("accepted, analyzed", "declined, but collected and analyzed"):
            continue
        group = "accepted" if row["accepted"] == "1" else "persevering"
        people[group].add(row["id"])
        groups[group][project_stage(row),row["sig_find_strict"]] += 1
    print("survey rows, distinct recorded people", len(rows), len({r["id"] for r in rows}))
    print("people in both analysis groups", len(people["accepted"] & people["persevering"]))
    groups["pooled"] = groups["accepted"] + groups["persevering"]
    return groups


def numbered(counts, stages):
    return tuple(sum(counts[g,label] for g in stages) for label in ("1","0",""))


def stage_order(counts, target):
    def hit_rate(stage):
        total = sum(numbered(counts, [stage]))
        return Q(counts[stage,target], total) if total else Q(-1)
    return sorted(STAGES, key=lambda s: -hit_rate(s))


def mean_until(counts, order, label, need):
    """Mean cost for fixed strata with randomized order inside each stratum."""
    used = 0
    for block in order:
        size = sum(numbered(counts, block))
        hits = sum(counts[g,label] for g in block)
        if need <= hits:
            # Expected position of the need-th success among hits marked positions.
            return used + Q(need*(size+1), hits+1)
        used += size
        need -= hits
    return None


def bounds(s, f, total):
    return Q(s,total), 1-Q(f,total)


def describe(name, counts, train):
    size = sum(counts.values())
    s0,f0,u0 = numbered(counts, ["published"])
    positives, negatives, missing = numbered(counts, ["published", *STAGES])
    assert positives+negatives+missing == size
    print(name, "published positive/negative",s0,f0,"full positive/negative/unresolved", positives,negatives,missing)
    print("published fraction", Q(s0,s0+f0), "initial and final sharp ranges",
          bounds(s0,f0,size),bounds(positives,negatives,size))
    for stage in STAGES:
        print("stage",stage,numbered(counts,[stage]))
    for price, requested in ((Q(13,20),"0"), (Q(3,5),"1")):
        priority = stage_order(train, requested)
        low, high = bounds(positives,negatives,size)
        if high <= price:
            label,need = "0", max(0, size-floor(price*size)-f0)
        elif low >= price:
            label,need = "1", max(0, ceil(price*size)-s0)
        else:
            print("unresolved at price",price)
            continue
        random_mean = mean_until(counts, [STAGES], label, need)
        transferred = mean_until(counts, [[s] for s in priority], label, need)
        print("price",price,"sought",requested,"needed",need,"label",label,"priority",priority,
              "expected random and directed inspections",random_mean,transferred)
    return size


if __name__ == "__main__":
    groups = inventories()
    for group, counts in groups.items():
        describe(group,counts,groups["accepted"])
    assert numbered(groups["pooled"],["published",*STAGES]) == (232,143,6)
    assert numbered(groups["pooled"],["published"]) == (144,56,0)
    print("all invited, prevalence among analyzed when 250 nonrespondents may have analyzed",
          Q(232,631),Q(238+250,631))
