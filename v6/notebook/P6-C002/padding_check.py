"""Exhaustive tree shapes, unordered depth counts and exact optimization."""
from itertools import combinations_with_replacement,product
from functools import lru_cache


@lru_cache(None)
def shapes(n):
    if n==1:
        return ((0,),)
    return tuple(tuple(x+1 for x in left+right)
                 for j in range(1,n)
                 for left in shapes(j) for right in shapes(n-j))


def extra(c,d,r):
    return (((1<<r)-sum(1<<i for i in c))%((1<<d)-1)).bit_count()


def ordered(c,d,r):
    @lru_cache(None)
    def opt(i,j,r):
        if j==i:
            return (r-c[i])%d
        return min(p+opt(i,h,s)+opt(h+1,j,s) for h in range(i,j)
                   for p in range(d) for s in [(r-p-1)%d])
    return opt(0,len(c)-1,r)


@lru_cache(None)
def records(n,d,r):
    """Enumerate n real leaves and any number of sure leaves to a limit,
    using ordered subwords. Keep the cost of the first witness."""
    table={}
    for k in range(n,n+min(5,d+1)):
        for dep in shapes(k):
            bits=tuple((r-j)%d for j in dep)
            # delete spare leaf positions
            words={()}
            for b in bits:
                words|={w+(b,) for w in words if len(w)<n}
            for w in words:
                if len(w)==n:
                    table.setdefault(w,k-n)
    return table


def greedy(c,d,r):
    m=(1<<d)-1
    gap=((1<<r)-sum(1<<j for j in c))%m
    bins=[[] for _ in range(d)]
    for index,a in enumerate(c):
        bins[a].append({index:0})
    for i in range(d):
        if (1<<i)&gap:
            bins[i].append({})
    while any(len(b)>=2 for b in bins):
        j=max(range(d),key=lambda x:len(bins[x]))
        z=bins[j].pop()|bins[j].pop()
        bins[(j+1)%d].append({k:v+1 for k,v in z.items()})
    assert sum(map(len,bins))==len(bins[r])==1
    witness=bins[r][0]
    assert len(witness)==len(c) and all((witness[i]+x-r)%d==0 for i,x in enumerate(c))


def check():
    free=fixed=more=distinct=0
    for d in range(1,5):
        for n in range(1,6):
            for r in range(d):
                best={}
                table=records(n,d,r)
                for c,v in table.items():
                    key=tuple(sorted(c))
                    best[key]=min(best.get(key,v),v)
                for c in combinations_with_replacement(range(d),n):
                    assert best[c]==extra(c,d,r)
                    greedy(c,d,r)
                    free+=1
                for c in product(range(d),repeat=n):
                    f=ordered(c,d,r)
                    if c in table:
                        assert f==table[c]
                        fixed+=1
                    else:
                        assert f>=min(5,d+1)
                        more+=1
                    distinct+=int(f>extra(c,d,r))
    print('unordered optima',free,'ordered exact',fixed,'ordered lower bounds',more,
          'fixed more expensive',distinct)
    print('named versus price minimum for uniform convention and swap')
    for n in range(1,10):
        c=(0,)*n
        print(n,extra(c,2,0),min(extra(c,2,r) for r in (0,1)))
    assert ordered((0,1,0),2,0)>extra((0,1,0),2,0)
    # Wider range of orders, without listing all trees.
    import random
    gen=random.Random(7007)
    for _ in range(1024):
        d=gen.randint(1,50)
        r=gen.randrange(d)
        c=[gen.randrange(d) for j in range(gen.randint(1,150))]
        greedy(c,d,r)
    print('1024 large constructions')


if __name__=='__main__':
    check()
