"""Recover reusable pulse preparations by their work-response profiles."""
import argparse
from collections import defaultdict
from itertools import permutations
from pathlib import Path

import numpy as np
from scipy.optimize import linear_sum_assignment

from ion_words import design, load_runs, nominal, scoring

PREP = ["", "x", "y", "xx", "xxx", "yyy"]
PREP_B = ["yyy", "xx", "xxx", "y", "", "x"]
TEST_A = ["","x","y"]
TEST_B = ["yyy","xx","xxx"]


def local(counts, preps, tests, used):
    def signature(prefix):
        keys = [prefix+s for s in tests]
        used.update(keys)
        return [counts[w][0]/counts[w][1] for w in keys]
    base = np.array([signature(p) for p in preps])
    rules = {}
    for action in ("x","y"):
        after = np.array([signature(p+action) for p in preps])
        loss = np.sum((after[:,None,:]-base[None,:,:])**2,axis=2)
        _, assignment = linear_sum_assignment(loss)
        rules[action] = {"nearest":loss.argmin(axis=1), "permutation":assignment}
    return base, rules


def at(rule, word, state=0):
    for ch in word:
        state = rule[ch][state]
    return state


def transports(ax, bx, start_b, share_x=True):
    for g in permutations(range(len(ax))):
        if g[start_b]!=0 or (share_x and any(g[bx[i]]!=ax[g[i]] for i in range(len(ax)))):
            continue
        yield g


def join(ax, by, g):
    from_a = np.argsort(g)
    return {"x":np.asarray(ax),"y":np.array(g)[np.array(by)[from_a]]}


def inferred_models(a,b):
    ax=a["x"]["permutation"]
    bx,by=(b[ch]["permutation"] for ch in ("x","y"))
    gauges=transports(ax,bx,PREP_B.index(""))
    models=[join(ax,by,g) for g in gauges]
    if not models:
        raise ValueError("the two learned charts lack a common reset/action alignment")
    return models


def equivalent(rule1, rule2, outputs):
    """Return the first separating word, or prove all-word output equality."""
    todo = [(0,0,"")]
    seen = set()
    for left,right,w in todo:
        if (left,right) in seen:
            continue
        seen.add((left,right))
        if outputs[left] != outputs[right]:
            return w
        for ch in ("x","y"):
            todo.append((rule1[ch][left],rule2[ch][right],w+ch))
    return None


def readout_levels(counts, states, model, used):
    # Pool short observations with the same coarse level. The 1/4,3/4
    # boundaries were chosen from the stipulated three response bands.
    raw = [counts[w][0]/counts[w][1] for w in states]
    level = np.digitize(raw,[.25,.75])
    pooled = defaultdict(lambda:np.zeros(2,dtype=int))
    for w in sorted(used):
        k,n = counts[w]
        pooled[level[at(model,w)]] += k,n
    result = [pooled[t][0]/pooled[t][1] for t in level]
    return level,np.array(result)


def main(directory):
    runs = load_runs(directory,max_length=12000)
    prev = None
    pooled = defaultdict(list)
    for date,counts in runs:
        used = set(design())
        _,ra = local(counts,PREP,TEST_A,used)
        _,rb = local(counts,PREP_B,TEST_B,used)
        orders = [("A",ra),("B",rb)]
        nearest_diff = [(tag,ch) for tag,r in orders for ch in r
                        if list(r[ch]["nearest"])!=list(r[ch]["permutation"])]
        charts = inferred_models(ra,rb)
        model = charts[0]
        levels,rates = readout_levels(counts,PREP,model,used)
        any_separator = [equivalent(model,other,levels) for other in charts]
        print(date,"fit circuits",len(used),"fit shots",sum(counts[w][1] for w in used),
              "nearest/permutation differences",nearest_diff,"compatible alignments",len(charts),
              "all-word separators",any_separator,"rates",rates.round(3))
        valid = [w for w in counts if w not in used]
        for lo,hi in ((1,24),(25,64),(65,256),(257,1024),(1025,12000)):
            words = [w for w in valid if lo<=len(w)<=hi]
            if not words:
                continue
            y = np.array([counts[w][0]/counts[w][1] for w in words])
            ids = [at(model,w) for w in words]
            learned = rates[ids]
            coarse = levels[ids]/2
            ideal = np.array([nominal(w) for w in words])
            if counts[""][0]/counts[""][1]>.5:
                ideal = 1-ideal
            print(" ",lo,hi,len(words),"mean regret: learned,rounded,nominal",
                  *(round(float(scoring(y,v)),3) for v in (learned,coarse,ideal)),
                  "coarse disagreements",np.sum(coarse!=ideal))
            pooled[(lo,hi)].extend(zip(y,learned,coarse,ideal))
        if prev is not None:
            oldmodel,oldrates = prev
            words = [w for w in valid if len(w)<=24]
            y = np.array([counts[w][0]/counts[w][1] for w in words])
            p = np.array([oldrates[at(oldmodel,w)] for w in words])
            print("  preceding run's learned classifier on current short jobs",round(float(scoring(y,p)),3))
        prev = model,rates
    for bounds,rows in pooled.items():
        a = np.array(rows).T
        print("combined",bounds,len(rows),[round(float(scoring(a[0],v)),3) for v in a[1:]])


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory",type=Path)
    main(parser.parse_args().directory)
