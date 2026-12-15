"""Exhaust finite selector systems and the maximin constructions."""
from itertools import combinations,permutations,product
from fractions import Fraction as F
from math import comb
import numpy as np


def choices(k):
    # All monotone cardinality-preserving maps on subsets.
    levels=[[i for i in range(1<<k) if i.bit_count()==d] for d in range(k+1)]
    def step(d,r):
        if d==k:
            yield r
            return
        options=[]
        for x in levels[d]:
            need=0
            for j in levels[d-1]:
                if x&j==j:
                    need|=r[j]
            options.append([y for y in levels[d] if y&need==need])
        for row in product(*options):
            yield from step(d+1,{**r,**dict(zip(levels[d],row))})
    return step(1,{0:0,(1<<k)-1:(1<<k)-1})


def complete(k):
    ordered=list(permutations(range(k),2))
    def pairs(u):
        return {i for i,(a,b) in enumerate(ordered) if u>>a&1 and not(u>>b&1)}
    count=units=0
    for f in choices(k):
        count+=1
        units+=len(set(f.values()))==(1<<k)
        fixed=set().union(*(pairs(x) for x,y in f.items() if x==y))
        assert (len(fixed)==len(ordered))==all(x==y for x,y in f.items())
    assert units==len(list(permutations(range(k))))
    for i,j in ordered:
        # Sorting witness for every possible missing pair.
        def sort(x):
            return x^(1<<i)^(1<<j) if x>>i&1 and not(x>>j&1) else x
        assert all((sort(x)==x)==(ordered.index((i,j)) not in pairs(x))
                   for x in range(1<<k))
    print(k,'maps',count,'bijective',units)


def witness(mult):
    k=sum(mult)
    s=len(mult)
    if s==2:
        m=min(mult)
        x=[F(0),F(1)]
        b=[F(1),F(0)]
        t=F(1,k-m+1)
        target=F(k-m,k-m+1)/k
    else:
        r=F(s-1,s-2)
        t=r**(1-s)
        x=[F(0)]+[t*r**j for j in range(1,s)]
        b=[F(1)]+[t/z for z in x[1:]]
        target=F((s-2)**(s-2),(s-1)**(s-1)*k)
    a=tuple(z for z,c in zip(x,mult) for _ in range(c))
    partner=[z for z,c in zip(b,mult) for _ in range(c)]
    prices=[]
    for y in set(permutations(a)):
        surplus=[i*j-t for i,j in zip(y,partner)]
        value=(sum(max(0,z) for z in surplus)-max(0,sum(surplus)))/k
        if a==y:
            assert value==0
        else:
            prices.append(value)
    assert min(prices)==target
    return len(prices)


def explore(k,rng,n=5000):
    # Independent unrestricted partners and sorted levels. Force zero
    # true inspection price by choosing a safe amount on either side.
    total=0
    for s in range(2,k+1):
        mult=[1]*(s-1)+[k-s+1]
        levels=np.sort(rng.random((n,s)),axis=1)
        x=np.repeat(levels,mult,axis=1)
        b=rng.random((n,k))
        u=(x*b).max(1)
        v=(x*b).min(1)
        h=rng.random(n)
        t=np.where(h<.5,2*h*v,u+(2*h-1)*(1-u))
        smax=np.full(n,np.inf)
        for a,c in combinations(range(k),2):
            if a>=s-1:
                continue
            j=x.copy()
            j[:,[a,c]]=j[:,[c,a]]
            gain=j*b-t[:,None]
            prem=np.maximum(0,gain).mean(1)-np.maximum(0,gain.mean(1))
            smax=np.minimum(smax,prem)
        lim=(k-1)/k if s==2 else (s-2)**(s-2)/(s-1)**(s-1)
        assert max(smax)<=lim/k+1.e-12
        total+=n
    return total


if __name__=='__main__':
    rng=np.random.default_rng(41202)
    for k in range(2,5):
        complete(k)
    count=trials=jobs=0
    for k in range(2,8):
        for j in range(1,k):
            for parts in combinations(range(1,k),j):
                m=[b-a for a,b in zip((0,)+parts,parts+(k,))]
                count+=1
                trials+=witness(m)
        jobs+=explore(k,rng)
    print(count,'multiplicities',trials,'wrong assignments',jobs,'additional panels')
