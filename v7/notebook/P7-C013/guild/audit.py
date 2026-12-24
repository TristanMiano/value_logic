"""Numerical cross-checks independent of grades.py and the sampling panels.
The binding LP discretizes only the tested price band. Other terms are exact.
"""
import itertools
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from scipy.optimize import brentq

F=1.6
X=np.array([[0.,0.],[.48,.48],[1.08,.48],[.48,1.08]])
W=np.array([1,5,5,5])/16
lo,hi=.15,.25
C=[]
for rules in itertools.product(range(3),repeat=4):
    c=tuple(sorted({tuple(i for i in range(4) if rules[i]==j)
                    for j in rules}))
    if c not in C:C.append(c)
assert len(C)==14
ACTIONS=np.array(list(itertools.product((0,1),repeat=2)))

def rational(v,a,b):
    # Integrated optimized earnings for two buyers, unnormalized by interval
    return (np.maximum(v-a,0)**2-np.maximum(v-b,0)**2)/(2*F)

def verify(n):
    # Variables are contract shares and, in the band, joint response masses
    # on the grade for empty. For all other choices there is no reason to
    # lose income given that contract.
    arms=len(C)
    width=arms+arms*n*4
    cost=np.zeros((2,width))
    objective=np.zeros(width)
    separate=W@rational(X,0,F)
    row=[];col=[];val=[]
    fixed=[]
    price=lo+(hi-lo)*(np.arange(n)+.5)/n
    for j,part in enumerate(C):
        everyone=np.zeros(2)
        income=np.zeros(2)
        for group in part:
            p=W[list(group)]
            m=p.sum()
            v=p@X[list(group)]/m
            everyone+=m*rational(v,0,F)
            if 0 not in group:
                income+=m*rational(v,0,F)
                continue
            vote=float(np.clip((min(v)-lo)/(hi-lo),0,1))
            income+=m*(rational(v,0,lo)+rational(v,hi,F))
            for t,u in enumerate(price):
                start=arms+4*(j*n+t)
                objective[start+3]=1/n
                cost[:,start:start+4]=-m*(v[:,None]-u)*ACTIONS.T*(hi-lo)/(n*F)
                row.extend([j*n+t]*5)
                col.extend([j,start,start+1,start+2,start+3])
                val.extend([-1,1,1,1,1])
        cost[:,j]=separate-income
        fixed.append([vote,*(separate-everyone)])
    row.extend([arms*n]*arms)
    col.extend(range(arms));val.extend([1]*arms)
    eq=coo_matrix((val,(row,col)),shape=(arms*n+1,width)).tocsr()
    opts={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9}
    r=linprog(objective,A_ub=cost,b_ub=[.005]*2,A_eq=eq,b_eq=np.r_[np.zeros(arms*n),1],
              method='highs',options=opts)
    mat=np.array(fixed)
    f=linprog(mat[:,0],A_ub=mat[:,1:].T,b_ub=[.005]*2,
              A_eq=np.ones((1,arms)),b_eq=[1],method='highs')
    assert r.success and f.success
    return r.fun,f.fun

def check_notice():
    # Every pattern of prices, including indifference at both thresholds,
    # every day, every possible selected sponsor. For m=2,...,7.
    for m in range(2,8):
        subset=list(itertools.product([.15,.48,.80,1.08,1.42],repeat=m))
        quotes=np.array(subset)
        low=quotes<.48
        for sponsor in range(m+1):
            match=(~low.any(1) if sponsor==0 else low[:,sponsor-1])
            u=quotes[match]
            for day in range(-1,m+1):
                answer=0 if day<0 else sponsor if day==0 else day
                act=(answer!=0)&((u<.48)|((answer==np.arange(1,m+1))&(u<1.08)))
                value=np.where(day<0,0,np.where(day==np.arange(1,m+1),1.08,.48))
                assert np.array_equal(act,value>u)

def spread(e):
    # Compute the full Pareto support by linear optimization at each e.
    v=X.copy()
    v[[1,3],0]+=e
    outside=W@rational(v,0,F)
    risk=[]
    for part in C:
        x=outside.copy()
        for g in part:
            w=W[list(g)]
            x-=w.sum()*rational(w@v[list(g)]/w.sum(),0,F)
        risk.append(x)
    risks=np.array(risk)
    c=np.r_[np.zeros(len(C)),1.]
    r=linprog(c,A_ub=np.c_[risks.T,-np.ones(2)],b_ub=np.zeros(2),
              A_eq=(1-c)[None],b_eq=[1],method='highs')
    assert r.success
    return r.fun,risks.mean(1).min()

if __name__=='__main__':
    for n in (8,32,128,512):
        c,f=verify(n)
        print(n,c,f)
        assert abs(c-(5-np.sqrt(263/15))/2)<1/n**2+1.e-8
        assert abs(f-97/129)<1.e-9
    check_notice()
    for i in (0,1):
        f=lambda z:spread(z)[i]-.005
        print('balanced',bool(i),[brentq(f,a,b) for a,b in [(0,.145),(.145,.60)]])
