"""Construct an order-threshold lottery in rational arithmetic."""
from fractions import Fraction as F
from itertools import product
from math import comb
from random import Random


def sums(a):
    r=[F()]
    for x in a:
        r.append(r[-1]+x)
    return r


def hull(time, path):
    """Least concave majorant by merging adjacent blocks with increasing slopes."""
    nodes=[]
    def rate(left,right):
        return (path[right]-path[left])/(time[right]-time[left])
    for k in range(len(time)):
        while len(nodes)>=2 and rate(nodes[-2],nodes[-1])<=rate(nodes[-1],k):
            nodes.pop()
        nodes.append(k)
    return [(b,rate(a,b)-rate(b,c)) for a,b,c in zip(nodes,nodes[1:],nodes[2:])]


def mixture(masses, affirmative):
    """Output pairs (position of threshold, probability).
    Threshold j means yes on the first j cells. Any missing weight may stay silent.
    """
    assert sum(masses)==1 and min(masses)>0
    assert all(0<=b<=1 for b in affirmative)
    t=sums(masses)
    path=sums([m*b for m,b in zip(masses,affirmative)])
    p=path[-1]
    if p in (0,1):
        return []
    variance=p*(1-p)
    h=hull(t,path)
    g=hull(t,[-v for v in path])
    assert all(sum(s for _,s in a)<=1 for a in (h,g))
    shared=[(i,s*t[i]*(1-t[i])/variance) for i,s in h+g]
    assert sum(x for _,x in shared)<=1
    return shared


def twice(m,y,b):
    q=sum(t*x for t,x in zip(m,b))
    if q==1 or q==0:
        return F()
    cov=sum(t*v*(x-q) for t,v,x in zip(m,y,b))
    return cov*cov/(q*(1-q))


def check(m,answer,profiles):
    dist=mixture(m,answer)
    profiles=list(profiles)
    for v in profiles:
        old=twice(m,v,answer)
        new=sum(w*twice(m,v,[int(k<j) for k in range(len(m))]) for j,w in dist)
        assert new>=old,(m,answer,v,dist,old,new)
    return len(profiles)


def exact():
    total=0
    for n in range(2,9):
        for scale in ([1]*n,list(range(1,n+1))):
            m=[F(i,sum(scale)) for i in scale]
            for b in product([F(),F(1)],repeat=n):
                total+=check(m,b,([int(j<k) for j in range(n)] for k in range(1,n)))
    rng=Random(40190)
    for _ in range(1000):
        n=rng.randint(2,19)
        s=[rng.randint(1,50) for i in range(n)]
        m=[F(j,sum(s)) for j in s]
        b=[F(rng.randint(0,13),13) for i in range(n)]
        values=[sorted([F(rng.randint(0,9),9) for j in range(n)],reverse=i%2)
                for i in range(4)]
        total+=check(m,b,values)
    print(total,"lottery comparisons passed")


if __name__=="__main__":
    exact()
