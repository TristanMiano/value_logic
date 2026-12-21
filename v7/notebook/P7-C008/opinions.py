"""P7-C008. Independent checks of review, accuracy and oversight formulas."""
import sys
from itertools import product
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

from evidence import table


def proper(reports, assessments, objective=None, include_missing=False, direct=None):
    """H_i and supporting slope vectors z_i, using an independent offset per report."""
    m,d = reports.shape
    z = np.eye(m*(1+d))[m:].reshape(m,d,-1)
    h = np.eye(m*(1+d))[:m]
    le, eq, rhs = [], [], []
    for i, (p, w) in enumerate(zip(reports, assessments)):
        idx = np.arange(d) if include_missing else np.flatnonzero(p)
        for j in range(m):
            if i!=j:
                le.append(h[i]-h[j]+(reports[j]-p)@z[i])
        for t in idx[1:]:
            eq.append(z[i,t]-z[i,idx[0]])
            rhs.append(w[t]-w[idx[0]])
    c = 0*h[0] if objective is None else objective
    if direct is not None:
        for t in range(1,d):
            eq.append(h[t]-h[0]); rhs.append(direct[t]-direct[0])
    r = linprog(c, le, np.zeros(len(le)), eq, rhs, bounds=(None,None))
    if r.status==2:
        return None
    if r.status==3:
        return -np.inf
    assert r.success,r.message
    return r.fun


def edge_tests(g, dest):
    # For sharp bounds include global slope caps by imposing them at the two
    # endpoints with the two missing entries supplied. Monotonicity propagates.
    cases=[]; grid=np.array([0.,.2,.4,.6,.8,1.])
    Q=np.column_stack([1-grid,grid])
    c=np.zeros(3*len(Q)); c[0]=-1; c[len(Q)-1]=1
    for middle in product((-1.,0.,1.), repeat=4):
        d=np.array([-1.,*middle,1.])
        w=np.column_stack((0*d,d))
        # Off-support values at endpoints are used only to enforce global caps.
        lo=proper(Q,w,c,True)
        ordered=np.all(np.diff(d)>=0)
        assert ordered==(lo is not None)
        if ordered:
            hi=-proper(Q,w,-c,True)
            delta=np.diff(grid)
            assert np.isclose(lo,d[:-1]@delta) and np.isclose(hi,d[1:]@delta)
            cases.append(dict(observed=' '.join(map(str,middle)),lo=lo,hi=hi))
    table(dest,'opinion_bounds',cases)
    # Every row includes all vertices first in the following tests.
    for n in range(3,7):
        q=np.concatenate([np.eye(n), g.dirichlet(np.ones(n), size=12)])
        for rep in range(12):
            # Construct a subgradient of a polyhedral entropy, then subtract
            # vertex values and add arbitrary outcome and report interests.
            scores=g.normal(size=(10,n))
            S=scores[np.argmax(q@scores.T,1)]-scores.max(0)
            u=g.normal(size=n)
            W=u+S+g.normal(size=(len(q),1))
            c=np.zeros(len(q)*(n+1));c[:2]=[1,-1]
            lo=proper(q,W,c); hi=-proper(q,W,-c)
            assert lo==-np.inf and hi==np.inf
            for shift in (-100.,0.,100.):
                assert proper(q,W,direct=shift*np.arange(n))==0.
        w=np.zeros_like(q)
        direction=q[-1]-q[-2]
        w[-1]=-direction/direction.dot(direction)
        assert proper(q,w) is None
    print('binary grids',len(cases),'/81 ordered, 48 unbounded panels, 144 fixed vectors and four adverse panels')


def files(g, dest):
    rows=[]
    for n in range(2,10):
        largest=np.zeros(6)
        for rep in range(200):
            pi=g.dirichlet(np.ones(n)+1)
            pi2=g.dirichlet(np.ones(n)+1)
            k=g.dirichlet(np.ones(n+1),size=n)
            # Make the two classes common-report components on even trials.
            labels=(np.arange(n)%2 if rep%2==0 else np.zeros(n))
            k*=labels[:,None]==(np.arange(n+1)%2 if rep%2==0 else 0)
            k/=k.sum(1,keepdims=True)
            w=pi@k
            P=(k*pi[:,None]).T/w[:,None]
            u=g.normal(size=n)
            b=g.normal(size=n+1)
            W=u+b[:,None]
            private=np.sum(k*W.T,1)
            public=np.sum(P*W,1)
            d=private-k@public
            sol=np.linalg.lstsq(np.eye(n)-k@P,d,rcond=1.e-12)[0]
            assert np.linalg.matrix_rank(np.eye(n)-k@P,tol=1.e-11)==n-len(np.unique(labels))
            diff=sol-u
            contrast=(diff[:,None]-diff)[labels[:,None]==labels]
            var=np.sum(w*np.sum(P*(u-(P@u)[:,None])**2,1))
            # The ambiguous report, plus a fully informative row for each result.
            q=g.dirichlet(np.ones(n)*2)
            if rep%3==0 and n>=3:
                q[0]=0.;q/=q.sum()
            mass=.9/np.max(q/pi)
            keep=mass*q/pi
            channel=np.column_stack([keep,np.diag(1-keep)])
            A=g.normal(size=(n+1,n))
            U=A[1:].diagonal()
            L=(A.T*channel).sum(1)
            F=q@A[0]
            l=L-L[0]
            aligned=l+U@(pi-mass*q)+mass*F-l@pi
            hit=q>0
            rec=(aligned[hit]-(1-keep[hit])*U[hit])/keep[hit]
            # Null direction for the first population in an arbitrary full-support channel.
            h=g.dirichlet(np.ones(n+2),size=n)
            def shifts(pool):
                posterior=(pool[:,None]*h).T/(pool@h)[:,None]
                c=np.min(posterior,1)**2
                move=(pi/posterior)*c[:,None]
                return np.ptp(np.sum(h*move.T,1))
            first,second=shifts(pi),shifts(pi2)
            assert second>1.e-14
            largest=np.maximum(largest,[np.max(abs(contrast)),abs(var-(pi*u)@d),
                 np.max(abs(rec-A[0,hit])),first,abs((pi*keep).sum()-mass),
                 np.max(abs((pi*keep)/mass-q))])
        rows.append(dict(results=n,runs=200,contrast=largest[0],variance=largest[1],
            table=largest[2],first_pool=largest[3],mass=largest[4],report=largest[5]))
        assert largest.max()<1.e-9
    table(dest,'opinion_files',rows)
    print('files', max(row['table'] for row in rows))


def inspection(U, V, err, noise, width=1.e-6):
    # Private menu oracle only returns the price of changing the institution.
    def quote(c, x, y):
        return max(U[x]-c,U[y])-max(V[x]-c,V[y])+err*noise()
    sizes=len(U)
    high=100.
    L=np.array([quote(-high,x,(x+1)%sizes) for x in range(sizes)])
    best=L.argmax(); worst=L.argmin()
    if np.ptp(L)<=6*err:
        return None
    found=np.zeros(sizes)
    gaps=np.zeros(sizes)
    # Link a least-priced element to the greatest one first.
    for x in [worst]+[i for i in range(sizes) if i not in [worst,best]]:
        y=best if abs(L[x]-L[best])>=abs(L[x]-L[worst]) else worst
        if abs(L[x]-L[y])<=6*err:
            return None  # insufficient for this two-hub method
        lo,hi=-high,high
        while hi-lo>width:
            c=(lo+hi)/2
            if (quote(c,x,y)-(L[x]+L[y])/2)*(L[x]-L[y])>0:
                lo=c
            else:
                hi=c
        found[x]=found[y]+(lo+hi+L[x]-L[y])/2
        gaps[x]=found[x]-found[y]-U[x]+U[y]
    assert np.max(abs(gaps))<=3*err+width/2+1.e-10
    return np.max(abs(found-(U-U[best])))


def panels(g, dest):
    rows=[]
    for cap in [0.,.01,.06,.10]:
        maxima=[]
        none=0
        for p in product((-1,0,1),repeat=8):
            U,V=np.array(p[:4]),np.array(p[4:])
            error=inspection(U,V,cap,lambda: 1. if g.random()<.5 else -1.)
            assert (error is None)==(np.ptp(U-V)==0)
            if error is None:
                none+=1
            else:
                maxima.append(error)
        assert max(maxima)<=2*(3*cap+5.e-7)+1.e-9
        rows.append(dict(cap=cap,cases=3**8,blind=none,recovered=len(maxima),max_error=max(maxima)))
    table(dest,'opinion_inspection',rows)
    print(rows)


if __name__=='__main__':
    rng=np.random.default_rng(95153)
    work=Path(sys.argv[1])
    edge_tests(rng,work)
    files(rng,work)
    panels(rng,work)
