"""Sharp joint laws of two lists of achievable scores, with exact count arithmetic."""
from math import comb
from fractions import Fraction as Q
from pathlib import Path
import sys
import numpy as np


def hist(n):
    return [comb(n,i)*3**i for i in range(n+1)]


def couple(n,side):
    assert side in ('iid','hi','lo')
    a=hist(n)
    b=a.copy()
    mat=[[0]*(n+1) for i in a]
    if side=='iid':
        for i in range(n+1):
            for j in range(n-i,n+1):
                # A only, B only and mixed counts
                mat[i][j]=comb(n,i)*comb(i,n-j)*2**(i+j-n)
    else:
        for k,v in enumerate(a):
            order=list(range(n-k,n+1))
            if side=='lo':order.reverse()
            for j in order:
                w=min(b[j],v)
                mat[k][j]=w
                b[j]-=w
                v-=w
                if v==0:break
            assert v==0
    assert list(map(sum,mat))==list(map(sum,zip(*mat)))==a
    return mat


def number(w):
    n=len(w)-1
    a=hist(n)
    s=sum(a)
    h=[sum(a[:i])-sum(a[i+1:]) for i in range(n+1)]
    v=[sum(m*j for j,m in enumerate(row)) for row in w]
    follow=Q(2*sum(x*y for x,y in zip(h,v)),n*s*s)
    pair=Q(sum(abs(v[i]*a[j]-v[j]*a[i]) for i in range(n+1)
               for j in range(n+1)),n*s*s)
    primary=Q(2*sum(i*h[i]*a[i] for i in range(n+1)),n*s*s)
    return follow,pair,primary


def neutral(n):
    lo=couple(n,'lo')
    hi=couple(n,'hi')
    l=number(lo)[0]
    h=number(hi)[0]
    mix=-l/(h-l)
    assert 0<mix<1
    return [[(1-mix)*x+mix*y for x,y in zip(a,b)] for a,b in zip(lo,hi)],mix


def check_lp(n):
    from scipy.optimize import linprog
    cells=[(i,j) for i in range(n+1) for j in range(n-i,n+1)]
    a=np.array(hist(n),dtype=float)/4**n
    c=[2*(sum(a[:i])-sum(a[i+1:]))*j/n for i,j in cells]
    aeq=[[float(x[k]==i) for x in cells] for k in (0,1) for i in range(n+1)]
    for d,label in ((1,'lo'),(-1,'hi')):
        m=linprog(d*np.array(c),A_eq=aeq,b_eq=np.r_[a,a],method="highs")
        assert m.success
        np.testing.assert_allclose(d*m.fun,float(number(couple(n,label))[0]),
                                   atol=1e-8,rtol=0.)


def table(out):
    from dispatcher import save
    rows=[]
    for n in (1,2,3,4,5,6,8,12,16,32,64,128,256):
        for side in ("lo","iid","hi","neutral"):
            m=None
            if side=="neutral":
                if n==1:continue
                w,m=neutral(n)
            else:w=couple(n,side)
            follow,pair,primary=number(w)
            if side=="iid":assert follow==-primary/3
            if side=="neutral":assert follow==0
            rows.append(dict(n=n,law=side,follow=float(follow),counts=float(pair),
                     A=float(primary),ratio=float(follow/primary),mix=float(m or 0)))
        if n<=8:check_lp(n)
    save(out/"transport.csv",rows)


if __name__=="__main__":
    table(Path(sys.argv[1]))
