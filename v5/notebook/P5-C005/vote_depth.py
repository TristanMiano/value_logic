"""Exact checks of the review depths and continuous two-label lower construction."""
from fractions import Fraction as F
from math import comb, factorial, prod
from itertools import product


def small():
    p=[F(1,2),F(1,3),F(1,6)]
    g=[F(1,3),F(2,3),F(0)]
    # Enumerate match count vs reference under both policies.
    def loss(n):
        e=F(0)
        for j in range(n+1):
            joint=total=0
            for a,b in zip(p,g):
                m=comb(n,j)*a**(j+1)*(1-a)**(n-j)
                total+=m
                joint+=m*(b-a)
            e+=joint*joint/total
        return e/2
    assert loss(0)==0 and loss(1)==F(1,5544)
    r=F(3,20)
    a=[F(9,20),r,F(2,5),F(0)]
    b=[F(9,20),r,F(1,5),F(1,5)]
    weights=[r,-r,0,0]
    discrepancy=F(0)
    for i,j,k in product(range(4),repeat=3):
        if j==k:
            discrepancy+=weights[i]*(a[i]*a[j]*a[k]-b[i]*b[j]*b[k])/2
    assert discrepancy==F(18,10000)
    print("one-check regret",loss(1),"partition discrepancy",discrepancy)


def exact(n,m):
    # X=p_A has the arcsine density times 2X (Beta(3/2,1/2)).
    # Posterior after j hits in m: Beta(j+3/2,m-j+1/2).
    # E[D|X]=X(1-X) cos((n+3) arccos(2X-1)).
    assert n%2==0
    r=n+3
    den=prod(range(2*m+4,2*m+4+2*(r+2),2))
    coef=[(-1)**(r-i)*comb(2*r,2*i) for i in range(r+1)]
    weights=prod(range(1,2*m,2))
    s=t=0
    for j in range(m+1):
        a,b=2*j+3,2*(m-j)+1
        x=[a]
        y=[b]
        for i in range(r):
            x.append(x[-1]*(a+2+2*i))
            y.append(y[-1]*(b+2+2*i))
        u=sum(w*f*g for w,f,g in zip(coef,x,reversed(y)))
        s+=weights*u*u
        t+=weights
        if j<m:
            weights,rem=divmod(weights*(m-j)*(2*j+3),(j+1)*(2*(m-j)-1))
            assert not rem
    assert t==factorial(m+1)*2**m
    return F(s,2*t*den**2)


if __name__=="__main__":
    small()
    for n in [2,4,8,16,32]:
        assert exact(n,n-1)==0
        times=[n,n*2,n*n,n*n*4]
        risks=[exact(n,m) for m in times]
        for m,R in zip(times,risks):
            assert R>=F(prod(range(m-n+1,m+1)),m**n)**2/8192
            assert R<=F(3,512)
        print("first break",n,"regrets n,2n,n^2,4n^2",*["%.9g"%float(x) for x in risks])
