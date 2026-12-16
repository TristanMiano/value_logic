"""Independent enumerations for price-increment checks, using integer and rational arithmetic."""
from fractions import Fraction as F
from itertools import product
from random import Random


def norm(x):
    return sum(abs(y) for y in x)


def sub(x,y):
    return tuple(a-b for a,b in zip(x,y))


def add(x,y):
    return tuple(a+b for a,b in zip(x,y))


def head(x,y):
    return (sum(x)+sum(y)+norm(sub(x,y)))*F(1,2)


def colorings():
    jobs=0
    # One tick flows entirely into one of three coordinates. Test all 243 assignments.
    for seq in product(range(3), repeat=5):
        p = [(0,0,0)]
        for i in seq:
            p.append(add(p[-1],tuple(int(k==i) for k in range(3))))
        for a,b in product(range(6),repeat=2):
            assert head(p[a],p[b])==max(a,b)
        failures=0
        for d in range(1,6):
            for s,u in product(range(6-d),repeat=2):
                step = sub(p[s+d],p[s])
                actual = head(add(p[u],step),p[u+d])
                tv = F(norm(sub(step,sub(p[u+d],p[u]))),2*d)
                assert actual-(u+d)==tv*d
                failures += int(actual!=u+d)
                for w in range(6):
                    assert head(add(p[u],step),p[w])>=max(u+d,w)
                    jobs+=1
        assert (failures==0)==(len(set(seq))==1)
        marked=[norm(sub(p[i],tuple(F(i,5)*a for a in p[-1]))) for i in range(6)]
        mids=[]
        for i in range(1,5):
            d=min(i,5-i)
            mids.append(head(add(p[i],sub(p[i],p[i-d])),p[i+d])-(i+d))
        assert max(marked) <= 2*max(mids)
    return jobs


def kernel(matrix,n):
    m=[list(map(F,row)) for row in matrix]
    row=0
    pivots=[]
    for i in range(n):
        where=next((k for k in range(row,len(m)) if m[k][i]),None)
        if where is None:
            continue
        m[row],m[where]=m[where],m[row]
        m[row]=[x/m[row][i] for x in m[row]]
        for k in range(len(m)):
            if k!=row:
                m[k]=[a-m[k][i]*b for a,b in zip(m[k],m[row])]
        pivots.append(i)
        row+=1
    j=next(t for t in range(n) if t not in pivots)
    c=[F(i==j) for i in range(n)]
    for i,pivot in enumerate(pivots):
        c[pivot]=-m[i][j]
    return [a/max(map(abs,c)) for a in c]


def adversary(m,queries):
    def phi(t):
        return tuple(max(F(),min(t-F(i,m),F(i+1,m)-t)) for i in range(m))
    mat=[sub(sub(phi(s+d),phi(s)),sub(phi(u+d),phi(u))) for s,u,d in queries]
    c=kernel(mat,m)
    def prices(t):
        fx=sum(a*b for a,b in zip(c,phi(t)))
        return ((t+fx)/2,(t-fx)/2)
    for s,u,d in queries:
        assert head(add(prices(u),sub(prices(s+d),prices(s))),prices(u+d))==u+d
    pts=[F(i,2*m) for i in range(2*m+1)]
    p=[prices(t) for t in pts]
    assert all(u<=v for x,y in zip(p,p[1:]) for u,v in zip(x,y))
    assert max(norm(sub(x,(t/2,t/2))) for x,t in zip(p,pts))==F(1,2*m)


def grid():
    g=Random(41)
    for m in range(1,19):
        qs=[]
        for i in range(1,m):
            t=F(i,m)
            d=min(t,1-t)
            qs.append((t-d,t,d))
        adversary(m,qs)
        for _ in range(4):
            qs=[]
            for i in range(m-1):
                d=g.randint(1,52)
                s,u=[g.randint(0,53-d) for j in range(2)]
                qs.append((F(s,53),F(u,53),F(d,53)))
            adversary(m,qs)


if __name__=='__main__':
    print("verified",colorings(),"comparisons on 243 exact heads")
    grid()
    print("verified sharp alternatives on 90 rational schedules")
