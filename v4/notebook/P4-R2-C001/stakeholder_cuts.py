"""Which portfolios of ordinary uses reveal the physical rate of a private test?"""
from fractions import Fraction as F
from itertools import permutations

import numpy as np
from scipy.optimize import linprog


def gap(left,right):
    l,r=len(left),len(right)
    diffs=np.column_stack((left.T,-right.T))
    a=np.vstack((diffs,-diffs))
    a=np.column_stack((a,-np.ones(len(a))))
    eq=[([1]*l+[0]*r+[0]),([0]*l+[1]*r+[0])]
    res=linprog([0]*(l+r)+[1],A_ub=a,b_ub=[0]*len(a),A_eq=eq,b_eq=[1,1],bounds=(0,None))
    assert res.success
    return res.x[-1]


def monotone(v):
    res=linprog([0]*v.shape[1],A_ub=-np.diff(v,axis=0),b_ub=[-1]*(len(v)-1),
                bounds=(None,None))
    return res.success


def study_geometry():
    vs=[(0,0),(1,0),(1,1),(0,1)]
    counts={}
    for order in permutations(vs):
        x=np.array(order)
        test=(min(gap(x[:k],x[k:]) for k in range(1,4))>1e-8,monotone(x))
        counts[test]=counts.get(test,0)+1
    print("24 different physical orderings (cut condition, common strict ranking):",counts)
    v=np.array(vs)
    print("square boundary margins",[gap(v[:k],v[k:]) for k in range(1,4)])
    u=[F(1,10)+F(4*i,15) for i in range(4)]
    w=[F(x,8) for x in (1,3,3,1)]
    bow=[(0,0),(1,1),(0,1),(1,0)]
    m=sum(t*q for t,q in zip(w,u))
    assert all(sum(t*(q-m)*v[j] for t,q,v in zip(w,u,bow))==0 for j in range(2))


def simulate(values,shares,draws,fee=.001):
    hidden,cohort_draws,trades=draws
    n=len(hidden)
    w=np.tile(np.array([1,3,3,1])/8,(n,1))
    u=np.linspace(.1,.9,4)
    types=np.searchsorted(np.cumsum(shares),cohort_draws)
    read=0.
    sums=[]
    for i,cohort in enumerate(types):
        m=w@u
        v=values[cohort]
        p=(w*v).sum(axis=1)
        cov=(w*v*(u-m[:,None])).sum(axis=1)
        var=cov**2/(m*(1-m))
        b=np.minimum(1,var/(2*fee))
        read+=np.mean(b)
        predictive=p[:,None]+(b*cov/(m*(1-m)))[:,None]*(u-m[:,None])
        obs=trades[i]<predictive[np.arange(n),hidden]
        w*=np.where(obs[:,None],predictive,1-predictive)
        w/=w.sum(axis=1,keepdims=True)
        if i+1 in (256,2048,8192):
            parity=w[:,1]+w[:,3]
            accuracy=np.mean(np.where(abs(parity-.5)<1e-9,.5,(parity>.5)==(hidden%2)))
            sums.append((i+1,round(float(accuracy),4),round(float(np.mean(w[np.arange(n),hidden])),4)))
    return round(float(read),1),sums


def disclosures():
    # Exposure of a rare tag in a neutral background; the conditional trade
    # laws for an informed owner have mean .65 or .35 in the two worlds.
    horizons=[100,10000,1000000]
    for power in (.75,):
        t=np.arange(1,horizons[-1]+1)
        g=(1+t)**(-power)
        for label,f in (("unmarked",None),("fixed .1",np.full_like(g,.1)),
                        ("t^-.4",(1+t)**(-.4)),("t^-.6",(1+t)**(-.6)),("clean",0*g)):
            score=np.zeros_like(g)
            if f is None:
                cells=[(g,1-g)]
            else:
                cells=[(.9*g,(1-g)*f),(.1*g,(1-g)*(1-f))]
            for active,neutral in cells:
                a=.65*active+.5*neutral
                b=.35*active+.5*neutral
                score+=(a-b)*np.log(a/b)
            print("two-world KL",label,[round(float(score[:h].sum()),3) for h in horizons])


if __name__=="__main__":
    study_geometry()
    rng=np.random.default_rng(87365)
    worlds=rng.choice(4,size=384,p=np.array([1,3,3,1])/8)
    draws=(worlds,rng.random((8192,len(worlds))),rng.random((8192,len(worlds))))
    square=np.array([[0,1,1,0],[0,0,1,1]])
    bow=np.array([[0,1,0,1],[0,1,1,0]])
    for title,v,shares in [("crossed",bow,[.5,.5]),("boundary",square,[.5,.5]),
                           ("1% new user",np.vstack((bow,square[1])),[.495,.495,.01]),
                           ("one monotone owner",np.array([np.linspace(.1,.9,4)]),[1])]:
        print(title,"purchases and (date, parity accuracy, probability on true rate)",
              simulate(v,shares,draws))
    disclosures()
