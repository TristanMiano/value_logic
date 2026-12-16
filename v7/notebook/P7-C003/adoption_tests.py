"""Correlated cash trials and dynamic ratification. Codex (GPT-6)."""
from pathlib import Path
from itertools import product
import numpy as np
import sys

from adopt import (N, R, AGES, LEVELS, norms, unit, utility, proposals, best)
from measure import table,contrasts

states=np.array(list(product([-1.,1.],repeat=4)))
features=np.array([states[:,3],states[:,0]*states[:,1],states.prod(axis=1)])
founders=np.array([s*.2*states[:,j] for k in range(2)
                   for j,s in product(range(3),(-1.,1.))])
assert np.allclose(features@features.T,np.eye(3)*16)
assert np.allclose(founders@features.T,0.)


def actual(Y,L,c,judge,price):
    # Start with the physical spot problem. Integrate a uniform continuous
    # private cost on [-1,1] on either side of every actual cutoff.
    q=founders+Y@features
    V=founders+judge@features
    assert np.max(abs(q))<1
    pay=.5*(1.+q)*(V+.5*(1-q))-.5*(1.-q)*(V-.5*(1+q))
    exposure=(q@q.T)/16.
    customer=(V@q.T)/16.
    cutoff=np.asarray(price).T-exposure
    assert abs(cutoff).max()<=1.
    qbuy=.5*(1-cutoff)
    revenue=(L*price*qbuy.T).sum(1)
    consumer=(L.T*qbuy*(customer+.5*(1+cutoff)-np.asarray(price).T)).sum(1)
    assert np.allclose(revenue.sum(),(L.T*qbuy*np.asarray(price).T).sum())
    return pay.mean(axis=1)+consumer+revenue


def pairs(a):
    return np.asarray(a,float).reshape(-1,2).mean(axis=1)


def review(z,A,L,c,w):
    mag=norms(z)
    gain=utility(z,A,L)
    rebate=.25*(c*c*L).sum(axis=1)
    stable=.5*mag**2
    reference=(z*w[:,None]).sum(axis=-1)
    return dict(mag=mag.mean(axis=1),stay=(mag>.05).mean(axis=1),
            fair=gain.min(axis=1),all_win=(gain>1.e-9).all(axis=1)*1.,
            nonzero=(mag.min(axis=1)>.000001)*1.,
            commit=(stable>.05).mean(axis=1),fee=stable.mean(axis=1),
            gain=gain.mean(axis=1),reject=(gain< -1.e-9).mean(axis=1),
            better=(gain>rebate).mean(axis=1),credit=rebate.mean(axis=1),
            projection=reference.mean(axis=1),error=norms(z-reference[...,None]*w[:,None]).mean(axis=1))


def generate(work):
    initial,formation,course,future={},{},{},{}
    for level in LEVELS:
        gi,out,(L,c,v,w,ideas)=proposals(level)
        A=L*c
        paths=dict(np.load(work/f'networks_{level}.npz'))
        initial[level]=out
        for k in range(0,len(L),9):
            y=gi['t64'][k]
            base=y*0.
            income=lambda x,price:actual(x,L[k],c[k],base,price)
            at0=income(base,c[k])
            assert np.allclose(income(y,c[k])-at0,utility(y,A[k],L[k]))
            # Individual buyer has the old utility, tag by customer.
            assert np.allclose(income(base,0.)-at0,.25*(L[k]*c[k]**2).sum(axis=0)+
                               (.5*(1.+founders@founders.T/16.-c[k])*A[k]).sum(axis=0)-
                               (.5*(1.+founders@founders.T/16.-c[k])*A[k]).sum(axis=1))
        for method,x in out.items():
            for j,name in enumerate(('sparse','dense')):
                formation[level,method,j]=dict(target=level,graph=name,mode=method,
                    **{k:t[j::2].mean() for k,t in x.items()})
        for label,path in paths.items():
            for j,t in enumerate(AGES):
                u=review(path[:,j],A,L,c,w)
                course[level,label,t]=dict(target=level,mode=label,sweep=t,
                         **{k:b.mean() for k,b in u.items()})
                if t==256:
                    future[level,label]=u
    table(work,'adoption_offer',list(formation.values()))
    table(work,'adoption_path',list(course.values()))
    def q(k='agree',method='t64',lev=1.5):
        return pairs(initial[lev][method][k])
    def r(k,mode='actual_founder',lev=1.5):
        return pairs(future[lev,mode][k])
    tests=[
       ('joint',q(),'>',.8),('common',q()-q(method='equally'),'>',.5),
       ('zero',q()-q(method='t0'),'>',.75),
       ('low',q(lev=.8),'<',.01),('orientation',q('cos'),'>',.94),
       ('extra',q('cos')-q('simple'),'>',.05),
       ('samples',q(method='obs64')-q(method='obs1'),'>',.15),
       ('unwind',r('mag'),'<',.01),('retain',r('commit','actual_current'),'>',.75),
       ('stable',r('stay',lev=2.5),'>',.65)]
    results=contrasts(work,'adoption_tests',tests)
    print(sum(t['cleared'] for t in results),'of',len(results))


if __name__=='__main__':
    generate(Path(sys.argv[1]))
