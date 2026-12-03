"""Decode a ring directly from counts, and price selective access to a joint count."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
import numpy as np

from routing_from_reservations import PAIRS, ring_panel


def decode(single,pair):
    common = {frozenset(ids):int(n) for ids,n in zip(PAIRS,pair)}
    root, = np.flatnonzero(single==5)
    end = list(np.flatnonzero(single==9))
    near, middle = [],[]
    for i in np.flatnonzero(single==7):
        (near if common[frozenset((root,i))]==2 else middle).append(i)
    edges = set()
    def edge(i,j):
        edges.add(frozenset((i,j)))
    for i in near:
        edge(root,i)
    for first,second in [(near,middle),(middle,end)]:
        for i in first:
            for j in second:
                if common[frozenset((i,j))]==3:
                    edge(i,j)
    edge(*end)
    assert len(edges)==7 and len(near)==len(middle)==len(end)==2
    return root,tuple(frozenset(p) in edges for p in PAIRS)


def optimal(counts,target):
    """Minimize worst reads, then mean reads subject to that minimum worst depth."""
    @lru_cache(None)
    def at(states,cap):
        if len({target[i] for i in states})==1:
            return 0
        if cap==0:
            return np.inf
        answers=[]
        for col in counts.T:
            groups={}
            for i in states:
                groups.setdefault(col[i],[]).append(i)
            if len(groups)>1:
                answers.append(len(states)+sum(at(tuple(g),cap-1) for g in groups.values()))
        return min(answers,default=np.inf)
    states=tuple(range(len(counts)))
    for depth in range(9):
        total=at(states,depth)
        if np.isfinite(total):
            return depth,F(total,len(states))
    raise RuntimeError("Depth limit exceeded.")


def main():
    starts,_,archive,wires,controls=ring_panel()
    sold=archive>=4
    triples=np.array([[h>>i&1 for i in range(7)] for h in starts])
    incidence=np.array([triples[:,i]*triples[:,j] for i,j in PAIRS]).T
    single=sold@triples
    both=sold@incidence
    for a,b,g,c in zip(single,both,wires,controls):
        control,edges=decode(a,b)
        assert control==c and tuple(g)==edges
    group=np.all(single==single[0],axis=1)
    assert group.sum()==24
    counts=both[group]
    g=wires[group]
    prob=g.mean(axis=0)
    print("degree-only archives and possible setups",len(np.unique(single,axis=0)),len(g))
    print("degrees, joint matrix off-diagonal",single[0],both[0])
    print("degree-only distinct edge chances",Counter(F(int(i),len(g)) for i in g.sum(axis=0)),
          "new income",np.maximum(prob-.5,0).mean())
    print("all wires, minimax reads and optimal mean at that cap", optimal(counts,[tuple(row) for row in g]))
    jobs=[optimal(counts,g[:,j]) for j in range(g.shape[1])]
    print("named-link read requirements",Counter(jobs),"uniform mean",sum(m for _,m in jobs)/len(jobs))


if __name__=='__main__':
    main()
