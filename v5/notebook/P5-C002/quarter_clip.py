"""Independent clipping check for the 90% thresholds. P5-C002, Codex (GPT-6).
No reuse of parameterized masks, formula coefficients or row enumeration from
quarter_bound.py. Requires NumPy, uses ordinary double precision.
"""
import json
from pathlib import Path
from itertools import product, combinations

import numpy as np


def run(tab, h):
    # Work in terms of the probability of sending the consensus message.
    corners = np.array(list(product([0.,1.],repeat=16)))
    corners[:,15] = (corners[:,15]+1)/2
    train, cal, test = (np.array(tab[key], dtype=float) for key in ("tr","cal","test"))
    baseline = train[:,1:5].sum(0)/train[:,0].sum()

    def original(plans):
        a = plans @ train[:,:5]
        b = train[:,:5].sum(0)-a
        gain = np.zeros(len(plans))
        for v in (a,b):
            p = v[:,1:]/np.maximum(1.e-14, v[:,:1])
            error = p-baseline
            for i,j in combinations(range(4),2):
                for s in [-1,1]:
                    gain += v[:,0]*(error[:,i]+s*error[:,j])**2 / (4*6*2)
        return gain/train[:,0].sum()
    old = original(corners)
    assigned = np.zeros(16)
    assigned[15] = 1
    if h==0:
        assigned[0] = 1
    assert abs(original(assigned[None,:])[0]-old.max()) < 1e-13
    for col, bound in zip((slice(1,5),slice(5,11)),[[.005546862,.002990419],
                                                    [.006732786,.003351236]][h]):
        ref = cal[:,col].sum(0)/cal[:,0].sum()
        def money(price):
            return (test[:,col]*price-test[:,0:1]*price**2/2).mean(1)/test[:,0].sum()
        v = []
        for z in (1-assigned, assigned):
            v.append(money((z@cal[:,col])/(z@cal[:,0]))-money(ref))
        new = corners@v[1]+(1-corners)@v[0]
        def maximum(limit):
            inside = np.flatnonzero(new<=limit)
            best = old[inside].max()
            for j in range(16):
                other = inside ^ (1<<j)
                cross = new[other]>limit
                x, y = inside[cross],other[cross]
                if not len(x):
                    continue
                w = ((limit-new[x])/(new[y]-new[x]))[:,None]
                gain = original(corners[x]+w*(corners[y]-corners[x]))
                best = max(best, gain.max())
            return best/old.max()
        u, v1 = maximum(bound), maximum(bound+1e-9)
        print(h, col, "90% bracket", "%.13f" % u, "%.13f" % v1)
        assert u<.9<v1


if __name__=="__main__":
    for h, tab in enumerate(json.loads(Path(__file__).with_name("quarter_cells.json").read_text())):
        run(tab,h)
