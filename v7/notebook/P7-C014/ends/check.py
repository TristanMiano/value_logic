"""Small systems check for the maximum ordinary amplification.
Run python check.py DEST. Integer costs. 999 labels an absent edge.
Codex (GPT-6), P7-C014.
"""
import csv
import sys
from collections import Counter
from itertools import product, permutations
from pathlib import Path

import numpy as np


INF = 999


def shortest(a):
    a = a.copy()
    for k in range(len(a)):
        np.minimum(a, a[:, k, None] + a[None, k, :], out=a)
    return a


def old_new(n):
    arcs = list(permutations(range(n), 2))
    if n in (2, 3):
        opts = [(a,b) for a in (1, 2, INF) for b in (1, 2, INF) if b <= a]
        for case in product(opts, repeat=len(arcs)):
            g = np.zeros((n,n), dtype=int)
            h = g.copy()
            for (i,j),(a,b) in zip(arcs,case):
                g[i,j],h[i,j] = a,b
            yield g,h
    else:
        rng = np.random.default_rng([140000, n])
        for test in range({4:2048, 5:512, 6:96}[n]):
            g = rng.choice([1,2,3,5,9,INF,INF,INF],size=(n,n))
            np.fill_diagonal(g,0)
            h = g.copy()
            count = 1 if test%2 else rng.integers(2,len(arcs)+1)
            for l in rng.choice(len(arcs), size=count, replace=False):
                i,j = arcs[l]
                h[i,j] = min(g[i,j], rng.integers(1,6))
            yield g,h


def feasible(D,d,maps):
    # A strict cell exists iff each strict price-difference cycle has
    # positive length. Scale by n+1 and subtract one per strict inequality.
    # Use an effectively infinite absent edge and skip constraints on self.
    n = len(D)
    ids = np.arange(n)
    z = np.zeros(len(maps), dtype=bool)
    valid = (d[ids, maps] < INF).all(1)
    f = maps[valid]
    idx = np.arange(len(f))
    costs = np.broadcast_to(D, (len(f),n,n)).copy()
    for i in ids:
        # p[k]-p[f[i]] < d[i,k]-d[i,f[i]]
        j = f[:,i]
        costs[idx,j,:] = np.minimum(costs[idx,j,:],
                                    d[None,i,:] - d[i,j,None])
    costs = costs*(n+1)-1
    costs[:,ids,ids] = 0
    for k in ids:
        np.minimum(costs, costs[:,:,k,None]+costs[:,None,k,:], out=costs)
    z[valid] = (costs[:,ids,ids] >= 0).all(1)
    return z


def check(n):
    ids = np.arange(n)
    maps = np.array(list(product(ids,repeat=n)))
    # A strict winning destination has to select itself since d is closed.
    maps = maps[np.all(maps[np.arange(len(maps))[:,None],maps]==maps,axis=1)]
    multiplicity = (maps[:,:,None] == ids).sum(1)
    cuts = np.array([(0,)+s for s in product([0,1],repeat=n-1) if sum(s)])
    den = cuts.sum(1)*(n-cuts.sum(1))
    c = multiplicity @ cuts.T
    ratios = (c*(n-c)/den).max(1)
    count = Counter()
    cache = {}
    for g,h in old_new(n):
        D,d = shortest(g),shortest(h)
        key = D.tobytes()+d.tobytes()
        if key not in cache:
            ok = feasible(D,d,maps)
            best = ratios[ok].max()
            E = np.zeros((n,n),dtype=bool)
            for j in ids:
                k = ids[ids!=j]
                E[:,j] = d[:,j] < (d[:,k]+D[k,j]).min(1)
            q = E.sum(0).max()
            m = min(q,n//2)
            assert abs(best*(n-1)-m*(n-m)) < 1.e-10
            for j in ids:
                possible = set(multiplicity[ok,j])
                assert possible-{0}==set(range(1,E[:,j].sum()+1))
                assert np.array_equal(E[:,j], (maps[ok]==j).any(0))
            if np.sum(g!=h)==1:
                i,j = np.argwhere(g!=h)[0]
                expected = D[:,i]+h[i,j] < D[:,j]
                expected[j] = True
                assert np.array_equal(expected,E[:,j])
            cache[key] = (q, int(ok.sum()), int(best>1))
        q, size, expands = cache[key]
        count[q] += 1
        count['total'] += 1
        count['can_increase'] += expands
    return [n,count['total'],len(cache),sum(x[1] for x in cache.values()),
            count['can_increase'], *[count[i] for i in range(1,7)]]


def main(dest):
    dest.mkdir(exist_ok=True,parents=True)
    with open(dest/'checks.csv','w',newline='') as output:
        w = csv.writer(output, lineterminator='\n')
        w.writerow(['n','graphs','distinct_closures','cells','amplifiable',
                    *['reach'+str(i) for i in range(1,7)]])
        for n in range(2,7):
            row = check(n)
            print(row,flush=True)
            w.writerow(row)


if __name__ == '__main__':
    main(Path(sys.argv[1]))
