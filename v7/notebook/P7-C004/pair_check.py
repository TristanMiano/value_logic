"""Finite checks from raw choice bills. Codex (GPT-6)."""
from itertools import permutations,product,combinations
from math import comb
import numpy as np


def contrast(n):
    rng = np.random.default_rng([230,n])
    a,b,c = rng.normal(size=(3,n))
    rank = np.array(list(permutations(range(n))))
    norm = (2*rank-n+1)/(n-1)
    z = np.array(list(product([-1.,1.],repeat=n)))
    i,j = np.array(list(combinations(range(n),2))).T
    step = .72
    E = np.zeros((len(rank),len(i)))
    R = np.empty_like(E)
    T = np.zeros(n)
    w = np.zeros(len(rank))
    for k,r in enumerate(rank):
        p,q = np.where(r[i]>r[j],i,j),np.where(r[i]>r[j],j,i)
        W = .5*(a[p]+b[p]+a[q]-b[q])
        E[k] = W
        R[k] = W*W+(c[i]+c[j])**2
        # Challenge the random instrument with different noise by orientation.
        noise = c[p]+c[q]*.2+1.
        out = W+step*(z[:,p]-z[:,q])*.5
        T += norm[k]*(z.T@(out**2+noise**2).mean(1))/len(z)
        w[k] = out.mean()
    for k in range(n-1):
        vote = rank[:,k]>rank[:,k+1]
        # Swap labels k and k+1 only where adjacent in the displayed order.
        h = np.where(vote & (rank[:,k]-rank[:,k+1]==1))[0]
        rev = rank[h].copy()
        rev[:,[k,k+1]] = rev[:,[k+1,k]]
        index = {tuple(v):i for i,v in enumerate(rank)}
        g = np.array([index[tuple(v)] for v in rev])
        np.testing.assert_allclose((E[h]-E[g]).sum(1),b[k]-b[k+1])
        np.testing.assert_allclose((R[h]-R[g]).sum(1),(a[k]+a[k+1])*(b[k]-b[k+1]))
    T /= len(rank)
    v = (n+1)/(3*(n-1))
    np.testing.assert_allclose(w.mean(),a.mean(),atol=1.e-10)
    np.testing.assert_allclose(w@norm/len(rank)*(n-1)/v,b-b.mean(),atol=1.e-10)
    if n>2:
        np.testing.assert_allclose(T*n*(n-1)/step/v/(n-2)-(T.mean()*n*(n-1)/step/v/(n-2)),
                                   a-a.mean(),atol=1.e-10)
    # Brute-force the first-moment dimension with more choices.
    for m in range(2,n+1):
        H = np.zeros((len(rank),2*n))
        t = np.arange(len(rank))
        for row in combinations(range(n),m):
            selected = rank[:,row]
            high = np.array(row)[selected.argmax(1)]
            low = np.array(row)[selected.argmin(1)]
            for ids,sign in ((high,1),(low,-1)):
                H[t,ids] += .5/comb(n,m)
                H[t,n+ids] += sign*.5/comb(n,m)
        assert np.linalg.matrix_rank(H)==(n if m==2 else 2*n-1)
    if n%2==0:
        # Two different centered common lists, identical distributions for
        # all permutations even though their individual priorities reverse.
        B = np.repeat([-1.,1.],n//2)
        first = (rank[:,i]>rank[:,j])*2-1
        public = B[i]+B[j]
        bonus = first*(B[i]-B[j])
        np.testing.assert_array_equal(np.sort(public+bonus),np.sort(-public+bonus))


def levels(n):
    i,j = np.array(list(combinations(range(n),2))).T
    seen = 0
    for b in map(np.array,product(range(3),repeat=n)):
        graph = b[i]!=b[j]
        matrix = np.eye(n)[i[graph]]+np.eye(n)[j[graph]]
        rank = np.linalg.matrix_rank(np.vstack([matrix,np.ones(n)]))
        _,v = np.unique(b,return_counts=True)
        expected = 1 if len(v)==1 else n-int(len(v)==2 and v[0]==v[1])
        assert rank==expected
        seen += 1
    return seen


if __name__=='__main__':
    for n in range(2,7):
        contrast(n)
        print('all orders, sizes, tags and',levels(n),'patterns verified at',n)
