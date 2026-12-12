"""Exact sales in the site market. P5-C001, Codex (GPT-6.3 Astra).
Uses only the standard library. A law lists (mass, posterior tuple).
"""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb


def positive(x):
    return max(x, F(0))


def price(law, u, s):
    xs = [(w, sum(p*q for p, q in zip(vec, u))) for w, vec in law]
    mean = sum(w*x for w, x in xs)
    return sum(w*positive(x-s) for w, x in xs)-positive(mean-s)


def bends(law, u):
    xs = [(w, sum(p*q for p, q in zip(vec, u))) for w, vec in law]
    return {F(-1), F(1), *(x for w, x in xs), sum(w*x for w, x in xs)}


def dispersion(law, u):
    xs = [(w, sum(p*q for p, q in zip(vec, u))) for w, vec in law]
    mean = sum(w*x for w, x in xs)
    return sum(w*(x-mean)**2 for w, x in xs)


def compare(first, second, u):
    """Curve square averaged over costs, purchase discrepancy mass and bump bound."""
    grid = sorted(bends(first,u) | bends(second,u))
    diffs = [price(second,u,s)-price(first,u,s) for s in grid]
    integral = F(0)
    area = F(0)
    for s,t,x,y in zip(grid, grid[1:], diffs, diffs[1:]):
        integral += (t-s)*(x*x+x*y+y*y)/6
        if x*y < 0:
            area += (t-s)*(x*x+y*y)/(2*(abs(x)+abs(y)))
        else:
            area += (t-s)*(abs(x)+abs(y))/2
    def mean(law):
        return sum(w*sum(x*y for x,y in zip(p,u)) for w,p in law)
    shift = abs(mean(first)-mean(second))
    assert integral >= F(5,4096)*shift**3*max(dispersion(first,u),dispersion(second,u))**2
    return integral, area


def edges(n):
    return list(combinations(range(n), 2))


def rank(n, es):
    labels = list(range(n))
    for a,b in es:
        i,j=labels[a],labels[b]
        labels = [j if k==i else k for k in labels]
    return n-len(set(labels))


def partitions(n, p=(0,)):
    if len(p)==n:
        yield p
        return
    for k in range(2+max(p)):
        yield from partitions(n,p+(k,))


def graph(n):
    es = edges(n)
    counts = [0]*(n-1)
    for mask in range(1 << len(es)):
        live = [e for i,e in enumerate(es) if mask>>i&1]
        # Check via equality classes of signal changes.
        bad = max(max(p) for p in partitions(n)
                  if rank(n, [(i,j) for i,j in live if p[i]!=p[j]]) < n-1)
        cut_rank = min(rank(n, [(i,j) for i,j in live if (s>>i ^ s>>j)&1])
                       for s in range(1, 1 << (n-1)))
        assert bad == n-1-cut_rank
        for r in range(1,n):
            counts[r-1] += (bad < r)
    assert counts[0]==1
    print(n,"sites, protected graphs at ranks 1 through",n-1,counts)


def catalog():
    a=F(1,12)
    def law(sign):
        return [(F(1,3), tuple(F(1,3)+sign*a*z for z in w))
                for w in sorted(set(permutations((1,1,-2))))]
    for u in permutations((-1,0,1)):
        assert compare(law(1),law(-1),u)==(0,0)
    vals = [price(law(sign),(1,0,0),F(1,3)+a) for sign in (1,-1)]
    assert vals==[0,a/3]
    print("single site after all pairs, prices", *vals)
    # Rank-one change. Omit edge (0,1). Move the true mean toward site 1.
    for n in range(3,8):
        def star(h):
            return [(F(1,2),tuple(F(1,n)+F(sign*(n*(j==0)-1)+h*(n*(j==1)-1),4*n*n)
                                  for j in range(n))) for sign in (-1,1)]
        for i,j in edges(n):
            v=tuple(int(k==i)-int(k==j) for k in range(n))
            assert (compare(star(0),star(1),v)[0]>0)==((i,j)==(0,1))


def precision():
    for a in (F(1,8),F(1,4),F(2,5)):
        def law(h):
            return [(a/2,(-F(4,5),)),(a/2,(F(4,5),)),(1-a,(h/(1-a),))]
        for h in (F(9,100),F(1,20),F(1,200)):
            square,area=compare(law(0),law(h),(1,))
            assert square==a*a*h**3/(6*(1-a))
            assert area==a*h*h/(2*(1-a))
            if a==F(1,4):
                print("mean shift",h,"loss",square,"changed sales",area)
    for k in range(2,12):
        h=F(1,20*k)
        def terms(i):
            return [(F(comb(k,j),2**(k-1)), ((j-F(1,2))*h,)) for j in range(i,k+1,2)]
        assert abs(price(terms(0),(1,),0)-price(terms(1),(1,),0))==h/2**k


if __name__=="__main__":
    for n in range(2,6):
        graph(n)
    catalog()
    precision()
    print("Rational and combinatorial checks passed.")
