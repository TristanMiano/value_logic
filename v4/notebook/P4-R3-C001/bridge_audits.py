"""Which paired counts must be retained to transfer a binary historical attribute?"""

from collections import Counter
from itertools import combinations
from random import Random

import networkx as nx

LOW, HIGH = ("target",0), ("target",1)


def edge_nodes(edge, target, good):
    old,new = edge
    end = ("new",new) if new != target else (HIGH if old in good else LOW)
    return ("old",old), end


def conditional_bounds(table, target, good, bounds=None):
    """Exact range of the HIGH mass for fixed margins and allowed cell intervals."""
    bounds = bounds or {}
    rows, cols = Counter(), Counter()
    for (old,new),value in table.items():
        rows[old] += value
        cols[new] += value
    graph = nx.DiGraph()
    graph.add_nodes_from((LOW,HIGH))
    for edge,p in table.items():
        old,new = edge
        lo,hi = bounds.get(edge,(0,min(rows[old],cols[new])))
        assert lo <= p <= hi
        u,v = edge_nodes(edge,target,good)
        graph.add_edge(u,v,capacity=hi-p)
        graph.add_edge(v,u,capacity=p-lo)
    central = sum(p for (old,new),p in table.items() if new==target and old in good)
    return (central-nx.maximum_flow_value(graph,HIGH,LOW),
            central+nx.maximum_flow_value(graph,LOW,HIGH))


def cheapest_audit(table, target, good, fees):
    """A minimum-fee selection that identifies the target mass for every table."""
    assert all(p>0 for p in table.values())  # relative interior of this support
    graph = nx.Graph()
    graph.add_nodes_from((LOW,HIGH))
    for edge,cost in fees.items():
        assert cost >= 0
        graph.add_edge(*edge_nodes(edge,target,good),capacity=cost)
    cost,(side,_) = nx.minimum_cut(graph,LOW,HIGH)
    cut = [e for e in fees if len(set(edge_nodes(e,target,good)) & side)==1]
    assert sum(fees[e] for e in cut) == cost
    lo,hi = conditional_bounds(table,target,good,{e:(table[e],table[e]) for e in cut})
    assert lo == hi
    return cost,cut


def enumerate_tables(table):
    """Independent integer enumeration for small transportation polytopes."""
    rows,cols = Counter(),Counter()
    for (i,j),v in table.items():
        rows[i] += v
        cols[j] += v
    edges = list(table)
    prefix = {}
    def visit(k):
        if k==len(edges):
            if not any(rows.values()) and not any(cols.values()):
                yield dict(prefix)
            return
        e = edges[k]
        i,j = e
        for v in range(min(rows[i],cols[j])+1):
            rows[i] -= v
            cols[j] -= v
            prefix[e] = v
            yield from visit(k+1)
            rows[i] += v
            cols[j] += v
    return visit(0)


def check():
    rng=Random(73103)
    nchecks=0
    for _ in range(60):
        nr,nc=rng.choice([(2,2),(2,3),(3,2)])
        table = {(i,j):rng.randrange(1,4) for i in range(nr) for j in range(nc) if rng.random()<.85}
        if not table:
            continue
        target=next(iter(table))[1]
        good={i for i in range(nr) if rng.random()<.5}
        fees={e:rng.randrange(1,7) for e in table}
        candidates=list(enumerate_tables(table))
        def queried(t):
            return sum(v for (i,j),v in t.items() if i in good and j==target)
        sets={e:(max(0,v-1),v+1) for e,v in table.items() if rng.random()<.5}
        values=[queried(t) for t in candidates if all(lo<=t[e]<=hi for e,(lo,hi) in sets.items())]
        assert conditional_bounds(table,target,good,sets)==(min(values),max(values))
        best,_=cheapest_audit(table,target,good,fees)
        for m in range(len(table)+1):
            for choice in combinations(table,m):
                if sum(fees[e] for e in choice)<best:
                    assert any(queried(t)!=queried(table) and
                               all(t[e]==table[e] for e in choice) for t in candidates)
        nchecks+=1
    print("exact residual-flow ranges and minimum audit fees checked on",nchecks,"small tables")


if __name__ == "__main__":
    check()
