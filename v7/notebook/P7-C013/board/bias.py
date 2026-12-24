"""A purpose shift invisible to every pair of outcomes. Direct finite certificates."""
from itertools import combinations,permutations
from collections import Counter


def increasing(n):
    """All increasing Boolean functions on n inputs in binary mask order."""
    if n==0:
        return (0,1)
    v=increasing(n-1)
    return [a+(b << (1 << (n-1))) for a in v for b in v if a&b==a]


def single(i):
    return sum(1<<j for j in range(32) if j>>i&1)


def left(case,order):
    # From scalar rank and its predecessor form the unresolved bit mask.
    chosen=0
    for label in order:
        before=chosen
        chosen|=1<<label
        if case>>chosen&1:
            break
    return sum(1<<(s-1) for s in range(1,31) if s&chosen!=chosen and s&before!=s)


def tilt():
    def e(s):
        x=[1 if s>>i&1 else -1 for i in range(5)]
        return x[0]*x[4]*(x[1]-x[3])//2
    interior=list(range(1,31))
    pos=sum(1<<(j-1) for j in interior if e(j)==1)
    neg=sum(1<<(j-1) for j in interior if e(j)==-1)
    def value(mask):
        return (pos&mask).bit_count()-(neg&mask).bit_count()
    home=(0,1,2,3,4)
    partner=home[::-1]
    new=(0,3,2,1,4)
    hist=Counter()
    for f in increasing(5):
        if f&1 or not f:
            continue
        p=left(f,partner)
        delta=value(p&left(f,home))-value(p&left(f,new))
        hist[delta]+=1
    assert hist=={0:920,1:3104,2:3389,3:100,4:66}
    print('Change in comparative coverage, all 7,579 games',dict(sorted(hist.items())))

    samples=list(map(single,range(5)))
    for a,b in [(0,1),(3,4)]*2+[(0,3),(1,4),(0,2),(2,4)]:
        u,v=single(a),single(b)
        samples.extend([u|v,u&v])
    orders=list(permutations(range(5)))
    masks={o:[left(v,o) for v in samples] for o in orders}
    prices={}
    for a,b in combinations(orders,2):
        scores=[i&j for i,j in zip(masks[a],masks[b])]
        prices[a,b]=(sum(q.bit_count() for q in scores),sum(map(value,scores)))
    assert len(prices)==7140
    U=tuple(sorted((home,partner)))
    R=tuple(sorted((new,partner)))
    M=tuple(sorted((home,new[::-1])))
    assert prices[U]==(182,0) and prices[R]==(196,-22) and prices[M]==(196,22)
    for numerator,denominator,expected in [
            (0,1,{U}), (7,11,{U,R}), (-7,11,{U,M}), (1,1,{R}), (-1,1,{M})]:
        totals={o:a*denominator+b*numerator for o,(a,b) in prices.items()}
        assert {k for k,v in totals.items() if v==min(totals.values())}==expected
    print('All-pair market, 21 cases, exact crossings at -7/11 and 7/11 OK')


if __name__=='__main__':
    tilt()
