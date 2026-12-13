"""P5-C003. Cost of blinding the successor to an actual compatibility test.

A menu has k out of n items. Split 2r of them into pairs. The two possible
suppliers always deliver k-r common fillers plus one item from each pair,
uniformly conditional on parity. Calibration of present option value is against
*all* menus. Computations in this file do not assume anonymous judges.
"""
from fractions import Fraction as F
from itertools import product
from functools import lru_cache
import numpy as np
from menus import c, gap, block, certify


def types(n,k,r):
    assert 2<=r<=k and n>=2*k
    return [(a,b,u,v) for a,b,u,v in product(range(r+1),range(r+1),
            range(k-r+1),range(n-k-r+1)) if a+b<=r]


def avoid(h,u,v):
    return F(c(h-u,v),c(h,v))


@lru_cache(None)
def empty(r,a,b,i,j):
    # A=(a full pairs, b singles); S=(i full pairs, j singles).
    # Allocate full pairs of A first. Then resolve its single pairs.
    f=avoid(r,i+j,a)
    if f==0:
        return 0
    return f*sum(F(c(j,h)*c(r-i-j-a,b-h),c(r-a,b)*2**h) for h in range(b+1))


def use(n,k,r,S,A):
    a,b,u,v=A
    i,j,w,z=S
    p=empty(r,a,b,i,j)*avoid(k-r,w,u)*avoid(n-k-r,z,v)
    hit=F((2*i+j)*(2*a+b),2*r)+F(w*u,max(1,k-r))+F(z*v,max(1,n-k-r))
    return 1-p-hit/k


def signal(r,A):
    return int(A[:3]==(0,r,0))


@lru_cache(None)
def table(n,k,r):
    cols=types(n,k,r)
    rows=[s for s in cols if 2*s[0]+sum(s[1:])==k]
    return rows,cols,np.array([[use(n,k,r,s,a) for a in cols] for s in rows],dtype=object)


def solve(n,k,r,fee,verbose=False):
    rows,cols,u=table(n,k,r)
    shows=np.array([signal(r,a) for a in cols],dtype=object)
    if verbose:
        print("rows",rows)
    _,x=certify(u-fee*shows,verbose)
    if verbose:
        print("buyers",[(j,str(p)) for j,p in zip(cols,x) if p])
    return (min(u@x),shows@x)


def opt(n,k,r):
    t,v,g=gap(n,k)
    assert g>0 and n-t>=k
    return v,F(2**r*c(n-k-r,t-r),c(n,t))


def frontier(n,k,r):
    # Supporting lines give proof of each segment. Endpoints are feasible.
    def between(lo,hi):
        if lo==hi:
            return []
        u=(hi[0]-lo[0])/(hi[1]-lo[1])
        z=solve(n,k,r,u)
        if z[0]-u*z[1]==hi[0]-u*hi[1]:
            return []
        assert lo[1]<z[1]<hi[1]
        return between(lo,z)+[z]+between(z,hi)
    low=solve(n,k,r,F(1))
    high=opt(n,k,r)
    assert low[1]==0 and high[0]==solve(n,k,r,F(0))[0]
    if low==high:
        return [high]
    return [low]+between(low,high)+[high]


def check():
    for n,k,r in [(6,3,2),(6,3,3),(7,3,2),(8,4,3)]:
        from menus import subsets
        menus=subsets(n,k)
        def kind(s):
            a=sum({2*i,2*i+1}<=s for i in range(r))
            b=len(s&set(range(2*r)))-2*a
            u=len(s&set(range(2*r,k+r)))
            return a,b,u,len(s)-2*a-b-u
        q=[s for t in range(n+1) for s in subsets(n,t)]
        mat=np.hstack([block(n,k,t) for t in range(n+1)])
        rows,cols,u=table(n,k,r)
        for a in cols:
            ids=[i for i,w in enumerate(q) if kind(w)==a]
            mu=mat[:,ids].sum(axis=1)/len(ids)
            assert all(mu[i]==u[rows.index(kind(s)),cols.index(a)] for i,s in enumerate(menus))
        z=np.array([F((-1)**len(set(range(0,2*r,2))&s),2**(r-1))
                    if kind(s)==(0,r,k-r,0) else 0 for s in menus])
        assert sum(abs(z))==2
        rev=z@mat
        assert all(abs(x)==F(signal(r,kind(a)),2**(r-1)) for a,x in zip(q,rev))
        assert all(x*y>=0 for x,a in zip(rev,q) for y,b in zip(rev,q) if a<=b)
        if n==6 and r==2:
            rho=[2,3,2,1,2,3]
            dual=np.array([F(rho[rows.index(kind(s))],13)/
                           sum(kind(s)==kind(w) for w in menus) for s in menus])
            assert sum(dual)==1
            assert max(dual@mat-abs(rev)*F(1,26))==F(6,13)
            left={(0,0,1,1):1,(0,1,0,1):4,(0,1,1,0):4,(0,1,1,1):4}
            x=np.array([F(left.get(kind(w),0),13)/
                        sum(kind(w)==kind(a) for a in q) for w in q])
            assert sum(x)==1 and abs(rev)@x==0 and min(mat@x)==F(6,13)
        for fee in (F(1),F(1,50)):
            val,_=certify(mat-fee*2**(r-1)*abs(rev))
            v,p=solve(n,k,r,fee)
            assert val==v-fee*p


if __name__=="__main__":
    check()
    for n,k,r in [(6,3,2),(6,3,3),(8,4,2),(8,4,3),(10,5,2),(10,5,3),
                  (12,6,2),(12,6,3),(14,7,3),(16,8,3),(20,10,4)]:
        z=frontier(n,k,r)
        print(n,k,r,[(str(v),str(s)) for v,s in z],"gap",float(z[-1][0]-z[0][0]))
        if n==6 and r==2:
            for lo,hi in zip(z,z[1:]):
                g=(hi[0]-lo[0])/(hi[1]-lo[1])
                print("price",g)
                solve(n,k,r,g,True)
            solve(n,k,r,F(1),True)
