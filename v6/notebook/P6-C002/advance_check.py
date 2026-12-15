"""P6-C002. Rational checks for Results 101–103, using realized action tables."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random


def benefit(values, odds):
    # Full value of every contingent strategy relative to one action.
    terms = [F(w)*x for x, w in zip(values, odds, strict=True)]
    if len(terms)<=6:
        clairvoyant = max(sum(a*t for a,t in zip(s, terms))
                          for s in product(range(2), repeat=len(terms)))
    else:
        clairvoyant = sum(max(t,0) for t in terms)
    return clairvoyant - max(sum(terms),0)


def merge(arrays, probs):
    return tuple(benefit(a, probs) for a in zip(*arrays, strict=True))


def charge(g, c):
    return tuple(t-c for t in g)


def standards(ts, x):
    return [tuple(1 if a>=t else -1 for a in x) for t in ts]


def transitions(z):
    return [i+1 for i in range(len(z)-1) if (z[i]>0)!=(z[i+1]>0)]


def tv(y):
    return sum(abs(a-b) for a,b in zip(y,y[1:]))


def rank_aware(ts, x, scale, margin, delta):
    fair = (F(1,2),)*2
    if len(ts)==2:
        return merge(standards(ts,x),fair)
    L = [v for i,v in enumerate(ts) if i%4 in {0,3}]
    R = sorted(set(ts)-set(L))
    a,b=(rank_aware(sub,x,scale[:-1],margin,delta) for sub in (L,R))
    hi=scale[-2]
    u=max(margin,(hi-delta)/2)
    assert hi-2*u<=delta
    both=[charge(g,c) for g,c in [(a,u),(b,hi-u)]]
    for arr in both:
        assert min(arr)<=-margin and max(arr)>=margin
        assert min(map(abs,arr))>=margin
    out=merge(both,fair)
    assert set(out)=={0,scale[-1]}
    return out


def check_prices():
    rng=Random(41295)
    for d in range(1,8):
        k=2**d
        x=list(range(2*k+1))
        ts=sorted(rng.sample(x[1:],k))
        for m,delta in [(F(1,k*k),F(0)),(F(1,3*k-2),F(1)),(F(1,k*k),F(1,30))]:
            H=[F(1,2)]
            for _ in range(d-1):
                H.append(min((H[-1]-m)/2,(H[-1]+delta)/4))
            out=charge(rank_aware(ts,x,H,m,delta),H[-1]/2)
            assert transitions(out)==ts
            assert min(map(abs,out))==H[-1]/2>=m
            if delta in {0,1}: assert H[-1]==2*m
            assert tv(out)<=1
        if d>=2:
            n=k//2
            cs=[charge(merge(standards(ts[i:i+2],x),(F(1,2),)*2),F(1,k))
                for i in range(0,k,2)]
            m=F(k-2,2*k*k)
            out=charge(merge(cs,[F(1,n)]*n),m)
            assert transitions(out)==ts and set(out)=={m,-m}
            assert min(abs(a) for c in cs for a in c)>=m
        print(k,F(1,k*k),F(1,3*k-2),F(k-2,2*k*k) if d>=2 else "-")
    # Many different heterogeneous shapes, including reversed standards.
    x=range(37)
    def tree(b):
        if b==1:
            s=rng.choice([-1,1])
            return tuple(s*z for z in standards([rng.randrange(1,len(x))],x)[0])
        j=rng.randrange(1,b)
        p=F(rng.randrange(1,20),20)
        y=charge(merge([tree(j),tree(b-j)],(p,1-p)),F(rng.randrange(7),12))
        assert tv(y)<=1
        return y
    for leaves in range(2,21):
        for _ in range(5): tree(leaves)


def direct_value(rule,weights):
    # Settle the later bet conditional on the code. Count both possible grades.
    value=0
    for i,w in enumerate(weights):
        for answer in [0,1]:
            value+=w*F(max(sum(int(rule[i+h]==answer and h==a) for h in range(2))
                           for a in range(2)),2)
    return value-sum(weights)/2


def check_menu():
    n=9
    weights=[F(j,45) for j in [3,9,1,4,6,8,7,5,2]]
    for count in (1,2,4,8):
        gains=[]
        for js in combinations(range(n),count):
            tables=standards([i+1 for i in js],range(n+1))
            h=0
            while len(tables)>1:
                h+=1
                tables=[charge(merge(tables[i:i+2],(F(1,2),)*2),F(1,4**h))
                        for i in range(0,len(tables),2)]
            gains.append(direct_value([int(z>0) for z in tables[0]],weights))
        assert max(gains)==sum(sorted(weights,reverse=True)[:count])/2
        print(count,'standards',len(gains),'assignments, best',max(gains))


if __name__=='__main__':
    check_prices()
    check_menu()
