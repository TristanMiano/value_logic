"""Check the common-order construction and compare with arbitrary partitions.

All pair/cell arithmetic is exact. A partition is a restricted growth string.
"""
from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations
from order_lottery import mixture


def partitions(n, start=(0,)):
    if len(start)==n:
        yield start
    else:
        for i in range(max(start)+2):
            yield from partitions(n,start+(i,))


def runs(code):
    yield 0
    for i in range(1,len(code)):
        if code[i]!=code[i-1]:
            yield i


def contiguous(code):
    return len(list(runs(code)))==len(set(code))


def first_pair(code):
    """Return the first unfinished A, next B and start of current run."""
    for i in runs(code):
        a=code[i]
        j=next((t for t in range(i+1,len(code)) if code[t]!=a),len(code))
        if a in code[j:]:
            return a,code[j],i,j
    return None


def split(mass,code):
    """The random one-step kernel. Allow arbitrary label names."""
    pair=first_pair(code)
    if not pair:
        return
    a,b,i,j=pair
    group=[t for t,c in enumerate(code) if c in (a,b)]
    assert group[0]==i and group[j-i]==j
    g=sum(mass[t] for t in group)
    law=mixture([F(mass[t],g) for t in group],
                [F(int(code[t]==a)) for t in group])
    dist=defaultdict(F)
    for pos,w in law:
        dist[pos]+=w
    dist[j-i]+=1-sum(dist.values())
    for pos,w in dist.items():
        if not w:
            continue
        assert w>0 and 0<pos<len(group)
        assert code[group[pos-1]]!=code[group[pos]]
        out=list(code)
        for h,t in enumerate(group):
            out[t]=a if h<pos else b
        pair2=first_pair(out)
        assert not pair2 or pair2[3]>j
        assert sorted(set(code))==sorted(set(out))
        yield tuple(out),w


def ordered(code):
    # Canonicalize equality classes after swapping labels.
    relabel={k:i for i,k in enumerate(dict.fromkeys(code))}
    return tuple(relabel[k] for k in code)


def editor(mass):
    @cache
    def solve(code):
        if contiguous(code):
            return {code:F(1)},0
        dist=defaultdict(F)
        depth=0
        for candidate,w in split(mass,code):
            chain,d=solve(ordered(candidate))
            for result,p in chain.items():
                dist[result]+=p*w
            depth=max(depth,d+1)
        assert sum(dist.values())==1 and depth<len(code)
        return dict(dist),depth
    return solve


def pair_cost(mass,points):
    """Use pair differences, independently of the DP prefix formula."""
    @cache
    def block(group):
        return F(sum(mass[i]*mass[j]*sum((x-y)**2 for x,y in zip(points[i],points[j]))
                     for i,j in combinations(group,2)),sum(mass[i] for i in group))
    @cache
    def cost(code):
        sets=defaultdict(list)
        for t,c in enumerate(code):
            sets[c].append(t)
        return sum(block(tuple(v)) for v in sets.values())
    return cost


def optimize(mass,points):
    """Direct interval dynamic program for each k."""
    n=len(points)
    c={}
    for i in range(n):
        w=xx=0
        x=[0]*len(points[0])
        for j in range(i,n):
            w+=mass[j]
            xx+=mass[j]*sum(t*t for t in points[j])
            x=[a+mass[j]*b for a,b in zip(x,points[j])]
            c[i,j+1]=xx-F(sum(t*t for t in x),w)
    d={(0,0):F()}
    for k in range(1,n+1):
        for j in range(k,n+1):
            d[k,j]=min(d[k-1,i]+c[i,j] for i in range(k-1,j) if (k-1,i) in d)
    return [d[k,n] for k in range(1,n+1)]


def audit(mass,profiles):
    n=len(mass)
    solve=editor(mass)
    payoff=[pair_cost(mass,[(p,) for p in v]) for v in profiles]
    # A strict Pareto curve and a multivariate ordered path with flat pieces.
    plane=[(i**2,(n-i)**3) for i in range(n)]
    steps=[tuple(int(i>=t)*(-1)**t for t in range(1,n)) for i in range(n)]
    problems=[(pair_cost(mass,a),optimize(mass,a)) for a in (plane,steps)]
    counts=[0,0,0,0,0]
    for code in partitions(n):
        dist,depth=solve(code)
        k=len(set(code))
        assert all(contiguous(result) and len(set(result))==k for result in dist)
        strict=not contiguous(code)
        counts[0]+=1
        counts[1]+=strict
        counts[2]=max(counts[2],depth)
        counts[3]=max(counts[3],len(dist))
        counts[4]+=len(payoff)
        for cost,v in zip(payoff,profiles):
            after=sum(w*cost(result) for result,w in dist.items())
            assert after<=cost(code)
            if strict and len(set(v))==n:
                assert after<cost(code)
        for cost,opt in problems:
            assert cost(code)>=opt[k-1]
            assert not strict or cost(code)>opt[k-1]
    # At least one unrestricted winner attains every DP cost.
    for cost,opt in problems:
        best=[None]*n
        for code in partitions(n):
            k=len(set(code))
            if best[k-1] is None or cost(code)<best[k-1]:
                best[k-1]=cost(code)
        assert best==opt
    return counts


def boundaries():
    # A planar chain whose two nonadjacent end points jointly form a strict
    # Lloyd cell. Distances doubled in coordinate units. Better global cuts.
    points=[(0,0),(1,9),(10,10)]
    for i,(x,y) in enumerate(points):
        assert ((x-5)**2+(y-5)**2 < (x-1)**2+(y-9)**2)==(i!=1)
    cost=pair_cost([1,1,1],points)
    assert cost((0,1,0))==100 and cost((0,0,1))==cost((0,1,1))==41
    # All three points are Pareto efficient; their first coordinate gives no
    # common order and the optimum groups 0 and 2.
    points=[(0,5,5),(1,0,10),(2,4,5)]
    assert all(min(a-b for a,b in zip(p,q))<0<max(a-b for a,b in zip(p,q))
               for p,q in combinations(points,2))
    cost=pair_cost([1,1,1],points)
    assert cost((0,1,0))==F(5,2)<min(cost((0,0,1)),cost((0,1,1)))
    # Fixed purchase price 1/20. Units of .005.
    def gain(code,target):
        def surplus(z):
            return sum(max(0,sum(20*(i==target)*m-m for i,m in enumerate((1,8,1))
                                 if z[i]==b)) for b in set(z))
        return surplus(code)-surplus((0,0,0))
    for code,expected in [((0,1,0),(8,8)),((0,1,1),(9,1)),((0,0,1),(1,9))]:
        assert tuple(gain(code,j) for j in (0,2))==expected


if __name__=="__main__":
    boundaries()
    checks=[]
    for n in range(2,9):
        profiles=[list(range(n)),[i**2 for i in range(n)],
                  [(n-i)**3 for i in range(n)],[1]*n]
        profiles.extend([int(i<j) for i in range(n)] for j in range(1,n))
        for mass in ([1]*n,[1+i*i for i in range(n)]):
            checks.append(audit(mass,profiles))
    print("codes, split, maximum depth, maximum support, profile tests",
          [op(vals) for op,vals in zip([sum,sum,max,max,sum],zip(*checks))])
    print("boundary examples and DP checks passed")
