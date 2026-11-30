"""Exact limited views of locally price-matched balanced patterns under random pose."""

from collections import defaultdict
from functools import cache
from itertools import combinations, product

import numpy as np

from pattern_edits import components
from patterns import balanced, orbit, signature


@cache
def poses(word):
    n = len(word)
    bits = np.array(list(map(int,word)),dtype=np.uint8)
    return np.array([np.roll(arr,i) ^ flip for arr in (bits,bits[::-1])
                     for i in range(n) for flip in (0,1)])


@cache
def views(word, width):
    images = poses(word)
    offsets = np.array([(0,)+rest for rest in combinations(range(1,len(word)),width-1)])
    codes = (images[:,offsets] * (1 << np.arange(width))).sum(axis=2)
    bins = 2**width
    # Include the offset index in the code to tabulate all views in one pass.
    merged = codes + bins*np.arange(len(offsets))
    return np.bincount(merged.ravel(),minlength=len(offsets)*bins).reshape(-1,bins)


def best(a,b,width):
    distance = np.abs(views(a,width)-views(b,width)).sum(axis=1)
    index = int(distance.argmax())
    return .5 + distance[index]/(4*len(poses(a))), index


def noise_kernel(width,error):
    codes = range(2**width)
    return np.array([[error**((i^j).bit_count())*(1-error)**(width-(i^j).bit_count())
                      for j in codes] for i in codes])


def summarize():
    words=balanced(12)
    signatures=defaultdict(list)
    for w in words:
        signatures[signature(w,3)].append(w)
    pairs, cheap = [], set()
    for group in signatures.values():
        same_cost=[(a,b) for a,b in combinations(sorted(group),2) if int(b,2) not in orbit(a)]
        pairs.extend(same_cost)
        for section,_ in components(group,3):
            cheap.update(combinations(sorted(section),2))
    visible, editable, flat, fourth = set(),set(),[],[]
    for a,b in pairs:
        acc,_ = best(a,b,2)
        if acc >= .7:
            visible.update([a,b])
            if (a,b) in cheap:
                editable.update([a,b])
        if acc == .5:
            flat.append((a,b))
            score,index=best(a,b,4)
            if score > .5:
                fourth.append((score,a,b,index))
    print("total cost-matched inequivalent pairs, products",len(pairs),len({w for pair in pairs for w in pair}))
    print("two-tile 70% products, also three-tile-edit connected",len(visible),len(editable))
    print("all pair views identical; four tiles discriminate",len(flat),len(fourth))
    pool = fourth or [(best(a,b,4)[0],a,b,best(a,b,4)[1]) for a,b in pairs]
    score,a,b,index = min(pool,key=lambda x:(-x[0],x[1],x[2]))
    offset = [(0,)+x for x in combinations(range(1,12),3)][index]
    print("selected pair, offsets, editable?",a,b,offset,(a,b) in cheap)
    assert .5 <= score <= 1
    diff=views(a,4)[index]-views(b,4)[index]
    for e in (0,.05,.1,.2,.5):
        acc=.5 + abs(diff @ noise_kernel(4,e)).sum()/(4*len(poses(a)))
        print("four-tile readout at error",e,"accuracy",round(float(acc),6))
    if flat:
        # Verify the exact implication from color sign symmetry on every such catalog pair.
        assert all(best(x,y,3)[0] == .5 for x,y in flat)


def first_pair_hidden_from_two():
    """Widen the catalog after the negative result at balanced length twelve."""
    for n in (12, 14, 16):
        groups = defaultdict(list)
        for word in product("01",repeat=n):
            w = "".join(word)
            if not 2 <= w.count("1") <= n//2:
                continue
            # Circular pair disagreement at each separation is a sufficient
            # signature for every two-tile view after location and color randomization.
            code = int(w,2)
            distances = tuple((code ^ int(w[j:]+w[:j],2)).bit_count() for j in range(1,n//2+1))
            groups[signature(w,3),distances].append(w)
        hidden = [(a,b) for group in groups.values() for a,b in combinations(sorted(group),2)
                  if int(b,2) not in orbit(a)]
        print("extended catalog",n,"pairs hidden from every two-tile view",len(hidden))
        for a,b in sorted(hidden):
            score,index = best(a,b,4)
            if score > .5:
                offsets = [(0,)+x for x in combinations(range(1,n),3)][index]
                assert best(a,b,2)[0] == best(a,b,3)[0] == .5
                print("first four-tile separator",a,b,"pigments",a.count("1"),offsets,score)
                return


if __name__ == "__main__":
    summarize()
    first_pair_hidden_from_two()
