"""Codex (GPT-6), P7-C012. Exact choice and a missing site.
Independent checks use fractions for pay and direct enumeration of feasible
additive relations on every tiny set of changed interests. The two log odds
are represented as integer vectors in the basis (log 3), since .1 has odds
3^-2 and .75 has odds 3. No floating point tolerance is needed.
"""
from fractions import Fraction as F
from itertools import product

low,high=-2,1
x=[[0,0,-high,-low], [high,low,0,0], [low,high,0,0]]


def feasible(table):
    width=len(table[0])
    solutions=set()
    for bad in product(range(-1,width),repeat=3):
        fixed=[v for v in bad if v>=0]
        if len(set(fixed))<len(fixed):continue
        # Sites are labels 0..width-1 and rows width..width+2.
        # The edge label is site minus row.
        labels={0:0}
        edges=[(i,width+j,table[j][i]) for j in range(3)
               for i in range(width) if bad[j]!=i]
        for _ in range(width+3):
            for i,j,v in edges:
                if i in labels:labels.setdefault(j,labels[i]-v)
                if j in labels:labels.setdefault(i,labels[j]+v)
        assert len(labels)==width+3
        if all(labels[i]-labels[j]==v for i,j,v in edges):
            solutions.add(labels[0]-labels[2])
    return solutions


def loss(p,y,b,d,fee):
    # Independent integrals of surplus over fee intervals. Needed use
    # loses positive purchases from a+y to a+d. Otherwise 0..y is waste.
    a=F(1)
    def integral(left,right,value):
        return ((right-left)*value-(right**2-left**2)/2)/fee
    return (p*integral(a+y,a+d,a+b)-(1-p)*integral(F(0),y,F(0)))


def check(probs,b,d,fee):
    lo,hi=min(probs),max(probs)
    target=min(d,max(b*lo,min(b*hi,d-d*d/(2*b))))
    risk=lambda y:max(loss(p,y,b,d,fee) for p in [lo,hi])
    candidates=[F(0),d]
    # Vertex of each quadratic from finite differences and the
    # intersection of the two quadratics with the same leading term.
    for p in [lo,hi]:
        f=lambda y:loss(p,F(y),b,d,fee)
        candidates.append((f(-1)-f(1))/(2*(f(-1)+f(1)-2*f(0))))
    if lo!=hi:
        f=lambda y:loss(lo,F(y),b,d,fee)-loss(hi,F(y),b,d,fee)
        candidates.append(f(0)/(f(0)-f(1)))
    best=min((risk(y),y) for y in candidates if 0<=y<=d)
    assert best[1]==target
    return best


if __name__=='__main__':
    assert feasible(x)=={low,high}
    print('Four sites. Possible exponents',sorted(feasible(x)))
    for t in (low,high):
        full=[row+[z] for row,z in zip(x,[-t,0,0])]
        assert feasible(full)=={t}
        print('Five sites. Possible exponent',t)
    for beliefs in [[F(1,10),F(3,4)],[F(1,10)],[F(3,4)]]:
        gap,bid=check(beliefs,F(1),F(4,5),F(2))
        print('Price',bid,'right to condition',gap,'buy at .045',gap>F(45,1000))
    n=0
    for scale in [1,2,4]:
        for j in range(1,11):
            for u in range(11):
                for v in range(u,11):
                    check([F(u,10),F(v,10)],F(scale),F(scale*j,10),F(scale+1))
                    n+=1
    print(n,'additional rational comparisons')
