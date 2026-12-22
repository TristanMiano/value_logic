"""Exact rational checks of renewal, informational scope and a three-exposure inverse."""
from fractions import Fraction as F
from math import isqrt
from itertools import combinations


def vec(*tenths,m=10):
    return [F(k,m) for k in tenths]


def diff(x,y):
    return [a-b for a,b in zip(x,y)]


def product(x,y):
    return sum(a*b for a,b in zip(x,y))


def profile(P,Q,n,s,a=None,lam=F(1)):
    if a is None:
        a=[F(0)]*len(P)
    z=[p/(p+n*lam*q) for p,q in zip(P,Q)]
    mu=(s-product(P,a))/product(P,z)
    x=[v+mu*w for v,w in zip(a,z)]
    assert 0<min(x)<=max(x)<1 and product(P,x)==s
    w=[t*t for t in x]
    return x,product(P,w)/2,n*product(Q,w)/2,product(Q,x)


def ranges():
    P,Q=[vec(8,2),vec(4,96,m=100)]
    R,T=[vec(8,1,1),vec(4,16,80,m=100)]
    x,y=[profile(p,q,2,F(1,2)) for p,q in [(P,Q),(R,T)]]
    assert y[3]<x[3] and y[2]>x[2] and y[1]+y[2]<x[1]+x[2]
    print('refinement increases willingness',*[tuple(float(t) for t in a[1:]) for a in (x,y)])
    P,Q=vec(2,8),vec(1,99,m=100)
    s=F(18,100)
    unit,t,u,helped=profile(P,Q,1,s)
    C=t+u
    # As lambda increases T-U is strictly increasing for this pair.
    def gap(l):
        x,c,w,_=profile(P,Q,1,s,lam=l)
        return c-w-C
    lo,hi=F(6),F(7)
    assert gap(lo)<0<gap(hi)
    for _ in range(65):
        b=(lo+hi)/2
        if gap(b)>0:
            hi=b
        else:
            lo=b
    x,c,h,_=profile(P,Q,1,s,lam=lo)
    y,d,l,_=profile(P,Q,1,s,lam=hi)
    assert F('0.0050815')<l<=h<F('0.0050816')
    assert C+F('.004')<F('.034')<C+l
    # q=(.52,.095) meets coverage, can expire at .006 and costs under .034.
    v=vec(520,95,m=1000)
    w=[t*t for t in v]
    assert product(P,v)==s and product(Q,w)/2<F('.006')<u
    assert product(P,w)/2<F('.034')
    print('switch',float(l),float(h),'from',list(map(float,unit)),'to',list(map(float,y)))


def solve(M,rhs):
    r=len(M)
    rows=[list(map(F,row))+[F(b)] for row,b in zip(M,rhs)]
    for j in range(r):
        k=next(i for i in range(j,r) if rows[i][j])
        rows[j],rows[k]=rows[k],rows[j]
        rows[j]=[x/rows[j][j] for x in rows[j]]
        for i in range(r):
            if i!=j:
                b=rows[i][j]
                rows[i]=[a-b*v for a,v in zip(rows[i],rows[j])]
    return [row[-1] for row in rows]


def square(z):
    w=F(isqrt(z.numerator),isqrt(z.denominator))
    assert w*w==z
    return w


def recover(q0,q1,q2,n1,n2):
    n1,n2=F(n1),F(n2)
    x=diff(q1,q0)
    y=diff(q2,q0)
    tri=next(tri for tri in combinations(range(len(x)),3) if len({x[j] for j in tri})==3)
    A,B,C=solve([[x[i],y[i],1] for i in tri],[-x[i]*y[i] for i in tri])
    for a,b in zip(x,y):
        assert a*b+A*a+B*b+C==0
    root=square((A+B)**2-4*C)
    m=(A+B+root)/2
    assert -m<min(x)<(-A-B+root)/2<max(x)
    base=[z-m for z in q0]
    d1,d2=diff(q1,base),diff(q2,base)
    t,u=solve([[1/(n1*d1[i]),-1/(n2*d2[i])] for i in tri[:2]],[1/n1-1/n2]*2)
    odds=[(t/x-1)/n1 for x in d1]
    assert odds==[(u/x-1)/n2 for x in d2]
    return base,odds


def distinct():
    q=vec(2,4,6)
    rules=[]
    for P in (vec(1,2,1,m=4),vec(1,8,1)):
        mu=2/product(P,[1/a for a in q])
        Q=[p*(mu/a-1) for p,a in zip(P,q)]
        assert min(Q)>0 and sum(Q)==1 and profile(P,Q,1,F('.4'))[0]==q
        rules.append([v/u for u,v in zip(P,Q)])
    assert rules[0]!=rules[1]
    print('indistinguishable with one pressure', rules)


def two():
    P=vec(1,1,1,m=3)
    for a,r in [(vec(0,1,2),vec(73,43,25,m=47)),(vec(1,2,3),vec(23,11,5,m=13))]:
        Q=[p*b for p,b in zip(P,r)]
        assert sum(Q)==1
        for n,q in [(0,vec(4,5,6)),(1,vec(3,5,7))]:
            assert profile(P,Q,n,F('.5'),a)[0]==q
    P=vec(2,2,5,m=9)
    for a,r in [(vec(310,275,0,m=1000),vec(7,4,1,m=3)),(vec(250,335,0,m=1000),vec(4,7,1,m=3))]:
        Q=[p*b for p,b in zip(P,r)]
        assert sum(Q)==1
        for n,q,b in [(1,vec(450,475,350,m=1000),F(7,15)),
                      (2,vec(420,445,374,m=1000),F(187,300))]:
            assert profile(P,Q,n,F('.4'),a)[0]==q
            assert all(y-x==b/(1+n*z) for x,y,z in zip(a,q,r))


def inverse():
    P=vec(1,2,3,4)
    Q=vec(4,3,2,1)
    a=vec(0,2,1,0)
    for t,u in combinations([1,2,3,4,9,10],2):
        v=[profile(P,Q,n,F('.32'),a)[0] for n in (0,t,u)]
        assert recover(*v,t,u)==(a,[q/p for p,q in zip(P,Q)])
    print('three settings suffice',[list(map(float,x)) for x in v])


if __name__=='__main__':
    ranges()
    distinct()
    two()
    inverse()
