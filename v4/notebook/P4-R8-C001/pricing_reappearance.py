"""Run positive-cost approval markets on the seven original W1 judge societies."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "P4-R1-C001"))
from judge_society import cell_kernel, panel_kernel, partitions, refines, twin_partition, vindicated, worlds


def powerset(m):
    return [frozenset(ids) for k in range(m+1) for ids in combinations(range(m),k)]


def prices(p,q,prior_kernel,later_kernel,labels):
    """Settle on one uniformly drawn category of the entire later panel."""
    old = cell_kernel(q, prior_kernel, labels)
    new = cell_kernel(q, later_kernel, labels)
    mass = np.bincount(labels, weights=q)
    cash = 0.
    for i,wi in enumerate(mass):
        signal = p @ old[:,i,:]
        for j,wj in enumerate(mass):
            unconditional = p @ new[:,j,:]
            joint = (old[:,i,:].T * p) @ new[:,j,:]
            supported = signal>1e-14
            deviation = joint[supported] / signal[supported,None] - unconditional
            cash += wi*wj * np.sum(signal[supported,None] * deviation**2) / (2*len(unconditional))
    return cash


def replay(w):
    name, p, q, f, r, g, names, _, _ = w
    p,q = np.array(p),np.array(q)
    all_sets = powerset(len(g))
    sets = {s:twin_partition(p,panel_kernel(f,r,g,s)) for s in all_sets}
    panel = panel_kernel(f,r,g,range(len(g)))
    courses = list(partitions(len(q)))
    premium = {c:np.array([prices(p,q,panel_kernel(f,r,g,[j]),panel,c)
                            for j in range(len(g))]) for c in courses}
    for c,v in premium.items():
        assert set(np.flatnonzero(v>1e-12)) == vindicated(p,q,f,r,g,c)
        assert all(np.all(premium[d] >= v-1e-12) for d in courses if refines(d,c))
    top = tuple(range(len(q)))
    seeds = frozenset(), frozenset(range(len(g)))
    print(name, "cash at bottom / full task resolution", [round(x,8) for x in premium[sets[seeds[0]]]],
          [round(x,8) for x in premium[top]])
    def fixed(seed,fee):
        while True:
            nxt=frozenset(np.flatnonzero(premium[sets[seed]]>fee+1e-12))
            if nxt==seed:
                return tuple(names[i] for i in sorted(seed))
            seed=nxt
    print("lowest / highest licensed panels at fees",
          [(fee, *(fixed(seed,fee) for seed in seeds)) for fee in (0,.00001,.0001,.001)])


def single_judge():
    # Probability of an approval at each task, conditional on the persistent low/high skill.
    law = [(F(1,5),F(2,5)), (F(3,5),F(4,5))]
    flat = [tuple(sum(row[i] for row in law)/2 for i in range(2))]
    def values(rows, payoff):
        extra = 0
        base = F(0)
        for a in rows:
            for b in rows:
                q = sum(b)/2
                base += payoff(q)
                for y in (0,1):
                    lik = [v if y else 1-v for v in a]
                    m = sum(lik)/2
                    post = sum(l*v for l,v in zip(lik,b))/sum(lik)
                    extra += m*(payoff(post)-payoff(q))
        return base/len(rows)**2,extra/len(rows)**2
    for tag,return_at in [('uniform',lambda q:q*q/2),('one fixed strike',lambda q:max(0,q-F(1,2)))]:
        old = values(flat,return_at)
        fine = values(law,return_at)
        print(tag,'coarse (baseline, receipt)',old,'fine',fine,'both services jointly',sum(fine)-old[0])
    assert values(flat,lambda q:max(0,q-F(1,2)))[1]==F(1,100)
    assert values(law,lambda q:max(0,q-F(1,2)))[1]==0


if __name__=='__main__':
    single_judge()
    for w in worlds():
        replay(w)
