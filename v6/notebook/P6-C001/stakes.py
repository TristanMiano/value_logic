"""Normalize observed purchase surfaces with exact rational examples."""
from fractions import Fraction as Q
from itertools import product

a=(Q(3),Q(-1),Q(-1,2))
b=(Q(-1),Q(3),Q(-1))
def recover(k):
    w=tuple(max(-k*x,-y) for x,y in zip(a,b))
    d=tuple((k*x-y)/(4*z) for x,y,z in zip(a,b,w))
    return tuple(t/sum(w) for t in w),d

def normal(p,d,c,sign):
    return tuple(x*(max(y*sign,0)-c) for x,y in zip(p,d))
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))
def response(p,d,x,c):
    a,b=[dot(normal(p,d,c,k),x) for k in (1,-1)]
    return min(a,b)>0,(a-b)/dot(p,x)

def infer(p,d):
    # Assume arbitrary unknown scales on all four normals.
    c1,c2=Q(1,4),Q(1,8)
    m=normal(p,d,c1,1)
    n=normal(p,d,c2,1)
    j=next(i for i,z in enumerate(normal(p,d,c1,-1)) if z>0)
    k=[-c1*v/m[j] for v in m]
    l=[-c2*v/n[j] for v in n]
    q=[(y-x)/(c1-c2) for x,y in zip(k,l)]
    assert tuple(v/sum(q) for v in q)==p
    for sign in (1,-1):
        t=[v/x for v,x in zip(normal(p,d,c1,sign),p)]
        assert all(-c1*x/min(t)+c1==max(y*sign,0) for x,y in zip(t,d))

for k in (Q(1,10),Q(1),Q(2),Q(4),Q(15)):
    p,d=recover(k)
    infer(p,d)
    for v in product(range(1,6),repeat=3):
        assert response(p,d,v,Q(1,4))[0]==(min(dot(a,v),dot(b,v))>0)
    print(k,p,d,response(p,d,(2,3,1),Q(1,4)),response(p,d,(1,1,10),Q(1,8)))
