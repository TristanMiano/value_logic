"""Numerical edge, equality and rank checks for Results 52--54."""
import numpy as np
from itertools import combinations

def check():
    rng=np.random.default_rng(9413)
    n=0
    for r in range(2,9):
        for trial in range(30):
            T=float(rng.choice([.25,1.,r,100.*r]))
            q=float(rng.choice([1.,1.5,5.,100.,10000.]))
            lo=T/(1+(r-1)*q)
            vals=np.r_[lo,np.full(r-1,q*lo)]
            z=vals/(1+vals)
            a,b=z[0],z[-1]
            v=np.r_[np.sqrt(b/(a+b)),np.sqrt(a/(a+b)),np.zeros(r-2)]
            p=v*z
            k=q*(1+(r-1)*q+T)/(1+(r-1)*q+q*T)
            assert abs((v@p)/np.linalg.norm(p)-2*np.sqrt(k)/(1+k))<1.e-11
            A=rng.normal(size=(r,r))
            U,_=np.linalg.qr(A)
            recode=np.diag(np.sqrt(vals))@U
            beta=np.linalg.solve(recode@recode.T+np.trace(recode@recode.T)/T*np.eye(r),
                                 recode@(U.T@v))
            assert np.linalg.norm(recode.T@beta-U.T@p)<1.e-9
            h=rng.normal(size=(2*r,r))
            if trial%2==0:
                h[:,-1]=h[:,0]*.4+h[:,1]*.2 if r>2 else h[:,0]*.8
            h-=h.mean(0)
            d=rng.normal(size=(r,))
            g=h.T@rng.normal(size=len(h))
            C=h.T@h
            u=rng.uniform(.1,6.,r)**2
            L=(u@C.diagonal())/(T*u)
            assert abs(C.diagonal()@(1/L)-T)<1.e-9
            expected=d@np.linalg.solve(C+np.diag(L),g)
            sx=0.
            mass=0.
            for j in range(r+1):
                for s in combinations(range(r),j):
                    ids=np.array(s,dtype=int)
                    B=C[np.ix_(ids,ids)]
                    if j>0 and np.linalg.matrix_rank(B)<j:
                        continue
                    w=np.linalg.det(B)*np.prod(np.delete(L,ids))
                    mass+=w
                    if j:
                        sx+=w*d[ids]@np.linalg.solve(B,g[ids])
            assert abs(expected-sx/mass)<1.e-8
            n+=1
    print(n,"sharp angular bounds, re-encodings and subset expansions checked")

if __name__=="__main__":
    check()
