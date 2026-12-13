"""Exact arithmetic stress checks for the score-change theorems."""
from curves import *
from itertools import combinations
from random import Random


def lottery(q,d=0):
    assert q>=0 and d>=0 and q+d<=1
    return ((ZERO,F(q),F(d)),)


def triangle(l,h,t):
    r=(t-l)/(h-l)
    a=lottery(t)
    b=lottery(0,ONE)
    y=optimal([a,b])
    x=optimal([a,b,lottery(h*r,1-r)])
    height=(h-l)*r*(1-r)
    assert price(x,t)-price(y,t)==height
    assert price(x,l)==price(y,l) and price(x,h)==price(y,h)
    assert diff(x,y)==(height,(h-l)*height/2)
    return x,y


def splicing():
    for k in range(2,22):
        for t in (F(1,k),F(k-1,k)):
            for l,h in ((t/2,ONE),(ZERO,t+(ONE-t)/2),(ZERO,ONE)):
                b=(t-l)*(h-t)/(h-l)
                triangle(l,h,t)
                lam=t/(t+b)
                r=lam+(1-lam)/10
                hold=h-t
                for horizon in (2,3,6,30):
                    later=None
                    earns=ZERO
                    for j in reversed(range(horizon-1)):
                        z=r**j
                        q=[lottery(t*z),lottery(0,z)]
                        if later is not None:
                            q.append(later)
                        est=[(hold*price(p,l)+(t-l)*price(p,h))/(h-l) for p in q]
                        if later is None:
                            earns=t*z
                        else:
                            assert est.index(max(est))==2
                        later=optimal(q)
                        assert price(later,t)==t*z
                    assert earns==t*r**(horizon-2) and earns/(t+b)>=lam**(horizon-1)
    # Lower construction frequency for exact and adaptive inquiry.
    for m in range(1,100):
        for L in (1,2,3,5,m,m*m):
            k=2*m
            q=(k+L-1)//L
            assert F(1,16*k*q)>=min(F(1,m),F(L,m*m))/96


def panels(rng):
    cases=0
    for n in (5,7,9):
        points=[F(i,n) for i in range(n+1)]
        for _ in range(18):
            options=[]
            for i in range(8):
                k=rng.randrange(0,n+1)
                j=rng.randrange(0,n+1-k)
                options.append(lottery(F(j,n),F(k,n)))
            v=optimal(options)
            for t in points:
                assert price(v,t)==max(price(p,t) for p in options)
            for count in range(1,5):
                for grid in combinations(points,count):
                    cases+=1
                    val=weighted(v,grid)
                    choices=[next(p for p in options if price(p,t)==z)
                             for t,z in zip(grid,val)]
                    u=choose(choices,switches(val,grid))
                    worst,area=diff(v,u)
                    edge=max(grid[0],1-grid[-1])
                    gap=max([b-a for a,b in zip(grid,grid[1:])]+[ZERO])
                    assert worst<=max(edge,gap/4)
                    assert area<=max(edge**2/2,gap**2/8)
    return cases


def nested(j,path):
    x,y=[],[]
    amount=F(1,4*2**j)
    u=F(2*path+1,2**(j+1))
    weights=[]
    for i in range(j):
        d=F(1,2**i)
        l=d*(u//d)
        a,b=triangle(l,l+d,l+d/2)
        x.append(a)
        y.append(b)
        weights.append(4*amount/d)
    for rows in (x,y):
        rows.append(lottery(0))
    weights.append(1-sum(weights))
    a=combine(weights,x)
    b=combine(weights,y)
    def gap(t):
        return price(a,t)-price(b,t)
    for i in range(j):
        d=F(1,2**i)
        for k in range(2**i):
            lhs=(gap(d*k)+gap(d*(k+1)))/2-gap(d*(k+HALF))
            assert lhs==(-amount if u//d==k else ZERO)
    return gap(u)/amount


def witness(name,shape,first,other,x,straight,bend):
    g=Exact(name)
    t=0
    for desc,i,a,z,lin,c in zip(shape,first,other,x,straight,bend):
        state=tuple("O.X".index(h)-1 for h in desc.replace("/",""))
        j=g.g.index[state]
        moves=list(np.flatnonzero(g.g.legal[j]))
        p,q=g.q[j][moves.index(i)],g.q[j][moves.index(a)]
        assert p==lottery(*lin) and q==optimal([lottery(*v) for v in c])
        assert {m for m,v in zip(moves,g.q[j]) if price(v,z)==price(g.f[j],z)}=={i,a}
        assert q[1][0]==HALF and q[idx(q,z)][2]>p[0][2]
        t+=1
    return t


if __name__=="__main__":
    splicing()
    print("joint panels",panels(Random(9652)),flush=True)
    for j in range(1,7):
        assert sum(nested(j,k) for k in range(2**j))==2**j*F(j,2)
    print("nested paths",sum(2**j for j in range(1,7)))
    print("lines",witness('lines',["XO./.../X..","OX./.X./..."],[4,6],[3,7],
        [F(3,5),F(2,5)],[(F(2,3),F(1,15))]*2,
        [((F(8,15),F(4,15)),(F(7,15),F(2,5))),
         ((F(8,15),F(2,5)),(F(7,15),F(8,15)))]))
    print("gravity",witness('gravity',["..../.OX./.XO.","..../OX../XO.X"],[3,2],[1,3],
        [F(7,8),F(2,7)],[(F(15,16),ZERO),(HALF,F(1,16))],
        [((F(11,12),ZERO),(F(8,9),F(1,18))),
         ((F(11,24),F(5,24)),(F(5,12),F(7,24)))]))
