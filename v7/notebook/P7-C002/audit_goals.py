"""Exact integer comparisons for three-outcome task selection, k=2,3."""
from itertools import product
from math import lcm
from random import Random

from interval_audit import partitions


def cells(code):
    return [[j for j,t in enumerate(code) if t==i] for i in range(1+max(code))]


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def mul(a,k):
    return tuple(x*k for x in a)


def diff(a,b):
    return add(a,mul(b,-1))


def dot(a,b):
    return sum(i*j for i,j in zip(a,b))


def ortho(a):
    i,j,k=a
    return j-k,k-i,i-j


def questions(x,pools,budget):
    den=lcm(*map(len,pools))
    means=[]
    for c in pools:
        means.append(tuple(sum(x[t][i] for t in c)*den//len(c) for i in range(3)))
    if len(set(means))<budget:
        return [(1,0,0),(0,1,0)]
    e=diff(means[1],means[0])
    for m in means[2:]:
        g=diff(m,means[0])
        if dot(g,ortho(e))!=0:
            return [ortho(e),ortho(g)]
    return [ortho(e),e]


def scores(x,options):
    # Compare total explained squares up to common scale, suppressing
    # additive constants and normalizing all point masses equally.
    den=lcm(*range(1,len(x)+1))
    cache={}
    def best(u):
        if u in cache:
            return cache[u]
        values=[dot(u,v) for v in x]
        y=[sum(sum(values[j] for j in c)**2*(den//len(c)) for c in p)
           for p in options]
        cache[u]=[s==max(y) for s in y]
        return cache[u]
    return best


def check():
    rng=Random(18789)
    total=success=hidden=0
    for k in [2,3]:
        for n in [4,5,6]:
            options=[cells(a) for a in partitions(n) if max(a)<k]
            for trial in range(24):
                x=[]
                for _ in range(n):
                    a,b=rng.choices(range(4),k=2)
                    if trial%3==1:
                        b=a
                    if trial%3==2:
                        b=0
                        a%=k
                    x.append((a,b,7-a-b))
                tests=scores(x,options)
                for j,c in enumerate(options):
                    directions=questions(x,c,k)
                    ok=all(tests(u)[j] for u in directions)
                    exact=all(len({x[i] for i in y})==1 for y in c)
                    diffs=[diff(v,x[0]) for v in x if v!=x[0]]
                    line=all(dot(a,ortho(b))==0 for a in diffs for b in diffs)
                    compatible=exact or (line and tests(diffs[0])[j])
                    assert ok==compatible
                    success+=ok
                    total+=1
                    hidden+=(not ok and all(tests(u)[j] for u in [(1,0,0),(0,1,0),(0,0,1)]))
    print('panels',total,'universal',success,'missed by singleton screen',hidden)


def witness():
    # The first and second pairs are the report's two cells.
    b=(1,5,-6)
    a=ortho(b)
    center=(500,500,500)
    x=[add(add(center,mul(b,i*25)),mul(a,j)) for i,j in product([-1,1],repeat=2)]
    assert all(min(v)>0 and sum(v)==1500 for v in x)
    options=[cells(c) for c in partitions(4) if max(c)<2]
    j=options.index([[0,1],[2,3]])
    best=scores(x,options)
    grid=list(product(range(4),repeat=3))
    assert all(best(u)[j] for u in grid)
    assert not best(a)[j]
    print(x,'passed',len(grid),'failed',a)


if __name__=='__main__':
    witness()
    check()
