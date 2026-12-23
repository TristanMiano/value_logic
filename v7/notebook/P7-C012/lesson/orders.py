"""Tiny independent check of the task-inference formula from overlap prices."""
from itertools import combinations,product
from math import comb
import numpy as np


def check(n):
    streams=np.array(list(product((-1,1),repeat=n)))
    masks=np.array(list(product((False,True),repeat=n)))
    jobs=np.random.default_rng(13+n).integers(-1,2,size=(len(streams),6))
    # Two decisions whose distinction depends on the entire parity.
    jobs[:,0]=streams.prod(-1)
    jobs[:,1]=-jobs[:,0]
    # Direct orthonormal expansion of the response by interactions.
    features=np.array([streams[:,mask].prod(1) for mask in masks])
    effects=(features@jobs)/len(streams)
    rates=[]
    # Average over all fixed shared sets of each size, and every pair of
    # streams agreeing on those coordinates. Other coordinates are iid.
    for k in range(n+1):
        val=np.zeros((6,6))
        for shared in combinations(range(n),k):
            same=np.all(streams[:,None,shared]==streams[None,:,shared],axis=-1)
            val+=jobs.T@same.astype(float)@jobs/(2*same.sum()*comb(n,k))
        rates.append(val)
        gap=val[0,0]+val[1,1]-2*val[0,1]
        assert np.isclose(gap,2. if k==n else 0.)
    rates=np.stack(rates)
    parts=[]
    for r in range(n+1):
        desired=effects[masks.sum(-1)==r]
        expected=desired.T@desired/2
        inferred=comb(n,r)*sum((-1)**(r-j)*comb(r,j)*rates[j] for j in range(r+1))
        np.testing.assert_allclose(inferred,expected,atol=1e-12)
        parts.append(inferred)
    residual=np.diag(sum(parts[2:]))
    for k in range(1,n):
        q=k/n
        diff=np.diag((1-q)*rates[0]+q*rates[-1]-rates[k])
        assert np.min(residual-diff/q)>-1e-12
        assert np.min(diff*(n-1)/(n*q*(1-q))-residual)>-1e-12


if __name__=='__main__':
    for n in range(2,8):
        check(n)
    print('PASS order recovery, strict final split and three-price bounds for n=2 through 7')
