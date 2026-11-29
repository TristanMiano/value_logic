"""Price a linked outcome in a pair of apparently coherent self-forecasts."""
from fractions import Fraction as F
from itertools import combinations

import numpy as np
from scipy.optimize import linprog


def example():
    w = list(map(F,("7/20","3/20","3/20","7/20")))
    p = [F(2,5),F(2,5),F(3,5),F(3,5)]
    q = [F(1,4),F(3,4)]*2
    sign = [1,-1,-1,1]
    d = F(3,100)
    conditional = [[b+x*d*z/h for b,z,h in zip(q,sign,w)] for x in (-1,1)]
    for mu in conditional:
        for j in range(2):
            for group,level in [([2*j,2*j+1],p[2*j]),([j,j+2],q[j])]:
                assert sum(w[i]*(mu[i]-level) for i in group)==0
            assert sum(w[i]*(q[i]-p[i]) for i in (2*j,2*j+1))==0
    known_gain = sum(d*d/h for h in w)/2
    prices = []
    for i,h in enumerate(w):
        first = F(0)
        for y in (False,True):
            likelihood = [v[i] if y else 1-v[i] for v in conditional]
            chance = sum(likelihood)/2
            signed = d*(likelihood[1]-likelihood[0])/sum(likelihood)
            first += chance*sum(signed*signed/b for b in w)/2
        formula = d**4/(h*h*q[i]*(1-q[i]))*sum(1/b for b in w)/2
        assert first==formula
        prices.append(first)
    print("two conditional tables",conditional)
    print("known departure, one-cell prices, random-case price",known_gain,prices,sum(a*b for a,b in zip(w,prices)))
    for i in range(4):
        G = F(3,5)
        mu = conditional[1][i]
        loss = max(0,mu-G) - (mu-G)*(q[i]>=G)
        print("cell, calibrated Q, actual conditional, .60-price loss",i,q[i],mu,w[i]*loss)


def complements_cost(graph, costs, n):
    """Minimum-cost measured cells = complement of a maximum-cost spanning forest."""
    parent = list(range(2*n))
    def root(a):
        while parent[a]!=a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a
    keep = set()
    for u in sorted(range(len(graph)),key=costs.__getitem__,reverse=True):
        i,j = graph[u]
        a,b = root(i),root(n+j)
        if a!=b:
            parent[a] = b
            keep.add(u)
    return set(range(len(graph)))-keep


def graph_checks():
    rng = np.random.default_rng(751246)
    for _ in range(45):
        n = int(rng.integers(2,5))
        graph = [(i,j) for i in range(n) for j in range(n) if rng.random()<.68]
        if not graph:
            continue
        costs = rng.integers(1,30,len(graph))
        M = np.zeros((2*n,len(graph)))
        for edge,(u,v) in enumerate(graph):
            M[u,edge] = M[n+v,edge] = 1
        rank = np.linalg.matrix_rank(M)
        measured = complements_cost(graph,costs,n)
        assert len(measured)==len(graph)-rank
        if len(graph)<=12:
            def enough(bought):
                remaining = [i for i in range(len(graph)) if i not in bought]
                return not remaining or np.linalg.matrix_rank(M[:,remaining])==len(remaining)
            optimum = min(sum(costs[i] for i in take) for take in combinations(range(len(graph)),len(measured))
                          if enough(take))
            assert optimum==sum(costs[i] for i in measured)
        w = rng.uniform(.1,1,len(graph))
        w /= sum(w)
        q = rng.uniform(.15,.85,n)
        z0 = w*np.array([q[v] for u,v in graph])
        for remove in (None,next(iter(measured),None)):
            observed = measured-{remove}
            bounds = [(v,v) if i in observed else (0,w[i]) for i,v in enumerate(z0)]
            widths = []
            for unit in np.eye(len(graph)):
                lo = linprog(unit,A_eq=M,b_eq=M@z0,bounds=bounds)
                hi = linprog(-unit,A_eq=M,b_eq=M@z0,bounds=bounds)
                assert lo.success and hi.success
                widths.append(-hi.fun-lo.fun)
            assert (max(widths)<1e-7)==(remove is None)
    print("45 seeded marginal tables, independent rank/LP checks passed")


if __name__ == "__main__":
    example()
    graph_checks()
