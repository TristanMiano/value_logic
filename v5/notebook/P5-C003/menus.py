"""P5-C003. Compute option premiums, spectral bounds and missing-taste costs.

All certified optima use rational primal and dual solutions (SciPy for support).
These tests do not train on any of the eight-game outcomes.
"""
from fractions import Fraction as F
from math import comb
from itertools import combinations
from functools import lru_cache
import numpy as np
from scipy.optimize import linprog


def c(n,k):
    return comb(n,k) if 0<=k<=n else 0


def use(n,k,t):
    b=n-t
    return F(b,n)-F(c(b,k),c(n,k))


def first(n,k,t):
    b=n-t
    d=c(n-2,k-1)
    return F(t*b,n*(n-1)*d)*(F(d,k)-c(b-1,k-1))**2


def gain(n,k,t,j):
    if j==1:
        return first(n,k,t)
    b=n-t
    return F(c(n-k-j,b-k)*c(b-j,k-j),c(n,t))


def gap(n,k):
    v,t=sorted((use(n,k,u),u) for u in range(n+1))[-1]
    delta=v-max(use(n,k,u) for u in range(n+1) if u!=t)
    return t,v,delta


def subsets(n,k):
    return [frozenset(s) for s in combinations(range(n),k)]


def block(n,k,t):
    return [[F(int(bool(a&s)))-F(len(a&s),k) for a in subsets(n,t)] for s in subsets(n,k)]


def refine(exact,candidate):
    # A vertex solves the tight inequalities on its positive support.
    support=np.flatnonzero(candidate>1.e-10)
    arr=exact[:,support]
    pay=arr.astype(float)@candidate[support]
    ties=arr[pay<=np.min(pay)+1.e-8]
    syst=[[F(1)]*len(support)+[F(1)]]
    syst.extend([F(z) for z in row-ties[0]]+[F(0)] for row in ties[1:])
    for j in range(len(support)):
        i=next(i for i in range(j,len(syst)) if syst[i][j])
        syst[i],syst[j]=syst[j],syst[i]
        syst[j]=[v/syst[j][j] for v in syst[j]]
        for i,row in enumerate(syst):
            if i!=j and row[j]:
                syst[i]=[v-row[j]*u for v,u in zip(row,syst[j])]
    x=np.full(candidate.shape,F(0),dtype=object)
    x[support]=[syst[i][-1] for i in range(len(support))]
    return x


def certify(matrix,verbose=False):
    a=np.array(matrix,dtype=float)
    m,h=a.shape
    result=linprog(np.r_[np.zeros(h),-1.],np.column_stack((-a,np.ones(m))),np.zeros(m),
                   [np.r_[np.ones(h),0]],[1.])
    assert result.success
    def rational(dec):
        return np.array([F(float(x)).limit_denominator(10**7) for x in dec],dtype=object)
    x=rational(result.x[:-1])
    y=rational(-result.ineqlin.marginals)
    exact=np.array(matrix,dtype=object)
    if sum(x)!=1 or sum(y)!=1 or min(exact@x)!=max(y@exact):
        x=refine(exact,result.x[:-1])
        y=refine(-exact.T,-result.ineqlin.marginals)
    assert sum(x)==sum(y)==1 and min(x)>=0 and min(y)>=0
    v=min(exact@x)
    assert v==max(y@exact)
    if verbose:
        print("row weights",list(map(str,y)))
    return v,x


@lru_cache(None)
def subset_law(n,r,u):
    """Number of hits when sampling u from n without replacement, r marked."""
    return [(i,F(c(r,i)*c(n-r,u-i),c(n,u)))
            for i in range(max(0,u+r-n),min(r,u)+1)]


def average(n,k,t,r,u,l):
    # Fix a t-set. The menu meets it in r elements.
    # A random judge of size u likes l of those t.
    return sum(p*q*(int(i+j>0)-F(i+j,k)) for i,p in subset_law(t,r,l)
               for j,q in subset_law(n-t,k-r,u-l))


def omission(n,k,verbose=False,restricted=False):
    t,v,delta=gap(n,k)
    assert delta>0 and t<=k
    groups=[(u,l) for u in range(n+1) for l in range(max(0,u+t-n),min(u,t)+1)
            if (u,l)!=(t,t) and (not restricted or u==t)]
    matrix=[[average(n,k,t,r,u,l) for u,l in groups] for r in range(t+1)]
    val,x=certify(matrix,verbose)
    if verbose:
        print("choices",[(g,str(p)) for g,p in zip(groups,x) if p])
    return v-val


def check():
    rng=np.random.default_rng(53199)
    tests=0
    for n in range(4,11):
        for k in range(2,n//2+1):
            m=c(n,k)
            h=np.eye(m)-1/m

            for t in range(n+1):
                matrix=block(n,k,t)
                raw=np.asarray(matrix,dtype=float)

                assert np.max(np.abs(raw.mean(0)-float(use(n,k,t))))<1e-12
                cent=h@raw
                eig=np.linalg.eigvalsh(cent@cent.T/c(n,t))
                values=[0.]+[float(gain(n,k,t,j)) for j in range(1,k+1)
                             for _ in range(c(n,j)-c(n,j-1))]
                assert np.max(np.abs(eig-np.sort(values)))<1e-10
                tests+=1
            t,v,delta=gap(n,k)
            if delta and t<=k and first(n,k,t)>0 and n<=8:
                combined=np.hstack([block(n,k,u) for u in range(n+1)])
                idx=sum(c(n,i) for i in range(t))
                val,_=certify(np.delete(combined,idx,axis=1))
                assert v-val==omission(n,k)>0
            # Random graded profiles. Layer-cake preserves mean use and
            # improves the squared separation on an arbitrary signed contrast.
            for _ in range(3):
                pay=rng.random(n)
                choice=np.array([max(pay[list(s)])-pay[list(s)].mean() for s in subsets(n,k)])
                prior=np.r_[0.,np.sort(pay),1.]
                menu=np.array([list(s) for s in subsets(n,k)])
                levels=np.array([pay[menu]>a for a in prior[:-1]])
                prices=levels.max(2)-levels.mean(2)
                assert np.allclose(np.diff(prior)@prices,choice)
                z=h@rng.normal(size=m)
                assert (z@choice)**2<=np.diff(prior)@(prices@z)**2+1.e-10
    print(tests,"spectra checked")
    # Verify the explicit price formula for every kit, even on point masses.
    prices=np.array(block(6,3,2),dtype=object)
    for pair in subsets(6,2):
        mask=[bool(t&pair) for t in subsets(6,2)]
        true=[int(pair<=s) for s in subsets(6,3)]
        assert list(prices[:,mask].sum(1)-4)==true
        assert sum(mask)==9
    for k in range(3,150):
        t,v,delta=gap(2*k,k)
        assert 2<=t<k and first(2*k,k,k)>=F(1,c(2*k,k))
        if k<=12:
            assert delta>0 and first(2*k,k,t)>0


if __name__=="__main__":
    check()
    for k in (3,4,5,6,7,8,9,10,12):
        n=2*k
        t,v,delta=gap(n,k)
        g=min(gain(n,k,t,j) for j in range(1,t+1))
        cost=omission(n,k,k<=4)
        print(n,k,t,"premium",str(v),"gap",str(delta),"min gain",str(g),
              "cost",str(cost),float(cost),"relative",float(cost/v))
