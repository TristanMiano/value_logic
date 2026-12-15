"""Exact count-only example and a check of ordinary-scale bounds."""
from math import comb,log,sqrt
from fractions import Fraction as F
import numpy as np
from itertools import product


def closed(n):
    s=F(n-1,2*n)
    absolute=F(comb(n-1,(n-1)//2),2**(n-1))
    return s,F(n+1,2*n)-absolute


def sum_book(n):
    s=loss=reverse=F(0)
    for k in range(n//2+1):
        p=F(comb(n,k),2**n)/(2 if 2*k==n else 1)
        x=F(2*k-n,n)
        s+=p*(1-x*x)
        loss+=p*((1+x)**2-max(0,2*x)**2)
        reverse+=p*((1-x)**2-max(0,-2*x)**2)
    assert (s,loss)==closed(n) and (loss+reverse)/2==s
    return float(s),float(loss),float(s/loss)


def check():
    for n in range(2,161):
        sum_book(n)
    for n in (8,32,128,1024):
        print(n,*sum_book(n))
    rng=np.random.default_rng(28263)
    for n in range(2,11):
        x=np.array(list(product([1,-1],repeat=n)))
        for i in range(100):
            assignment=rng.integers(0,rng.integers(1,2**n+1),len(x))
            _,group=np.unique(assignment,return_inverse=True)
            means=np.zeros((max(group)+1,n))
            np.add.at(means,group,x)
            m=(means/np.bincount(group)[:,None])[group]
            L=abs(m).mean(1)
            s=1-np.mean(m*m)
            if s<1e-12:
                continue
            u=rng.choice([-1,1],(n,6))
            weights=rng.dirichlet(np.ones(6))
            z=m@u/n
            share=rng.uniform()
            paid=np.mean(((1-share)*(1+z)**2+share*(L[:,None]+z)**2)@weights)
            assert 1+1/n-paid>=share*s*(1-2*sqrt(2*log(2/s)/n))-1e-12
    print('900 archive draws checked')


if __name__=='__main__':
    check()
