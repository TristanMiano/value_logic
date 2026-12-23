"""Load and price rules, checked with rational interpolation and a linear program."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb,prod
import numpy as np
from scipy.optimize import linprog
from functools import lru_cache


def weights(nodes):
    return tuple(prod(Q(j,j-i) for j in nodes if i!=j) for i in nodes)


@lru_cache(None)
def stencil(n,k):
    assert n>k>=0
    out=[]
    for nodes in combinations(range(1,n+1),k+1):
        a=weights(nodes)
        out.append((sum(map(abs,a)),nodes,a))
    return min(out)


def assign(n,k):
    A,j,w=stencil(n,k)
    z=np.zeros(n+1)
    z[list(j)]=np.array(w,float)
    return z


def masks(n):
    return (((np.arange(2**n)[:,None] & 2**np.arange(n))>0).astype(float))


def by_set(n,k,optimal=True):
    z=assign(n,k) if optimal else np.array([0.]+[float(x) for x in weights(range(1,k+2))]+[0.]*(n-k-1))
    idx=masks(n).sum(1).astype(int)
    den=np.bincount(idx)
    return z[idx]/den[idx]


def tickets(n,k):
    a=by_set(n,k)
    a[0]=-1. # the only dark case
    scale=np.maximum(a,0).sum()
    return np.maximum(a,0)/scale,np.maximum(-a,0)/scale,scale


def check():
    count=0
    err=0.
    for n in range(1,13):
        for k in range(n):
            a,j,z=stencil(n,k)
            assert sum(z)==1
            for r in range(1,k+1):
                assert sum(w*comb(i,r) for i,w in zip(j,z))==0
            if k==n-1:
                assert a==2**n-1
            if k==1:
                assert a==(Q(n+1,n-1))
            if n<=8:
                x=masks(n)
                s=x.sum(1).astype(int)
                t=np.stack([np.prod(x[:,v],axis=1) for r in range(k+1)
                            for v in combinations(range(n),r)])
                # Reconstruct every lower-order response on the full cube.
                assert np.allclose(t@by_set(n,k),t[:,0])
                u,v,L=tickets(n,k)
                assert abs(L-(float(a)+1)/2)<1.e-12
                assert np.allclose(t@u,t@v)
                # Compare with any signed formula, not just symmetric loads.
                A=t[:,1:]
                res=linprog(np.ones(2*A.shape[1]),A_eq=np.c_[A,-A],
                            b_eq=t[:,0],method='highs')
                assert res.success
                err=max(err,abs(res.fun-float(a)))
                count+=1
    assert err<1.e-8
    print(count,'unrestricted LPs, worst gap',err)
    for n,k in [(2,1),(3,2),(6,2),(8,3),(8,4),(12,3)]:
        a,j,z=stencil(n,k)
        print(n,k,j,z,'price multiplier',(a+1)/2)


if __name__=='__main__':
    check()
