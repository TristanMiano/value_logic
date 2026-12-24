"""Independent small enumerations for P7-C014. python verify.py"""
from itertools import product, combinations
from collections import Counter

import numpy as np
from scipy.sparse import csr_matrix

from trial import classes, reverse_edges, residual, challenges


def partitions(x,n):
    if len(x)==n:
        yield np.array(x)
    else:
        for c in range(max(x)+2):
            yield from partitions(x+[c],n)


def direct(P,Q):
    n = len(P)
    i,j = np.where(~np.eye(n,dtype=bool))
    def bids(x):
        sale = (x[:,None]==x[None,:]).astype(int)
        return sale[:,i]-sale[:,j]
    a,b = bids(P),bids(Q)
    d = np.abs(a[:,None]-b[None,:]).mean(axis=2)/2
    # Count frequencies of complete records, with equal weights for the hypotheses.
    same = Counter()
    different = Counter()
    for x,y in product(range(n),repeat=2):
        record = tuple(a[x]),tuple(b[y])
        if x==y:
            same[record]+=n-1
        else:
            different[record]+=1
    best = sum((same|different).values())/(2*n*(n-1))
    return d.diagonal().mean(),d[~np.eye(n,dtype=bool)].mean(),best


def exhaustive(n):
    tests = neg = 0
    for P,Q in product(partitions([0],n),repeat=2):
        a,b,h = direct(P,Q)
        np.testing.assert_allclose(classes(P,Q)[2:5],[a,b,h],rtol=0.,atol=1.e-12)
        neg+=int(b<a-1.e-12)
        tests+=1
    print(n, 'partition pairs', tests, 'negative',neg)


def brute(n):
    i,j = map(np.asarray,zip(*combinations(range(n),2)))
    bits = np.array(list(product([0,1],repeat=n)))
    cut = (bits[:,i]!=bits[:,j]).astype(int)
    tests = 0
    for code in product([0,1],repeat=len(i)):
        mat = np.zeros((n,n),np.int32)
        mat[i,j] = code
        graph = csr_matrix(mat+mat.T)
        r = reverse_edges(graph)
        size = cut@np.array(code)
        for k,(a,b) in enumerate(zip(i,j)):
            ans = min(size[cut[:,k]==1])
            flow,_ = residual(graph.indptr,graph.indices,r,a,b,5)
            assert flow==ans
            tests+=1
    print(n,'graph and pair trials',tests)


def example(n):
    m = n//6
    P = np.r_[np.zeros(3*m,int),np.arange(1,3*m+1)]
    Q = np.r_[np.arange(1,2*m+1),np.zeros(3*m,int),np.arange(2*m+1,3*m+1)]
    print(n, 'sign example', classes(P,Q)[2:5])


if __name__=='__main__':
    exhaustive(5)
    brute(5)
    example(600)
