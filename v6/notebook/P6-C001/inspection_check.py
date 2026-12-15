"""Exact identities and finite checks of the inspection design.

The optimization is over contracts, so the numbers here are computed
examples and not estimates from training a neural network.
"""
from fractions import Fraction as F
from math import comb, prod
from itertools import combinations
import numpy as np
from scipy.optimize import linprog
from scipy.stats import binom


def channel(rates,n):
    return binom.pmf(np.arange(n+1)[:,None],n,np.array(rates)[None,:])


def norm_inverse(a):
    return np.linalg.norm(np.linalg.inv(a),ord=np.inf)


def optimum(p,pi):
    # Independently solve the signed-payoff and residual-norm LPs.
    count,r=p.shape
    distances=[]
    for i in range(r):
        rest=np.delete(p,i,1)
        ans=linprog(-p[:,i],A_eq=rest.T,b_eq=np.zeros(r-1),bounds=(-1,1))
        assert ans.success
        residual=linprog(np.r_[np.zeros(r-1),np.ones(count)],
                   A_ub=np.block([[rest,-np.eye(count)],[-rest,-np.eye(count)]]),
                   b_ub=np.r_[p[:,i],-p[:,i]],bounds=[(None,None)]*(r-1)+[(0,None)]*count)
        assert residual.success
        assert abs(ans.fun+residual.fun)<2.e-7
        distances.append(-ans.fun)
    return np.array(distances),1/min(pi*distances)


def design(p,pi):
    tails=np.cumsum(p[::-1],axis=0)[::-1]*pi
    r=len(pi)
    best=0.
    for option in combinations(range(1,len(p)),r-1):
        subset=(0,)+option
        val=abs(np.linalg.det(tails[list(subset)]))
        if val>best:
            best=val
            selected=subset
    mat=tails[list(selected)]
    coef=tails @ np.linalg.inv(mat)
    assert abs(coef[:,1:]).max()<1.000001
    assert abs(coef).sum(1).max()<2*r-1+1.e-6
    return selected,norm_inverse(mat)


def perfect(rates,pi):
    out=[]
    for i,x in enumerate(rates):
        out.append(prod((1+y)/abs(x-y) for j,y in enumerate(rates) if i!=j)/pi[i])
    mat=np.array([np.array(rates)**k for k in range(len(pi))])*pi
    assert abs(norm_inverse(mat)/max(out)-1.)<1.e-7
    return max(out)


def exact(rates):
    # At n=r-1 solve the signed inverse in the Bernstein basis
    # directly, without an LP, using Lagrange polynomials.
    n=len(rates)-1
    values=[]
    for i,x in enumerate(rates):
        basis=[F(1)]
        for k,y in enumerate(rates):
            if k==i:
                continue
            new=[F(0)]*(len(basis)+1)
            for j,z in enumerate(basis):
                new[j]-=y*z/(x-y)
                new[j+1]+=z/(x-y)
            basis=new
        weights=[sum(basis[j]*F(comb(k,j),comb(n,j)) for j in range(k+1))
                 for k in range(n+1)]
        for j,y in enumerate(rates):
            value=sum(comb(n,k)*y**k*(1-y)**(n-k)*w for k,w in enumerate(weights))
            assert value==int(j==i)
        values.append(1/max(map(abs,weights)))
    return np.array(values,dtype=float)


def table():
    for locs in [(2,4,6,8),(3,4,5),(4,5,6,7)]:
        r=len(locs)
        rates=np.array(locs)*.1
        pi=np.full(r,1/r)
        base=perfect(rates,pi)
        print("tenths",locs,"perfect",round(base,5))
        for n in [r-1,8,16,32,48]:
            p=channel(rates,n)
            distances,optimal=optimum(p,pi)
            if n==r-1:
                assert np.max(abs(exact([F(k,10) for k in locs])-distances))<1.e-9
            subset,econ=design(p,pi)
            assert 1-1.e-6<=econ/optimal<=(2*r-1)**2+1.e-6
            print(n,round(optimal,5),subset,round(econ,5))
    print("central distance scaled by product, r=3 and rates 1/2-h, 1/2, 1/2+h")
    for n in [2,8,32,128]:
        values=[]
        for h in [.125,.0625,.03125,.015625]:
            p=channel([.5-h,.5,.5+h],n)
            ds,_=optimum(p,np.ones(3)/3)
            values.append(ds[1]/min(1.,n*h*h))
        print(n,np.round(values,4))


if __name__=="__main__":
    table()
