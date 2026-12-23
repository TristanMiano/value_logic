"""P7-C013, Codex (GPT-6). Independent integer and orbit checks."""
import numpy as np
from itertools import combinations,product
from fractions import Fraction as Q
from math import comb

def cycles(n):
    i=np.arange(n)
    for bits in product([1,-1],repeat=n//2):
        v=np.array([0,*bits,*[-a for a in bits[::-1]]])
        yield v[(i[None,:]-i[:,None])%n]

def regular(n):
    """Include all labeled regular tournaments on five hands."""
    pairs=list(combinations(range(n),2))
    for x in product([1,-1],repeat=len(pairs)):
        a=np.zeros((n,n),dtype=int)
        for (i,j),v in zip(pairs,x):
            a[i,j]=v
            a[j,i]=-v
        if not np.any(a.sum(axis=1)): yield a

def acyclic_cuts(t):
    n=len(t)
    for i,j in zip(*np.where(t>0)):
        top=sorted(t[j,t[i]>0])
        bottom=sorted(-t[j,t[i]<0])
        assert np.array_equal(np.sort(np.subtract(top,bottom)),[0]*(n//2-1)+[1])

def files(n,m):
    # Independent uniform prior => equal mass on all weak compositions
    return np.array([np.diff([-1,*s,n+m-1])-1 for s in combinations(range(n+m-1),n-1)])

def third(t,n,m):
    h=files(n,m)
    assert len(h)==comb(m+n-1,n-1) and (h.sum(axis=1)==m).all()
    y=h@t.T
    k=(1+Q(3*(m-1),n+1)+Q(2*(m-1)*(m-2),(n+1)*(n+2)))/(n*m*m)
    assert np.array_equal((y*y).T@y*k.denominator,k.numerator*m**3*len(h)*t)
    acyclic_cuts(t)

def run():
    x=list(regular(5))
    for t in x:
        for m in (1,3,6,9):
            third(t,5,m)
    print("5-hand tournaments",len(x))
    for n in [7,9,11]:
        y=list(cycles(n))
        c={tuple((g@g.T).flatten()) for g in y}
        for t in y:
            third(t,n,5)
        print(n,len(y),len(c))
        if n==11:
            assert len(c)==16
            assert all(np.linalg.matrix_rank(g)==10 for g in y)
if __name__=='__main__': run()
