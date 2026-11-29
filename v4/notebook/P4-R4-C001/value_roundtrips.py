"""Which complete route measurements identify stability in the original unit of value?"""
from fractions import Fraction as Q
from itertools import permutations, combinations
from math import log

import numpy as np
import sympy as sp


def cycles(n,edges):
    found=[]
    for size in range(1,n+1):
        for route in permutations(range(n),size):
            if route[0]!=min(route):
                continue
            used=list(zip(route,route[1:]+route[:1]))
            if all(e in edges for e in used):
                found.append([int(e in used) for e in edges])
    return found


def independent(rows,order):
    take=[]
    for k in order:
        if sp.Matrix([rows[i] for i in take+[k]]).rank()>len(take):
            take.append(k)
    return take


def radius(n,edges,coeff):
    m=np.zeros((n,n))
    for (i,j),val in zip(edges,coeff):
        m[i,j]=val
    return max(abs(np.linalg.eigvals(m)))


def main():
    rng=np.random.default_rng(66296)
    failures=0
    for n in (2,3,4):
        for _ in range(8):
            edges=[(i,j) for i in range(n) for j in range(n) if j==(i+1)%n or rng.uniform()<.35]
            rows=cycles(n,edges)
            fees=rng.integers(1,22,size=len(rows))
            chosen=independent(rows,np.argsort(fees))
            assert len(chosen)==len(edges)-n+1
            if len(rows)<=10:
                costs=[sum(fees[i] for i in subset) for subset in combinations(range(len(rows)),len(chosen))
                       if sp.Matrix([rows[i] for i in subset]).rank()==len(chosen)]
                assert min(costs)==sum(fees[i] for i in chosen)
            coeff=np.exp(rng.normal(-1,.6,len(edges)))
            a=np.array([rows[i] for i in chosen])
            x=np.linalg.lstsq(a,a@np.log(coeff),rcond=None)[0]
            assert abs(radius(n,edges,np.exp(x))-radius(n,edges,coeff))<1e-9
            for j in range(len(chosen)):
                kept=np.delete(a,j,axis=0)
                vectors=sp.Matrix(len(kept),len(edges),kept.flatten().tolist()).nullspace()
                direction=next(np.array(v,dtype=float).reshape(-1) for v in vectors if float(a[j]@np.array(v).reshape(-1))!=0)
                sign=a[j]@direction
                t=(log(2)-sum(a[j])*log(.08))/sign
                alternative=.08*np.exp(t*direction)
                assert np.max(np.abs(kept@(t*direction)),initial=0)<1e-10
                assert radius(n,edges,np.full(len(edges),.08))<1<radius(n,edges,alternative)
                failures+=1
    print("24 strongly connected supports; each omitted basis row obscured stability:",failures)
    a,d=Q(1,5),Q(3,10)
    margin=Q(19,20)
    for cross in (Q(8,25),Q(18,25)):
        q=max(0,1-margin*(margin-d)/(a*(margin-d)+cross))
        print("cross-return, stable at zero intervention, least fraction for margin .95",
              cross,cross<(1-a)*(1-d),q,float(q))


if __name__ == "__main__":
    main()
