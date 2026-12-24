"""Exact constructive checks for how many populations suffice.
Run python -B number.py DEST. P7-C014, Codex (GPT-6).
"""
from itertools import combinations
from pathlib import Path
import random
import sys

from sympy import Matrix, Rational as R, eye, zeros, ones

from field import write


def eq(A,h,d,t):
    return (eye(A.rows)-t*A).inv()*(d+t*h)


def estimate(X,T,W):
    # Find the point in the measured affine hull satisfying the chord equations.
    B = Matrix.hstack(*[x-X[0] for x in X[1:]])
    _, pivots = B.rref()
    if not pivots:
        return X[0]
    U = B[:,list(pivots)]
    rhs = []
    for i in pivots:
        t = T[i+1]
        direction = X[i+1]-X[0]
        extrapolated = (t*X[0]-T[0]*X[i+1])/(t-T[0])
        rhs.append((direction.T*W*(extrapolated-X[0]))[0])
    return X[0]+U*(U.T*W*U).inv()*Matrix(rhs)


def physically_possible(M):
    """Independent uniform choices of one ordered yield block per crop pair.
    Higher numbered blocks beat every lower block, which cancels across draws.
    Sum the same-block marginals explicitly.
    """
    n = M.rows
    edges = list(combinations(range(n),2))
    m = len(edges)
    compare = Matrix(5,5,lambda i,j: R(1,2) if i>j else R(-1,2) if i<j else 0)
    out = zeros(n)
    for i,j in edges:
        p = R(1,2)+m*m*M[i,j]
        assert 0<p<1
        rows = [[R(1,2),0,0,0,R(1,2)] for _ in range(n)]
        rows[i] = [0,0,1,0,0]
        rows[j] = [0,p,0,1-p,0]
        B = Matrix(rows)
        out += B*compare*B.T/(m*m)
    assert out == M


def incidence(n):
    edges = list(combinations(range(n),2))
    D = Matrix.hstack(*(eye(n)[:,i]-eye(n)[:,j] for i,j in edges))
    O = Matrix.hstack(*((eye(n)[:,i]+eye(n)[:,j])/2 for i,j in edges))
    return D,O


def make(n):
    D,O = incidence(n)
    m = D.cols
    rng = random.Random(140278+n)
    H = Matrix(n,n,lambda i,j: rng.randint(-32,32))
    M = (H-H.T)/(512*m*m)
    w = Matrix(n,1,lambda i,j:R(rng.randint(-6,6),512))
    return D,O,M,w


def test(n):
    D,O,M,w = make(n)
    m = D.cols
    W = eye(m)/m
    h = D.T*(w+M*ones(n,1)/n)
    A = D.T*M*D/m
    d = zeros(m,1)
    T = [R(n-i,n) for i in range(n)]
    X = [eq(A,h,d,t) for t in T]
    assert max(abs(z) for x in X for z in x)<R(1,4)
    assert estimate(X,T,W)==d
    all_chords = Matrix.hstack(*[x-X[0] for x in X[1:]])
    assert all_chords.rank() == n-1
    # Construct different competitive systems fitting all but the final observation.
    U = all_chords[:,:-1]
    # delta lies in the gradient space and perpendicular to U.
    normal = (U.T*D.T[:,:-1]).nullspace()[0]
    delta = D.T[:,:-1]*normal
    rhs = Matrix([1/T[0]-1/t for t in T[1:-1]])
    v = U*(U.T*U).inv()*rhs
    A1 = delta*v.T-v*delta.T
    h1 = -delta/T[0]-A1*X[0]
    M1 = m*D*A1*D.T/(n*n)
    assert D.T*M1*D/m == A1
    w1 = D*h1/n-M1*ones(n,1)/n
    scale = max([1]+[abs(z) for y in (M1,delta,h1,w1) for z in y])
    delta0 = 1/(scale*32*m*m)
    physically_possible(M)
    for e in (delta0,-delta0):
        M2,w2 = M+e*M1,w+e*w1
        A2 = D.T*M2*D/m
        d2 = e*delta
        u2 = D*d2/n
        h2 = D.T*(w2+M2*ones(n,1)/n)
        physically_possible(M2)
        assert d2 == D.T*u2 and d2.norm() != 0
        assert h2 == h+e*h1
        Y = [eq(A2,h2,d2,t) for t in T]
        assert max(abs(z) for x in Y for z in x)<R(1,4)
        assert X[:-1]==Y[:-1] and X[-1]!=Y[-1]
        assert estimate(Y,T,W) == d2
    return ['independent',n,m,n,n-1,'yes']


def general(n):
    D,O,M,w = make(n)
    m = D.cols
    rng = random.Random(141278+n)
    C = Matrix(m,m,lambda i,j:rng.randint(1,20))
    S = C+C.T
    S /= sum(S)
    W = zeros(m)
    for i in range(m):
        W[i,i]=sum(S[i,:])
    K = W.inv()*S
    assert K*ones(m,1)==ones(m,1)
    A = K.multiply_elementwise(D.T*M*D)
    d = D.T*Matrix([R(i*i,156) for i in range(n)])
    h = D.T*w+K.multiply_elementwise(D.T*M*O)*ones(m,1)
    assert W*A+A.T*W==zeros(m)
    T = [R(m+1-i,m+1) for i in range(m+1)]
    X = [eq(A,h,d,t) for t in T]
    assert max(abs(z) for x in X for z in x)<R(1,4)
    assert estimate(X,T,W)==d
    return ['arbitrary',n,m,len(T),Matrix.hstack(*[x-X[0] for x in X[1:]]).rank(),'untested']


if __name__ == '__main__':
    rows = [test(n) for n in range(3,7)] + [general(n) for n in (3,4,5)]
    dest = Path(sys.argv[1])
    dest.mkdir(parents=True,exist_ok=True)
    write(dest/'exact.csv',['matching','crops','offers','observations','affine_rank',
                            'opposite_with_one_fewer'],rows)
    print(rows)
