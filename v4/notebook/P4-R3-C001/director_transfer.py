"""Audit the same sparse certificate on an earlier block and a shifted spatial cover."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb

from director_data import tensor_measurements
from director_review import LATER, M, POSITIONS, assess

EARLY = list(range(1,53))
SHIFTED = list(product(range(16,97,16),repeat=2))


def frame_decisions(purchases, name, certain, others, random_count):
    """Conditional on this affected frame, exact probabilities of a warning and full repair."""
    known = sum(z.rejected for z in certain)
    hidden = sum(z.rejected for z in others)
    if known + hidden == 0:
        return
    size = len(others)
    draws = min(random_count, size)
    ways = comb(size, draws)
    silent = 0 if known else Fraction(comb(size - hidden, draws), ways)
    complete = Fraction(comb(size - hidden, draws - hidden), ways) if draws >= hidden else 0
    purchases[name, "frames warned"] += 1 - silent
    purchases[name, "frames fully corrected"] += complete


def first_warning(purchases, name, order, budget):
    """Cost of a blanket-model customer who can stop on the first dense counterexample."""
    for z in order[:budget]:
        purchases[name, "blanket additional pixels"] += M - z.nread
        if z.rejected:
            purchases[name, "blanket additional warnings"] += 1
            break


def experiment(angles, strengths, positions):
    totals = Counter()
    purchases = Counter()
    for i in range(angles.shape[2]):
        loops = assess(angles[:,:,i], strengths[:,:,i], positions)
        admitted = [z for z in loops if z.licensed]
        hard = [z for z in admitted if z.nread>22]
        already_warned = any(z.ruled_out for z in loops)
        assert all(z.licensed or z.ruled_out for z in loops)
        totals.update({"jobs":len(loops), "base cost":sum(z.nread for z in loops),
                       "coarse rejected":len(loops)-len(admitted),
                       "not admitted but dense fits":sum(not z.licensed and not z.rejected for z in loops),
                       "false licenses":sum(z.rejected for z in admitted),
                       "affected frames":int(any(z.rejected for z in admitted)),
                       "blanket warned before review":int(already_warned),
                       "blanket warning needed":int(any(z.rejected for z in loops))})
        def credit(name, selected):
            purchases[name,"audits"] += len(selected)
            purchases[name,"additional pixels"] += sum(M-z.nread for z in selected)
            purchases[name,"detected"] += sum(z.rejected for z in selected)
        credit("every extra purchase",hard)
        for b in (1,3,5):
            for name,rank in (("swing",lambda z:(-z.swing,z.position)),
                              ("read count",lambda z:(-z.nread,z.position))):
                order = sorted(admitted,key=rank)
                credit(f"{b} {name}",order[:b])
                frame_decisions(purchases, f"{b} {name}", order[:b], order[b:], 0)
                if not already_warned:
                    first_warning(purchases, f"{b} {name}", order, b)
        by_swing = sorted(admitted,key=lambda z:(-z.swing,z.position))
        top, other = by_swing[:3], by_swing[3:]
        frame_decisions(purchases, "3 swing plus 2 random", top, other, 2)
        frame_decisions(purchases, "5 random", [], by_swing, 5)
        credit("3 swing plus 2 random",top)
        if other:
            chance = min(1., 2/len(other))
            name = "3 swing plus 2 random"
            purchases[name,"audits"] += chance*len(other)
            purchases[name,"additional pixels"] += chance*sum(M-z.nread for z in other)
            purchases[name,"detected"] += chance*sum(z.rejected for z in other)
    print(dict(totals))
    for key in ["every extra purchase","3 swing plus 2 random",*[f"{b} {name}" for b in (1,3,5)
                                          for name in ("swing","read count")]]:
        print(key,*(purchases[key,s] for s in ("audits","additional pixels","detected")))
    for key in ("1 swing", "3 swing", "5 swing", "5 read count", "5 random", "3 swing plus 2 random"):
        print(key, "frames warned, fully corrected",
              *(round(float(purchases[key,s]),6) for s in ("frames warned", "frames fully corrected")))
    for key in ("1 swing", "3 swing", "5 swing", "5 read count"):
        print(key, "blanket additional warnings, pixels", purchases[key,"blanket additional warnings"],
              purchases[key,"blanket additional pixels"])


def main():
    for name,ids in (("frames 2-53",EARLY),("frames 479-530",LATER)):
        angles, strengths = tensor_measurements(ids)
        for which,positions in (("original 49",POSITIONS),("shifted 36",SHIFTED)):
            print(name,which,flush=True)
            experiment(angles,strengths,positions)


if __name__ == "__main__":
    main()
