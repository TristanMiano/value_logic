"""Use the reference bought by reset customers on a seven-board, eleven-lamp job."""

import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

import argparse
from functools import cache

import numpy as np

from reset_bench import (CODE, LEFT, RIGHT, ROTATED, SORTED, Rig, coord_codes, learn,
                         source_tables)
from rule_accounts import BETA, CAP, ETA, PRACTICE, after, outside


def table_ids(tables):
    return np.sum(tables * (1 << np.arange(tables.shape[1])), axis=1)


@cache
def old_boards(ports):
    return after(ports, 7, PRACTICE & ~1, 2)


@cache
def outside_lamps(ports, width, steps):
    return after(ports, width, outside(width), steps) & 1


class Workshop:
    def __init__(self, left, right, tables, prior):
        self.right = right
        self.tables = tables
        self.prior = prior
        boards = old_boards(left)[table_ids(tables)]
        observed = np.arange(128)[None,:,None] == boards.T[:,None,:]
        joint = ((1-BETA)*observed + BETA/128)*prior
        self.mass = joint.sum(axis=2)
        self.weights = joint/self.mass[:,:,None]

    def chance(self, code, shared, width=11, steps=4):
        ids = table_ids(self.tables[:,code])
        outcomes = outside_lamps(self.right, width, steps)[ids].astype(float)
        b = self.prior @ outcomes
        q = (1-shared)*b + shared*(self.weights @ outcomes)
        return ETA+(1-2*ETA)*b, ETA+(1-2*ETA)*q


def gross(cut, chance):
    return ((chance*cut - cut**2/2) + ((1-chance)*(1-cut) - (1-cut)**2/2))/2


def income(model, code, share, truth):
    mass, b, q = truth
    old, full = model.chance(code, share)
    keep_value = np.sum(model.mass[:,:,None]*(full-old)**2, axis=(1,2))/(2*len(b))
    fraction = np.clip(keep_value/CAP,0,1)
    plain = gross(old,b).mean()
    read = np.sum(mass[:,:,None]*gross(full,q),axis=(1,2))/len(b)
    cash = plain + np.mean(fraction*(read-plain) - CAP*fraction**2/2)
    return float(cash), float(fraction.mean())


def inspect(kind, code, share, seed, strong=False):
    rig = Rig(kind, code, share, seed)
    learned = learn(rig)
    physical = source_tables(kind)
    oracle = Workshop(LEFT, RIGHT, physical, np.full(len(physical),1/len(physical)))
    truth = (oracle.mass, *oracle.chance(code,share))
    fitted = Workshop(learned.left, learned.right, learned.tables, learned.prior)
    methods = {
        "title oracle": income(oracle, code, 0, truth),
        "own sorted reference": income(fitted, SORTED, learned.shared, truth),
        "inferred full code": income(fitted, learned.code, learned.shared, truth),
        "true physics": income(oracle, code, share, truth)
    }
    if strong:
        candidates = [(income(oracle, c, share, truth),c) for c in coord_codes(3)]
        (cash, rate), best = max(candidates)
        methods["best coordinate code with oracle law"] = (cash, rate)
        print("best of all 48 signed coordinate maps", best)
    equivalent = np.array_equal(physical[:,learned.code], physical[:,code])
    print("case", kind, code, share, seed, "ports", learned.left, learned.right,
          "code", learned.code, "classes", learned.classes.tolist(), "map sufficient", equivalent)
    print("within-rig/total reads, calibrated share", learned.support_reads, learned.all_reads,
          round(learned.shared,5))
    print("net earnings and storage", {k:tuple(round(a,7) for a in vals) for k,vals in methods.items()})
    assert all(vals[0] <= methods["true physics"][0] + 1e-10 for vals in methods.values())
    return learned, methods


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all-coordinates", action="store_true", help="price every signed coordinate code")
    args = parser.parse_args()
    for seed in (4703, 5039, 6113):
        for kind,code,share in (("full",ROTATED,1),("full",CODE,1),("full",CODE,.5),
                                ("full",CODE,0),("counts",ROTATED,1)):
            inspect(kind, code, share, seed,
                    strong=args.all_coordinates and seed==4703 and kind=="full" and code==CODE and share==1)


if __name__ == "__main__":
    main()
