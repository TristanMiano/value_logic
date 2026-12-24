"""Independent checks of behavior under changes of match and rival.
Run python geometry.py DEST after field.py.
"""
from itertools import combinations
from pathlib import Path
import sys
import numpy as np

import field as f


def incidence(n):
    offers = np.array(list(combinations(range(n), 2)))
    eye = np.eye(n)
    return (eye[offers[:,0]]-eye[offers[:,1]]).T


def matching(n, rng):
    """Check the necessity proof by solving for all symmetric joint laws
    whose triangle sums are invariant for every one-edge yield contest.
    Off-diagonal frequencies are free. Diagonal entries enforce marginals.
    This independent test uses all offer contests as a skew basis.
    """
    D = incidence(n)
    ne = D.shape[1]
    w = rng.dirichlet(np.ones(ne))
    js = np.array(list(combinations(range(ne),2)))
    # Q[k,i,j] = change to joint law, i.e. to diag(w) plus one symmetric exchange.
    Q = np.zeros((len(js),ne,ne))
    for k,(i,j) in enumerate(js):
        Q[k,i,j] = Q[k,j,i] = 1
        Q[k,i,i] = Q[k,j,j] = -1
    K = Q/w[None,:,None]
    U = []
    pairs = list(combinations(range(n),2))
    for i,j,k in combinations(range(n),3):
        loop = np.zeros(ne)
        loop[pairs.index((i,j))] = loop[pairs.index((j,k))] = 1
        loop[pairs.index((i,k))] = -1
        U.append(loop)
    H = []
    for i,j in pairs:
        # i always pays 3. j yields 2 with probability .7 and 4 otherwise.
        # Every other crop independent 1 or 5 equally often.
        M = np.zeros((n,n))
        M[i,j], M[j,i] = .2,-.2
        dT = K*(D.T @ M @ D)[None,:,:]
        H.append((np.array(U)@dT).reshape(len(js),-1).T)
    A = np.vstack(H)
    assert np.linalg.matrix_rank(A,tol=1.e-8) == len(js)-1
    assert np.max(abs(A@(w[js[:,0]]*w[js[:,1]]))) < 1.e-11


def verify(dest):
    rng = np.random.default_rng(140274)
    for n in range(3,7):
        matching(n,rng)
    M, I, J = f.M, f.IDX, f.NEXT
    m = M[I,J]
    L = sum(m)
    out = []
    for s in [-.5,0,.4,.6,.85,1]:
        b = f.equilibrium(s)
        r = .1
        assert max(abs(b))+r < .5
        F = lambda x,y: f.net(x,y,s)-f.net(y,y,s)
        triple = r*np.eye(3)+b
        inv = np.array([F(x,y) for x,y in zip(triple[I],triple[J])])
        assert np.max(abs(inv-(1-s)*L*r*r/9)) < 2.e-13
        for _ in range(32):
            test = rng.uniform(-.36,.36,(3,3))
            q = f.composition(test)
            price = f.prices(s,q[0])
            assert np.max(abs(price)) < .5 and abs(sum(price)-s*L)<1.e-12
            assert abs(sum(F(x,y) for x,y in zip(test[I],test[J]))
                       - (1-s)*L*np.linalg.det(q)) < 1.e-12
            own,opp = test[0]/2,test[1]/2
            own -= own.mean()
            opp -= opp.mean()
            z = s*L/3
            g = z*z/2
            assert abs(f.net(own+z,opp,s)-f.net(own,opp,s)-g)<1.e-12
            assert abs(f.net(own+z,opp+z,s)-f.net(own,opp,s)+g)<1.e-12
        out.append([s,*b,sum(b),*inv])
    dest.mkdir(exist_ok=True,parents=True)
    f.write(dest/'geometry.csv',['s','AB','BC','CA','sum','inv01','inv12','inv20'],out)
    print('Passed matching through six crops, 192 arbitrary triples and six rival triples.')


if __name__ == '__main__':
    verify(Path(sys.argv[1]))
