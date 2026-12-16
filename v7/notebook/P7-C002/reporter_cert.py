"""What prices are left open by the rated examples? Exact row span and penalty path."""
from itertools import combinations
from pathlib import Path
import sys
import numpy as np
import sympy as sp
from reporters import BOOK, Y, PRIVATE, data, weights
from school import save


def ridge():
    for access in ("surgery","external","readout","ordinary"):
        x = data(access)
        # Gross model with an intercept. Penalize every coefficient.
        a = np.c_[x,np.ones(len(Y))]
        record = a[:,1:]
        for lam in (.1,.02,.005,.001,.0001,.00001):
            for c in (0.,.5,1.,2.5,5.,10.,None):
                q = .5 if c is None else min(.5,lam*c)
                p = weights(1-q)
                def solve(matrix):
                    return np.linalg.solve(matrix.T@(p[:,None]*matrix)+lam*np.eye(matrix.shape[1]),
                                           matrix.T@(p*Y))
                w = .30*solve(a)
                h = solve(record)
                residual = p@((Y-record@h)**2)+lam*(h@h)
                assert np.max(abs(w[1:]-.30*h*lam/(residual+lam)))<1e-10
                delta = (a[12]-a[14])@w
                assert abs(delta-(a[2]-a[4])@w)<1e-12
                yield dict(access=access,lam=lam,q=q,relative="fixed" if c is None else c,
                           price=delta,weight=w[0],residual=residual)


def catalog():
    attrs = dict(shared=sp.ones(5,1),independent=sp.eye(5),
                 opposed=sp.Matrix([[1,j] for j in (0,1,-1,0,0)]),
                 paid=sp.Matrix([[1,int(i in (2,3))] for i in range(5)]),
                 routine=sp.Matrix([[1,int(i==4)] for i in range(5)]),
                 routed=sp.Matrix([[1,int(i==4),int(i in (2,3))] for i in range(5)]),
                 surgical=sp.ones(5,1).row_join(sp.Matrix(BOOK)))
    s = list(map(int,PRIVATE))
    t,e = 1,2
    for name,X in attrs.items():
        # Non-orthogonal representations are immaterial for exact identification.
        def row(i,z):
            return sp.eye(5)[i,:].row_join(z*X[i,:])
        observed = sp.Matrix.vstack(*(row(i,s[i]) for i in range(5)))
        for length in range(6):
            for audit in combinations(range(5),length):
                Z = sp.Matrix.vstack(observed,*(row(i,-s[i]) for i in audit))
                def fixed(L):
                    return Z.rank()==Z.col_join(L).rank()
                # Also check the direct formula for the T/E price under a lottery.
                check = []
                V = X.extract(audit,list(range(X.cols)))
                for k in range(3):
                    p = sp.Rational(k,2)
                    L = (1-p)*(row(t,-1)-row(e,-1))+p*(row(t,1)-row(e,1))
                    check.append(int(fixed(L)))
                    w = (1-p)*X[t,:]+p*X[e,:]
                    assert check[-1] == int(V.rank()==V.col_join(w).rank())
                yield dict(model=name,rank=X.rank(),cost=length,
                           audit="".join("NTEBC"[i] for i in audit) or "none",
                           failure=check[0],equal_chances=check[1],success=check[2],
                           both=check[0]*check[2],all_types=int(V.rank()==X.rank()))


if __name__=="__main__":
    out = Path(sys.argv[1])
    save(out/"reporter_ridge.csv",ridge())
    save(out/"reporter_span.csv",catalog())
