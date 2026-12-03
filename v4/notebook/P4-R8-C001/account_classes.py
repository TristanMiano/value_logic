"""Exact task quotients for the observable board and signed lamp populations."""

from collections import defaultdict

import numpy as np

from choosing_a_rule import ACCOUNTS
from rule_accounts import FAMILY, NATIVE, PRACTICE, ROUTES, hardware, mirror, split_levels


def split(previous, keys):
    classes = {}
    return [classes.setdefault((old, key), len(classes)) for old, key in zip(previous, keys)]


def partitions():
    levels, _ = split_levels()
    parts = [[0] * len(ACCOUNTS) for _ in range(4)]
    for u in range(len(PRACTICE)):
        keys = [[], [], [], []]
        for offsets in FAMILY:
            B,Y = hardware(offsets)
            n = len(B)
            old_counts = np.bincount(B[:,u], minlength=128)
            base = Y.sum(axis=0)
            joint = np.zeros((128, Y.shape[1]), dtype=np.int32)
            np.add.at(joint, B[:,u], Y)
            old_key = (old_counts * (256 // n)).astype("<i4").tobytes()
            for route in ROUTES:
                xs = mirror(9)[levels] if "reversed" in route else levels
                base_key = (base[xs] * (256 // n)).astype("<i4").tobytes()
                if "fresh" in route:
                    both = old_counts[:,None] * base[xs] * (65536 // n**2)
                else:
                    both = joint[:,xs] * (65536 // n)
                keys[0].append(old_key)
                keys[1].append(base_key)
                keys[2].append((old_key, base_key))
                keys[3].append((old_key, both.astype("<i4").tobytes()))
        parts = [split(ids, ks) for ids,ks in zip(parts, keys)]
    return parts


def main():
    parts = partitions()
    for title, partition in zip(("boards", "ordinary", "unpaired", "joined"), parts):
        groups = defaultdict(list)
        for model, group in zip(ACCOUNTS, partition):
            groups[group].append(model)
        print(title, "classes", len(groups), "of", len(ACCOUNTS),
              "max multiplicity", max(map(len, groups.values())))
        for model in ((NATIVE,"aligned"), (NATIVE,"fresh"), ((-2,0,1),"reversed")):
            group = groups[partition[ACCOUNTS.index(model)]]
            print(" ", model, "class size", len(group), "geometries", len(set(u for u,_ in group)))
    joint = parts[-1]
    assert joint[ACCOUNTS.index((NATIVE,"aligned"))] != joint[ACCOUNTS.index((NATIVE,"reversed"))]
    assert joint[ACCOUNTS.index((NATIVE,"fresh"))] == joint[ACCOUNTS.index((NATIVE,"fresh reversed"))]


if __name__ == "__main__":
    main()
