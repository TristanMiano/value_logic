"""Allocate the official observed-clock total to the four primary W9 questions."""

import json
from pathlib import Path
import re
import sys

DIRECTORY = Path(__file__).resolve().parent
sys.path.insert(0, str(DIRECTORY.parent))
from clock import MAX_GAP_NS, credit


def allocation(path):
    rows = [json.loads(line) for line in path.read_text().splitlines() if line.strip()]
    totals = {i: 0 for i in range(1, 5)}
    for left, right in zip(rows, rows[1:]):
        gap = right["mono_ns"] - left["mono_ns"]
        if (left["mode"] in "DLE" and left["event"] not in ("pause", "stop", "exclude")
                and right["event"] != "exclude" and left["runtime"] == right["runtime"]
                and 0 <= gap <= MAX_GAP_NS):
            question = int(re.match(r"W9\.([1-4]) ", left["note"]).group(1))
            totals[question] += gap
    for row in rows:
        if row["event"] == "exclude" and row["mode"] in "DLE":
            question = int(re.match(r"W9\.([1-4]) ", row["note"]).group(1))
            totals[question] -= row["exclude_ns"]
    assert sum(totals.values()) == credit(path)["research_ns"]
    return totals


if __name__ == "__main__":
    for q, ns in allocation(DIRECTORY / "timing.jsonl").items():
        print(f"W9.{q} {ns / 6e10:.8f} minutes ({ns} ns)")
