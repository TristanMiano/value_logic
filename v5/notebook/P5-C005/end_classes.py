"""Count exact sets of compatible binary ends and test them by recursion."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import comb, log2
from source_switch import clip


def count(n, p, b, c, f):
    k = int(2*n*p)
    assert k==2*n*p
    out=0
    first=k%2
    mass=comb(n,first)*2**first*comb(n-first,(k-first)//2)
    for m in range(k%2, k+1, 2):
        if min(c,b/2)*m>=n*(p*(1-b)-f):
            out+=mass
        d=(k-m)//2
        mass=4*d*(n-m-d)*mass//((m+1)*(m+2))
    return out


def check(n,p,d,f,c):
    b=p+2*d
    k=int(2*n*p)
    assert b<F(1,2) and k==2*n*p
    @lru_cache(None)
    def local(bits):
        y=[]
        for j,fee in enumerate(c):
            y+=clip([F(1,2)]*2,bits[2*j:2*j+2],fee)
        return clip([F(1,2*n)]*(2*n),y,f)

    def compatible(bits):
        if sum(bits)!=k:
            return False
        save=sum(min(cost,b/2) for j,cost in enumerate(c)
                 if bits[2*j]!=bits[2*j+1])
        return save>=n*(p*(1-b)-f)

    out=[]
    for w in product([0,1],repeat=4*n):
        left,right=w[:2*n],w[2*n:]
        expected=compatible(left) and compatible(tuple(1-x for x in right))
        y=clip([F(1,4*n)]*(4*n),local(left)+local(right),d)
        assert expected==(y==[b]*(2*n)+[1-b]*(2*n))
        if expected:
            out.append(w)
    dist=max((sum(a!=b for a,b in zip(x,y)) for x in out for y in out),default=0)
    print(4*n, len(out), "full-file diameter",dist)
    if len(set(c))==1:
        assert len(out)==count(n,p,b,c[0],f)**2
        assert not out or dist==4*k


def scale():
    p=F(1,4)
    b=F(3,10)
    for n in (80,800,8000):
        total=comb(2*n,n//2)
        for f in (F(124,1000),F(1,8),F(13,100),F(11,80),F(29,200)):
            a=count(n,p,b,F(1,10),f)
            if a:
                print(n, float(f), "log2 count", round(2*log2(a),4),
                      "log2 conditional share",round(2*(log2(a)-log2(total)),8))
            else:
                print(n,float(f),"none")


if __name__=="__main__":
    for f in (F(9,100),F(1,8),F(3,20),F(1,5)):
        check(2,F(1,4),F(1,40),f,[F(1,10)]*2)
        check(3,F(1,3),F(1,36),f,[F(1,10)]*3)
        check(3,F(1,3),F(1,36),f,[F(0),F(1,12),F(2,5)])
    scale()
