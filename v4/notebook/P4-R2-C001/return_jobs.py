"""Recurrence of physical work from comparisons in different report languages."""
from fractions import Fraction as F
from itertools import product
from math import ceil, log, sqrt
import numpy as np
import sympy as sp

BITS = np.array(list(product((0,1),repeat=9))).reshape(-1,3,3)


def machine():
    p=sp.Matrix([[2,7,1],[1,2,7],[7,1,2]])/10
    a=sp.Matrix([[16,3,2],[3,14,4],[1,3,14]])/20
    b=sp.Matrix([[2,13,2],[13,2,2],[3,3,13],[2,2,3]])/20
    source=sp.diag(sp.Rational(1,2),sp.Rational(1,3),sp.Rational(1,6))
    c=[a*source*p**k*b.T for k in range(7)]
    for k in range(1,6):
        assert (c[k+1][:,:3]*c[1][:,:3].inv()).trace()==(p**k).trace()
    print("physical reuse on uniform starts",[(p**k).trace()/3 for k in range(1,5)])
    return p,c


def corner_range(x,eps):
    return np.where(BITS,np.minimum(1,x+eps),np.maximum(0,x-eps))


def trace_det(c,d,eps):
    corners=corner_range(c,eps)
    det_c=np.linalg.det(corners)
    if min(det_c)<=0<=max(det_c):
        return None
    coef=np.linalg.inv(corners).transpose(0,2,1)
    dl,dh=np.maximum(0,d-eps),np.minimum(1,d+eps)
    lower=np.sum(np.where(coef>=0,coef*dl,coef*dh),axis=(1,2))
    upper=np.sum(np.where(coef>=0,coef*dh,coef*dl),axis=(1,2))
    det_d=np.linalg.det(corner_range(d,eps))
    ratios=[x/y for x in (min(det_d),max(det_d)) for y in (min(det_c),max(det_c))]
    return (min(lower),max(upper)),(min(ratios),max(ratios))


def power3(trace,det):
    x,y=trace[0]-1,trace[1]-1
    values=[]
    for d in det:
        points=[x,y]
        if d>=0:
            points.extend(t for t in (-sqrt(d),sqrt(d)) if x<=t<=y)
        values.extend((1+s**3-3*s*d)/3 for s in points)
    return max(0,min(values)),min(1,max(values))


def finite(c):
    rng=np.random.default_rng(19071)
    true=[np.array(c[k],dtype=float).reshape(-1) for k in (1,2,4)]
    counts=[np.zeros(12,dtype=int) for _ in true]
    looks=[2**k for k in (9,11,13,15,17,19,21,23)]
    direct=0
    prev=0
    for n in looks:
        for row,p in zip(counts,true):
            row+=rng.multinomial(n-prev,p)
        direct+=rng.binomial(n-prev,.436)
        prev=n
        # 36 report cells and one direct readout across all eight looks.
        eps=sqrt(log(2*37*len(looks)/.05)/(2*n))
        low_direct=direct/n-eps
        a,b,d=[(x/n).reshape(3,4)[:,:3] for x in counts]
        adj,target=trace_det(a,b,eps),trace_det(a,d,eps)
        legacy=power3(*adj) if adj else (0,1)
        new=(max(0,target[0][0]/3),min(1,target[0][1]/3)) if target else (0,1)
        print(f"n={n} direct_lower={low_direct:.5f} two_lag_power=[{legacy[0]:.5f},{legacy[1]:.5f}] "
              f"targeted=[{new[0]:.5f},{new[1]:.5f}]")


def triple(p,theta,slopes,means,lags):
    law={}
    for y in product((0,1),repeat=3):
        prob=F(0)
        for h in product((0,1),repeat=3):
            hp=p if h[0] else 1-p
            for i,g in enumerate(lags):
                ph=p+theta**g*(h[i]-p)
                hp*=ph if h[i+1] else 1-ph
            for x,t,m,a in zip(h,y,means,slopes):
                py=m+a*(x-p)
                hp*=py if t else 1-py
            prob+=hp
        law[y]=prob
    assert sum(law.values())==1
    return law


def centered(law,subset):
    means=[sum(v*y[i] for y,v in law.items()) for i in range(3)]
    val=F(0)
    for y,v in law.items():
        for i in subset:
            v*=y[i]-means[i]
        val+=v
    return val


def information(law0,law1):
    return sum((a-b)**2/(a+b) for a,b in zip(law0,law1) if a+b)/8


def second_job():
    theta=F(2,5)
    probs=F(1,2),F(1,5)
    means=F(1,2),F(9,20),F(1,2)
    reuse=[1-2*(1-theta)*p*(1-p) for p in probs]
    print("stationary reuse, two pair-equivalent worlds",reuse)
    for lags in ((1,1),(0,1),(0,0)):
        laws=[]
        for p,scale in zip(probs,(1,F(5,4))):
            slopes=[s*scale for s in (F(2,5),F(3,10),F(2,5))]
            law=triple(p,theta,slopes,means,lags)
            pairs=[centered(law,inds) for inds in ((0,1),(1,2),(0,2))]
            c=pairs[0]*pairs[1]*pairs[2]
            t=centered(law,(0,1,2))
            assert 1/(4+t*t/c)==p*(1-p)
            laws.append(law)
        for inds in ((0,1),(1,2),(0,2)):
            assert centered(laws[0],inds)==centered(laws[1],inds)
        keys=list(laws[0])
        raw,other=([law[y] for y in keys] for law in laws)
        full=information(raw,other)
        functions=[]
        for mask in range(1,128):  # complements have identical value
            a=sum(v for j,v in enumerate(raw) if mask>>j&1)
            b=sum(v for j,v in enumerate(other) if mask>>j&1)
            functions.append((information((a,1-a),(b,1-b)),mask))
        best,mask=max(functions)
        gain=(reuse[1]-reuse[0])**2/2
        print("lags",lags,"full gain",float(gain*full),"best bit gain",float(gain*best),
              "bit event",[keys[j] for j in range(8) if mask>>j&1],
              "uses for .001 receipt fee",ceil(F(1,1000)/(gain*full)),ceil(F(1,1000)/(gain*best)))


if __name__=="__main__":
    _,tables=machine()
    finite(tables)
    second_job()
