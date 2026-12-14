"""Exhaust deterministic four-case action events and integrate prices exactly."""
from fractions import Fraction as F
from random import Random
from itertools import product
import numpy as np

O=range(4)
subsets=list(product([0,1],repeat=4))
sq=lambda p,x,y: sum(t*(a-b)**2 for t,a,b in zip(p,x,y))


def tree_cost(p,fees,order=0):
    pairs=([(0,1),(2,3)] if order==0 else [(0,2),(1,3)])
    return {a:fees[0]*(max(a)-min(a))+sum(
        (p[i]+p[j])*c*abs(a[i]-a[j]) for (i,j),c in zip(pairs,fees[1:])) for a in subsets}


def submod(C):
    return max(C[tuple(x*y for x,y in zip(a,b))]+C[tuple(max(x,y) for x,y in zip(a,b))]
               -C[a]-C[b] for a in subsets for b in subsets)


def env(p,C,z):
    # Upper envelope by slopes. Track equal-mass ties separately.
    lines={}
    for a in subsets:
        d=sum(w*x for w,x in zip(p,a))
        b=sum(w*x*u for w,x,u in zip(p,a,z))-C[a]
        if d not in lines or lines[d][0]<b: lines[d]=b,[a]
        elif lines[d][0]==b: lines[d][1].append(a)
    stack=[]
    for d,(b,aa) in sorted(lines.items(),reverse=True):
        while stack:
            v,c,_,s=stack[-1]
            x=(c-b)/(v-d)
            if s is None or x>s: break
            stack.pop()
        stack.append((d,b,aa,x if stack else None))
    W=F(0)
    u=[F(0)]*4
    order=[]
    for j,(d,b,aa,x) in enumerate(stack):
        l=max(0,x) if j else 0
        r=min(1,stack[j+1][3]) if j+1<len(stack) else 1
        if r<=l: continue
        order.append((l,r,aa))
        W+=(r-l)*(b-d*(l+r)/2)
        for i,t in enumerate(aa[0]): u[i]+=(r-l)*t
    return W,u,order


def loss(p,C,z,y):
    w,v,S=env(p,C,z)
    f,u,_=env(p,C,y)
    return w-f-sum(t*a*(b-c) for t,a,b,c in zip(p,u,z,y)),sq(p,v,u)/2,sq(p,z,y)/2


def clip(p,z,c):
    avg=sum(w*x for w,x in zip(p,z))
    if c>=sum(w*max(0,x-avg) for w,x in zip(p,z)): return [avg]*len(z)
    def lo(x):
        order=sorted(zip(x,p))
        total=F(0)
        mass=F(0)
        for a,b in order:
            if mass and mass*a>=total+c: break
            total+=a*b
            mass+=b
        return (total+c)/mass
    l=lo(z)
    r=-lo([-x for x in z])
    return [min(r,max(l,x)) for x in z]


def tree(p,z,c):
    child=[]
    for i in [0,2]:
        q=p[i:i+2]
        child+=clip([x/sum(q) for x in q],z[i:i+2],c[1+i//2])
    return clip(p,child,c[0])


def check():
    rand=Random(5117)
    for _ in range(360):
        w=[F(rand.randint(1,15)) for i in O]
        p=[x/sum(w) for x in w]
        c=[F(rand.randint(0,12),100) for j in range(3)]
        C=tree_cost(p,c)
        assert submod(C)==0
        z,y=([F(rand.randint(0,40),40) for i in O] for _ in range(2))
        b=tree(p,z,c)
        W,u,S=env(p,C,z)
        assert b==u and W==sum(w*x**2 for w,x in zip(p,b))/2
        L,lo,hi=loss(p,C,z,y)
        assert lo<=L<=hi
    print("360 nested rational markets passed")
    p=[F(1,4)]*4
    price=[F(3,50)]*3
    def menu(p):
        a,b=[tree_cost(p,price,j) for j in range(2)]
        return {x:min(a[x],b[x]) for x in subsets}
    C=menu(p)
    x=lambda h:[F(1,10),F(1,2)+h,F(1,2)-h,F(9,10)]
    print("largest submodularity violation",submod(C),"switches",env(p,C,x(0))[2])
    for h in [F(1,10**j) for j in [3,4,5]]:
        L,_,hi=loss(p,C,x(h),x(-h))
        assert L>=h/20 and hi==h*h
        print("tilt",h,"copy loss",L,"ratio",float(L/hi))
    # Distinct subset masses, no equal-mass tie. Local linear algebra vs finite difference.
    p=[F(i,10000) for i in (2400,2502,2500,2598)]
    assert len(set(sum(w*v for w,v in zip(p,a)) for a in subsets))==16
    C=menu(p)
    y=x(0)
    W,u,S=env(p,C,y)
    d=[(a[2][0],b[2][0]) for a,b in zip(S,S[1:])]
    M=np.zeros((4,4))
    for a,b in d:
        v=np.array(a)-np.array(b)
        D=v*np.sqrt(np.array(p,float))
        M+=np.outer(D,D)/(v@np.array(p,float))
    eig,U=np.linalg.eigh(M)
    z=[w+F(x).limit_denominator(10**11) for w,x in zip(y,1e-7*U[:,-1]/np.sqrt(np.array(p,float)))]
    assert [j[2] for j in env(p,C,z)[2]]==[j[2] for j in S]
    L,_,hi=loss(p,C,z,y)
    print("near tie predicted local factor, rational actual",eig[-1],float(L/hi))
    assert abs(eig[-1]-float(L/hi))<1e-6


if __name__=="__main__":
    check()
