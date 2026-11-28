"""Signed and magnitude information in independently repeated sensor-pair jobs."""
from fractions import Fraction as F
from itertools import combinations,product
from math import ceil, prod

import numpy as np
from scipy.stats import binom


def sign_distance(edges,n):
    return min(sum((colors[i]^colors[j]) != (lag%2) for i,j,lag in edges)
               for bits in product((0,1),repeat=n-1) for colors in [(0,)+bits])


def compatible(edges,n):
    # All magnitude slopes are freely adjustable in an interior neighborhood.
    adj = [[] for _ in range(n)]
    for i,j,lag in edges:
        adj[i].append((j,lag))
        adj[j].append((i,lag))
    affine = {}
    for root in range(n):
        if root in affine:
            continue
        affine[root] = (1,0)
        stack, fixed = [root],None
        while stack:
            i=stack.pop()
            sign,bias=affine[i]
            for j,lag in adj[i]:
                if j not in affine:
                    affine[j]=(-sign,lag-bias)
                    stack.append(j)
                    continue
                s,b=affine[j]
                if not sign+s:
                    if bias+b!=lag:
                        return False
                else:
                    val=F(lag-bias-b,sign+s)
                    if fixed is not None and val!=fixed:
                        return False
                    fixed=val
    return True


def scale_distance(edges,n):
    for k in range(len(edges)+1):
        if any(compatible(menu,n) for menu in combinations(edges,len(edges)-k)):
            return k


def graph_checks():
    candidates=[(0,1,1),(0,1,2),(1,2,1),(0,2,1),(0,2,3),(2,2,1)]
    counts={}
    for size in range(len(candidates)+1):
        for edges in combinations(candidates,size):
            opposite = set()
            for sign in (-1,1):
                for colors in product((-1,1),repeat=3):
                    v=tuple(colors[i]*colors[j]*sign**l for i,j,l in edges)
                    opposite.add((sign,v))
            disjoint = all((-s,v) not in opposite for s,v in opposite)
            assert disjoint == (sign_distance(edges,3)>0)
            # Independently verify the affine feasibility via real matrix rank.
            a=np.zeros((size,3))
            for k,(i,j,lag) in enumerate(edges):
                a[k,i]+=1; a[k,j]+=1
            rhs=np.array([e[2] for e in edges])
            rank_ok=not size or np.linalg.matrix_rank(a)==np.linalg.matrix_rank(np.column_stack((a,rhs)))
            assert compatible(edges,3)==rank_ok
            key=(disjoint,not rank_ok)
            counts[key]=counts.get(key,0)+1
    print("64 menus (sign,size) identifiable",counts)
    graph=[(i,j,1) for i,j in combinations(range(5),2)]
    least = min(k for k in range(11) if any(sign_distance(e,5)>2 for e in combinations(graph,k)))
    assert least==9
    for name,edges in (("triangle",graph[:0]+[(0,1,1),(1,2,1),(0,2,1)]),
                       ("K5",graph),("K5 plus 3 second lags",graph+[(0,1,2),(2,3,2),(4,0,2)])):
        print(name,"opposite sign distance",sign_distance(edges,5),"different magnitude distance",scale_distance(edges,5))


def cost(target=.05):
    magnitudes=list(map(float,(F(42,125),F(7,25),F(21,100))))
    samples=np.arange(1,18000,2)
    certs = [1-2*binom.cdf(samples//2,samples,(1+m)/2) for m in magnitudes]
    threshold=1-2*target
    n=int(samples[np.searchsorted(np.prod(certs,axis=0),threshold)])
    combined=prod(magnitudes)
    simple=1-2*binom.cdf(samples//2,samples,(1+combined)/2)
    n_one=int(samples[np.searchsorted(simple,threshold)])
    print("same local sample size",n,"product-only samples per edge",n_one)
    best=n*3
    lengths=[n]*3
    for i,ni in enumerate(samples):
        if ni>=best:
            break
        for j,nj in enumerate(samples):
            if ni+nj>=best:
                break
            idx=np.searchsorted(certs[2],threshold/(certs[0][i]*certs[1][j]))
            if idx<len(samples) and ni+nj+samples[idx]<best:
                best=int(ni+nj+samples[idx]); lengths=[int(ni),int(nj),int(samples[idx])]
    print("minimum separate ballot cost",best,"lengths",lengths,"product-only cost",3*n_one)
    failure=(1-prod(certs[i][(l-1)//2] for i,l in enumerate(lengths)))/2
    print("actual sign error",failure)
    # A direct test of physical reuse is available in an instrumented shop.
    e=binom.cdf(samples//2,samples,.85)
    print("direct physical trials under the two nominated r=.7 worlds",int(samples[np.argmax(e<=target)]))


if __name__=="__main__":
    graph_checks()
    cost()
