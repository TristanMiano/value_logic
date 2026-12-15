"""Exact checks for ticket designs, the Fano example and active prices.

Python 3.10+, fractions only. Ports are zero-based.
"""
from fractions import Fraction as F
from itertools import combinations,product
from random import Random
from math import comb

def expectation(v,w):
    return sum(a*b for a,b in zip(v,w))

def transpose(H):
    return list(zip(*H))

def values(H,x):
    return [expectation(x,v) for v in transpose(H)]

def menu(H,A):
    return [max(row[i] for i in A) for row in H]

def rank(rows):
    basis={}
    for row in rows:
        v=list(map(F,row))
        for i in sorted(basis):
            v=[t-v[i]*b for t,b in zip(v,basis[i])]
        if not any(v):
            continue
        i=next(i for i,t in enumerate(v) if t)
        basis[i]=[t/v[i] for t in v]
    return len(basis)

def bellman(H,g):
    # Construct geometric attempts then evaluate the proposed table
    # directly by one Bellman backup for every target and state.
    n=len(H)
    for i in range(n):
        assert H[i][i]==1
        alphas={j:H[i][j]*(1-g)/(g*(1-H[i][j])) for j in range(n) if j!=i}
        assert all(0<=a<=1 for a in alphas.values())
        for t in range(n):
            if t==i:
                continue
            actual=max(g*(a*H[j][t]+(1-a)*H[i][t]) for j,a in alphas.items())
            assert actual==H[i][t]

def realize(g,n,rng):
    # Mixture of dense, sparse and disconnected directed edge systems.
    d=rng.choice([1,2,4,12,16])
    a=[[F(1) if i==j else (rng.randint(1,6)*g/6 if rng.randrange(16)<d else F(0))
        for j in range(n)] for i in range(n)]
    for v,i,j in product(range(n),repeat=3):
        a[i][j]=max(a[i][j],a[i][v]*a[v][j])
    return a

def star(n,g):
    return [[g**(0 if i==j else 1 if (j==0 or i==0) else 2)
             for j in range(n)] for i in range(n)]

def ticket(H,x,g,sharp=False):
    n=len(H)
    c=(1/g-g)/(n-1)
    J=values(H,x)
    for i in range(n):
        M=[(sum(a)-a[i])/(n-1) for a in H]
        r=M[i]+c
        B=max(1,r)
        A=[r*row[i]/B for row in H]
        P=[v/B for v in M]
        diff=[max(0,a-b) for a,b in zip(A,P)]
        assert diff==[c/B if j==i else 0 for j in range(n)]
        after=expectation(x,[max(a,b) for a,b in zip(A,P)])
        advance=max(r*J[i],(sum(J)-J[i])/(n-1))/B
        premium=after-advance
        assert premium>=0
        assert premium+max(0,(r*J[i]-(sum(J)-J[i])/(n-1))/B)==c/B*x[i]
        assert B<=max(1,g+c)
        if sharp and i==0:
            assert B==max(1,g+c) and sum(a-b==0 for a,b in zip(A,P))==n-1
    return n

def ranked(H,x,g):
    # Use pure two-prize flexibility payments and primitive quotes.
    J=values(H,x)
    columns=transpose(H)
    answers=[]
    for j,V in enumerate(columns):
        order=sorted((i for i,a in enumerate(V) if a),key=V.__getitem__)
        seen={}
        for i in order:
            award=[V[i]*u for u in columns[i]]
            base=[g*u for u in V]
            gross=expectation(x,[max(a,b) for a,b in zip(award,base)])
            flex=gross-max(V[i]*J[i],g*J[j])
            assert flex>=0
            z=(flex+max(0,V[i]*J[i]-g*J[j]))/(1-g)
            for s,previous in seen.items():
                w=max(0,award[s]-base[s])/((1-g)*V[s])
                assert 0<=w<=1
                z-=previous*w
            assert z==V[i]*x[i]
            seen[i]=z
        answers.append(seen[j])
    assert answers==x

def slopes(H,x,g,rng):
    n=len(x)
    J=values(H,x)
    a=[g+(1-g)*F(rng.randrange(4,10),10) for _ in range(n)]
    T=(1-g)/4
    j=max(range(n),key=lambda k:a[k]*J[k])
    def price(b):
        gross=expectation(x,[max(v*w for v,w in zip(row,b)) for row in H])
        return gross-max(v*w for v,w in zip(J,b))
    f=price(a)
    v=[x[i]-(J[j] if i==j else 0) for i in range(n)]
    assert f==expectation(v,a) and v[j]<=0
    for _ in range(4):
        side={i for i in range(n) if rng.randrange(2)}
        affected=side if j not in side else set(range(n))-side
        q=[val-(T if i in affected else 0) for i,val in enumerate(a)]
        assert min(q)>=g
        est=(f-price(q))/T
        if j in side:
            est=1-est
        assert est==sum(x[i] for i in side)

def fano():
    g=F(3,4)
    def price(i,j):
        if i==j:
            return F(1)
        if i//7==j//7:
            return F(9,16)
        p,l=sorted((i,j))
        return g if (p-l)%7 in (0,1,3) else F(17,32)
    H=[[price(i,j) for i in range(14)] for j in range(14)]
    bellman(H,g)
    x=[F(1,7)]*7+[F(0)]*7
    y=x[::-1]
    assert values(H,x)==values(H,y)
    rows=[]
    for size in (1,2,3):
        differences=set()
        for A in combinations(range(14),size):
            v=menu(H,A)
            rows.append(v)
            differences.add(expectation(x,v)-expectation(y,v))
        if size<3:
            assert differences=={0}
        print("Fano up to size",size,"rank",rank(rows),"gaps on this size",list(map(str,sorted(differences))))
    v=menu(H,(0,1,2))
    assert expectation(x,v)-expectation(y,v)==F(1,32)
    ticket(H,x,g)
    ranked(H,y,g)

def strike():
    g=F(1,2)
    a=[[g**(0 if i==j else 2 if i//3==j//3 else 1) for j in range(6)] for i in range(6)]
    x=[F(1,3)]*3+[F(0)]*3
    assert values(a,x)==values(a,x[::-1])==[F(1,2)]*6
    M=[sum(row[1:])/5 for row in a]
    prize=[F(7,10)*row[0] for row in a]
    assert M[0]==F(2,5)
    assert [expectation(y,[max(f,b) for f,b in zip(prize,M)])-F(1,2)
            for y in (x,x[::-1])]==[F(1,10),0]
    for size in range(1,4):
        v=[menu(a,S) for S in combinations(range(6),size)]
        print("strike size",size,"rank",rank(v))

def main():
    fano()
    strike()
    problems=checks=0
    rng=Random(150131)
    for n in range(2,11):
        k=next(j for j in range(1,n+1) if comb(j+2,(j+2)//2)>n)
        for g in [F(1,8),F(1,2),F(3,4),F(99,100)]:
            for t in range(5):
                H=star(n,g) if t==0 else realize(g,n,rng)
                w=[rng.randrange(10) for i in range(n)]
                w[0]+=1
                x=[F(i,sum(w)) for i in w]
                bellman(H,g)
                checks+=ticket(H,x,g,t==0)
                ranked(H,x,g)
                slopes(H,x,g,rng)
                rows=[menu(H,A) for j in range(1,k+1) for A in combinations(range(n),j)]
                assert rank(rows+[[1]*n])==n
                problems+=1
    print(problems,"networks,",checks,"lottery switches,",4*problems,"two-call transfers passed")

if __name__=="__main__":
    main()
