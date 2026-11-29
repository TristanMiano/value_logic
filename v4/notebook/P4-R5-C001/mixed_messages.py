"""Certify randomized archive codes on the entire continuous one-read menu."""

import argparse
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
import json
from pathlib import Path

import networkx as nx
import numpy as np
from summary_bits import TYPES, OfferTest, rational
import z3


RANGE = ((F(1,5),F(9,10)), (F(1,5),F(9,10)), (F(0),F(2,5)))
SIMPLEX = [(F(0),F(0)),(F(1),F(0)),(F(0),F(1))]


@lru_cache(maxsize=40000)
def pay(i, offer):
    u,v = TYPES[i]
    dx,dj,c = offer
    return u*v/2, dx*v/2-c, dj*u/2-c


def clip(poly, A, B, limit):
    if not poly:
        return []
    d = [A*x+B*y-limit for x,y in poly]
    if max(d) <= 0:
        return poly
    if min(d) > 0:
        return []
    out = []
    for j,(x,y) in enumerate(poly):
        k = (j-1) % len(poly)
        if (d[j]>0) != (d[k]>0):
            if d[j] != 0 and d[k] != 0:
                t = d[k]/(d[k]-d[j])
                out.append((poly[k][0]+t*(x-poly[k][0]),poly[k][1]+t*(y-poly[k][1])))
            elif d[k] == 0:
                out.append(poly[k])
        if d[j] <= 0:
            out.append((x,y))
    return list(dict.fromkeys(out))


def common(members, box, tol):
    (xl,xh),(jl,jh),(cl,ch) = box
    # These three worst corners for regret against each pure rival work for EVERY action lottery.
    offers = ((xl,jl,ch),(xh,jl,cl),(xl,jh,cl))
    poly = SIMPLEX
    for i in members:
        for b,offer in enumerate(offers):
            q = pay(i,offer)
            poly = clip(poly,q[2]-q[0],q[2]-q[1],tol+q[2]-q[b])
            if not poly:
                return None
    return poly[0]


def point(offer):
    return tuple((v,v) for v in offer)


def reduced_witness(members, offer, tol):
    group = list(members)
    for i in members:
        keep = [j for j in group if j!=i]
        if common(keep,point(offer),tol) is None:
            group = keep
    assert 2 <= len(group) <= 3
    return tuple(group), offer


def grid():
    return list(product([F(1,5)+F(7*i,100) for i in range(11)],
                        [F(1,5)+F(7*i,100) for i in range(11)], [F(j,60) for j in range(25)]))


def pair_candidates(offers):
    """Numerically propose exact finite-menu witnesses. A miss here only costs later search."""
    a = np.array(offers,float)
    u,v = np.array(TYPES,float).T
    q = np.stack(np.broadcast_arrays(u[None]*v[None]/2, a[:,0,None]*v/2-a[:,2,None],
                                      a[:,1,None]*u/2-a[:,2,None]),axis=2)
    gap = q.max(axis=2,keepdims=True)-q
    rows = []
    for i,j in combinations(range(len(TYPES)),2):
        g = gap[:,j]
        slope = gap[:,i]-g
        best = np.zeros(len(a))
        for h,k in combinations(range(3),2):
            den = slope[:,h]-slope[:,k]
            p = np.divide(g[:,k]-g[:,h],den,out=np.zeros_like(den),where=abs(den)>1e-14).clip(0,1)
            best = np.maximum(best,(g+p[:,None]*slope).min(axis=1))
        k = int(best.argmax())
        rows.append((i,j,float(best[k]),k))
    return rows


def partition_box(box, axis):
    lo, hi = box[axis]
    mid = (lo+hi)/2
    return [tuple((a,b) if i!=axis else part for i,(a,b) in enumerate(box))
            for part in ((lo,mid),(mid,hi))]


def certify(group,tol,pure,limit=15000,depth=27):
    for axis in (0,1):
        own = {TYPES[i][axis] for i in group}
        other = [TYPES[i][1-axis] for i in group]
        if len(own)==1 and min(other)>=F(9,10):
            # The rival channel is dominated everywhere. All reservations have a common sign.
            peak = (max(other)-min(other))*max(F(0),F(9,10)-next(iter(own)))/8
            if peak<=tol:
                return dict(leaves=1,nodes=1,deepest=0,threshold_spread_bound=str(peak))
    if len(group)==1 or pure.witness(group) is None:
        return dict(leaves=1,nodes=1,deepest=0,pure_at_each_menu=True)
    todo = [(RANGE,0)]
    nodes = leaves = deepest = 0
    while todo:
        box,level = todo.pop()
        nodes += 1
        if common(group,box,tol) is not None:
            leaves += 1
            deepest = max(deepest,level)
            continue
        center = tuple((a+b)/2 for a,b in box)
        for z in (center,*product(*box)):
            if common(group,point(z),tol) is None:
                e,offer = reduced_witness(group,z,tol)
                return dict(bad=e,offer=offer)
        if level >= 6 and level % 3 == 0:
            pure.solver.push()
            for variable,(lo,hi) in zip(z3.Reals('dx dj fee'),box):
                pure.solver.add(variable>=rational(lo),variable<=rational(hi))
            possible = pure.witness(group) is None
            pure.solver.pop()
            if possible:
                leaves += 1
                deepest = max(deepest,level)
                continue
        if level >= depth or nodes >= limit:
            return dict(unresolved=True, nodes=nodes,level=level,box=box)
        widths = [float(b-a)*w for (a,b),w in zip(box,(.5,.5,1.))]
        axis = int(np.argmax(widths))
        todo.extend((p,level+1) for p in partition_box(box,axis))
    return dict(leaves=leaves,nodes=nodes,deepest=deepest)


def coloring(k,graph,extra,clique):
    m = z3.Solver()
    c = [z3.Int(f"m_{i}") for i in graph.nodes]
    for v in c:
        m.add(v>=0,v<k)
    for i,v in enumerate(clique):
        m.add(c[v]==i)
    for i,j in graph.edges:
        m.add(c[i]!=c[j])
    for group in extra:
        m.add(z3.Or([c[group[0]]!=c[j] for j in group[1:]]))
    status = m.check()
    if status == z3.unknown:
        raise RuntimeError(m.reason_unknown())
    if status == z3.unsat:
        return None
    model = m.model()
    groups = [[] for _ in range(k)]
    for i,s in enumerate(c):
        groups[model.eval(s).as_long()].append(i)
    return [tuple(g) for g in groups if g]


def solve(tol,offers,pairs):
    graph = nx.Graph()
    graph.add_nodes_from(range(len(TYPES)))
    witnesses = {}
    for i,j,loss,k in pairs:
        if loss>float(tol)+1e-10:
            offer = offers[k]
            assert common((i,j),point(offer),tol) is None
            graph.add_edge(i,j)
            witnesses[(i,j)] = offer
    lower = len(max(nx.find_cliques(graph),key=len))
    stored = {}
    pure = OfferTest(tol)
    skipped = set()
    unproved = []
    for k in range(lower,len(TYPES)+1):
        skipped.clear()
        while True:
            clique = sorted(max(nx.find_cliques(graph),key=len))
            if len(clique)>k:
                lower = max(lower,len(clique))
                break
            triples = {edge for edge in witnesses if len(edge)==3}
            groups = coloring(k,graph,triples|skipped,clique)
            if groups is None:
                if not skipped:
                    lower = max(lower,k+1)
                break
            changed = False
            for g in groups:
                if g not in stored:
                    stored[g] = certify(g,tol,pure)
                result = stored[g]
                if "bad" in result:
                    edge,offer = result["bad"],result["offer"]
                    witnesses[edge] = offer
                    if len(edge)==2:
                        graph.add_edge(*edge)
                    changed = True
                elif "unresolved" in result:
                    # Only exclude this grouping in the search for an UPPER certificate.
                    skipped.add(g)
                    if len(unproved)<20:
                        unproved.append(g)
                    changed = True
            if not changed:
                clique = sorted(max(nx.find_cliques(graph),key=len))
                return dict(tolerance=str(tol),lower=max(lower,len(clique)),upper=len(groups),groups=groups,
                            group_certificates=[stored[g] for g in groups],clique=clique,
                            lower_witnesses=[(e,list(map(str,z))) for e,z in sorted(witnesses.items())
                                             if set(e)<=set(clique) or lower>len(clique)],
                            sampled_pair_edges=graph.number_of_edges(),added_triple_edges=len(triples),
                            omitted_upper_candidates=unproved)
    raise AssertionError("Single types always have feasible price-dependent actions.")


def main():
    arg = argparse.ArgumentParser(description=__doc__)
    arg.add_argument("--output",type=Path,default=Path("mixed_messages.json"))
    arg.add_argument("--tolerances",nargs="+",default=["1/5","1/10","1/20","1/50","1/100","1/200","1/1000"])
    args = arg.parse_args()
    offers = grid()
    pairs = pair_candidates(offers)
    rows = []
    for tol in args.tolerances:
        row = solve(F(tol),offers,pairs)
        rows.append(row)
        print(tol,row["lower"],row["upper"],flush=True)
        args.output.write_text(json.dumps(dict(rows=rows),separators=(",",":"))+"\n",encoding="utf-8",newline="\n")


if __name__ == "__main__":
    main()
