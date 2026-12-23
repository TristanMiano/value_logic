"""Harbor referrals. Appointments change practical and reviewing standards together or separately."""
import numpy as np
import pandas as pd
from pathlib import Path
import sys
from typing import NamedTuple


class Harbor(NamedTuple):
    a: np.ndarray  # one standard at each possible number of referrals, including zero
    cash: np.ndarray  # total income net of helping, prior to a common per-visit supplement
    help: np.ndarray  # total expected number helped, including private cases
    n: int
    private: np.ndarray  # probability of private assistance
    private_bill: np.ndarray  # expected private cost

    def at(self, g):
        return self._replace(cash=self.cash+g*np.arange(self.cash.size))

    def utility(self):
        return self.cash[None,:]+self.a[:,None]*self.help[None,:]

    def ordinary(self):
        return int(np.argmax(self.utility()[0]))


def assemble(a,n,income,rho=0.,final=0.):
    """Public cdf F(c)=c+rho*c*(1-c); private parameter final."""
    def amounts(r):
        return a+r*a*(1.-a),a*a*(.5+r*(.5-a*2./3.))
    hp,cp=amounts(rho)
    hr,cr=amounts(final)
    help=np.r_[0,np.cumsum(hp[1:])]+n*hr
    cash=np.r_[0,np.cumsum(income-cp[1:])]-n*cr
    return Harbor(a,cash,help,n,hr,cr)


def chain(N,n,g):
    return assemble(np.arange(N+1,dtype=float)/N,n,g)


def uneven(key,N=100,design='steps'):
    rng=np.random.default_rng([key,7091])
    n=int(rng.integers(5,N//2+1))
    a0=rng.uniform(0.,.12)
    a1=rng.uniform(.80,1.)
    v=rng.gamma(2.5,1.,N)
    a=np.r_[a0,a0+(a1-a0)*np.cumsum(v)/v.sum()]
    income=rng.uniform(-.055,.055,N)
    rho=np.zeros(N+1)
    final=0.
    if design=='heterogeneous':
        rho=rng.uniform(-.85,.85,N+1)
        final=rng.uniform(-.85,.85)
        income*=2.
    if design=='bursts':
        env=rng.uniform(-.1,.1,10)
        income+=np.repeat(env,N//10)
        rho=rng.uniform(-.8,.8,N+1)
        final=rng.uniform(-.8,.8)
    return assemble(a,n,income,rho,final)


class Solution(NamedTuple):
    end: np.ndarray
    owner: np.ndarray
    limit: np.ndarray


def solve(h,fee=np.inf,theta=1.,power=None):
    """power[k] says whether judge k may buy a binding cap; review uses a_0 + theta*(a_k-a_0).
    Refuse at equality to stopping. Prefer no new purchase to redundant purchase.
    """
    a, C, H=h[:3]
    v=a[0]+theta*(a-a[0])
    assert np.min(np.diff(H))>=0 and np.min(np.diff(v))>=0
    U=C[None,:]+v[:,None]*H[None,:]
    N=len(C)-1
    up=np.triu_indices(N+1,1)
    # Only endpoints weakly after k are feasible.
    u=np.full_like(U,-np.inf)
    u[up]=U[up]
    np.fill_diagonal(u,np.diag(U))
    best=u.argmax(1)
    end=np.arange(N+1)
    owner=np.full(N+1,-1,np.int64)
    if power is None:
        power=np.ones(N+1,bool)
    for k in range(N-1,-1,-1):
        j=end[k+1]
        p=owner[k+1]
        value=U[k,j]-(fee if p>=0 else 0.)
        # No fee on future visits under a currently binding cap, by single crossing.
        if power[k] and U[k,best[k]]-fee>max(U[k,k],value):
            end[k]=best[k]
            owner[k]=k
        elif value>U[k,k]:
            end[k]=j
            owner[k]=p
    return Solution(end,owner,best)


def value(h,s,fee=np.inf):
    j=s.end[0]
    return h.utility()[0,j]-h.utility()[0,0]-(fee if s.owner[0]>=0 else 0.)


if __name__=='__main__':
    for g in [.025,.08,.10,.16,.20,.22,.26,.268,.27,.30,.40,.50,.60]:
        h=chain(100,20,g)
        free=solve(h)
        print(g,free.end[0],free.limit[0],round(value(h,free),3))
        for fee in [.2,1.,2.,3.,4.,5.,6.,8.,10.,12.,14.]:
            s=solve(h,fee)
            net=value(h,s,fee)
            if net+1.e-8<value(h,free):
                print('    LOSS',fee,s.end[0],s.owner[0],round(net,3))
