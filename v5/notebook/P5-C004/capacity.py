"""Numerical and enumeration checks for T200–202. Proofs are analytic."""
from itertools import product, combinations
from math import comb, pi, sqrt
import numpy as np


def levels():
    n = 0
    for c in [0, 1, 2]:
        # A 4 x 4 upper block, two adversarial directions below.
        # The untouched top block is diagonal on K. Include equality cases.
        a = np.array([1., 4., 5., 6.])
        b = np.eye(4, 2)[:, :c]
        cross = b @ np.eye(2)[:c]*.65
        L = np.diag([2.,4.])
        for gap in [0.,1.,2.]:
            G = np.block([[np.diag(a), cross],[cross.T,L]])
            assert np.linalg.eigvalsh(G)[0] > 0
            k = c+np.sum(a[c:] <= 4+gap)
            # Gram construction is equivalent to k active heads.
            P = np.eye(4)[:,:k]
            t = 30.
            W = np.vstack([sqrt(t)*P,-cross.T@P/sqrt(t)])
            H = G+W@W.T
            assert np.linalg.norm(H[:4,4:]) < 1e-12
            assert np.linalg.eigvalsh(H[:4,:4])[0] > np.linalg.eigvalsh(H[4:,4:])[-1]+gap
            D = np.c_[np.linalg.cholesky(G),-np.linalg.cholesky(G)]/sqrt(2)
            targets = D[None] + W.T[:,:,None]*sqrt(k/D.shape[1])
            assert np.allclose((targets@targets.transpose(0,2,1)).mean(0),H)
            n += 1
    # One-dimensional diagonal fact, test both sides of the strict threshold.
    for x in np.geomspace(.1,10,100):
        H = np.array([[2+x,0.],[0.,2+4/x]])
        B = H-2*np.ones((2,2))
        assert abs(np.linalg.det(B))<1e-12
        assert (x>2)==(H[0,0]>H[1,1]) and np.trace(B)>=4
    print("Gram cases",n,"and 100 one-fact checks")


def choose():
    rng = np.random.default_rng(4159)
    p = 5
    d = rng.normal(size=(11,p))
    w = rng.dirichlet(np.ones(len(d)))
    v = d / np.linalg.norm(d,axis=1,keepdims=True)
    mu = w*np.linalg.norm(d,axis=1)
    Z = rng.normal(size=(120000,p))
    for r in range(1,p+1):
        policy = np.where(Z[:,:r]@d[:,:r].T>0, 1., -1.)
        slope = sqrt(pi/2)*policy.T@Z/len(Z)
        pred = np.linalg.norm(d[:,:r],axis=1)@w
        actual = (d*slope).sum(1)@w
        err = ((slope-v)**2).sum(1)@mu
        assert abs(pred-actual)<.018
        assert abs(err-2*(mu.sum()-actual))<.03
        # Independently check Gaussian linear objectives by factorization.
        if r==1:
            raw = np.array(list(product((-1.,1.),repeat=len(d))))
            u = raw@(d*w[:,None])
            optimum = np.max(np.linalg.norm(u,axis=1))
            unit = u[np.argmax(np.linalg.norm(u,axis=1))]/optimum
            assert np.isclose(np.abs(d@unit)@w,optimum)
        print("projection",r,round(pred,5),round(actual,5),"decoded SSE",round(err,5))


def late():
    for n in range(2,13):
        strings = list(product((0,1), repeat=n))
        counts = np.array([sum(a!=b for a,b in zip(s,s[1:])) for s in strings])
        for r in range(1,n+1):
            assert (counts < r).sum()==2*sum(comb(n-1,j) for j in range(r))
        if n<=9:
            # Integer coefficients realising the sign patterns.
            for m in range(n):
                for c in combinations(range(n-1),m):
                    a = np.array([(-1)**m])
                    for j in c:
                        a = np.convolve(a,[-2*j-1,2])
                    out = np.polynomial.polynomial.polyval(np.arange(n),a)
                    assert out[0]>0 and tuple(np.flatnonzero(np.diff(np.sign(out))))==c
    print("sign strings and integer realization passed")


if __name__ == '__main__':
    levels()
    choose()
    late()
