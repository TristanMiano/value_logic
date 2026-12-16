"""How many individual offers does a usable pair of reservation levels cost?"""
from functools import lru_cache
from math import comb,lcm
from itertools import combinations,product

W=[comb(6,i) for i in range(7)]
DEN=lcm(*(64+2**i for i in range(13)))
P=[DEN*(2**i)//(64+2**i) for i in range(13)]
ROOT=(0,7,0,7)


@lru_cache(None)
def pay(rect):
    a,b,c,d=rect
    terms=[(P[i+j],W[i]*W[j]) for i in range(a,b) for j in range(c,d)]
    return min((sum(k*abs(m-y) for y,k in terms),m) for m,_ in terms)


def sides(rect,h,m):
    x,y=list(rect),list(rect)
    x[2*h+1]=m
    y[2*h]=m
    return tuple(x),tuple(y)


@lru_cache(None)
def best(rect,k):
    cost,p=pay(rect)
    if not k or not cost:
        return cost,(p,)
    options=[]
    for h in range(2):
        for m in range(rect[2*h]+1,rect[2*h+1]):
            s,z=sides(rect,h,m)
            f,a=best(s,k-1)
            g,b=best(z,k-1)
            options.append((f+g,(h,m,a,b)))
    return min(options)


def arraycost(i,j):
    a,b=(0,*i,7),(0,*j,7)
    return sum(pay((c,d,e,f))[0] for c,d in zip(a,a[1:]) for e,f in zip(b,b[1:]))


def batch(k):
    return min((arraycost(i,j),i,j) for r in range(7) if 0<=k-r<=6
             for i in combinations(range(1,7),r) for j in combinations(range(1,7),k-r))


def index(h,m,near):
    # Query either of the two training prices that separate the same ideal states.
    center=(2*m-7)*(1-2*h)
    i=center+7+int((center<0)==near)
    assert 0<=i<16
    return i


def audit():
    def apply(word,i,j,near):
        if len(word)==1:
            return word[0]
        h,m,a,b=word
        yes=[2*i-6,6-2*j][h]>index(h,m,near)-7.5
        follow=yes^bool(h)
        return apply(b if follow else a,i,j,near)
    for k in range(13):
        cost,word=best(ROOT,min(k,6))
        dull,i,j=batch(k)
        assert (cost==0)==(k>=6) and (dull==0)==(k>=12)
        for near in [0,1]:
            wrong=sum(W[i]*W[j]*abs(P[i+j]-apply(word,i,j,near))
                      for i,j in product(range(7),repeat=2))
            assert wrong==cost
        print(k,cost/(DEN*4096),dull/(DEN*4096),i,j)


if __name__=='__main__':
    audit()
