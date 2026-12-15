"""Verify the exact real function on a line of test messages.

All input arrays are binary floating point interpreted as rational numbers.
Maintain dyadic coefficients and rational endpoints at each hidden layer.
"""
from fractions import Fraction as Q
import numpy as np

def dyadic(x):
    x=np.asarray(x)
    pairs=[float(z).as_integer_ratio() for z in x.flat]
    scale=max(q for p,q in pairs)
    return np.array([p*(scale//q) for p,q in pairs],dtype=object).reshape(x.shape),scale

def affine(x,w,b):
    t,h=x
    u,i=w
    v,j=b
    scale=h*i
    prod=t@u
    if scale>=j:
        prod[0]+=v.reshape(-1)*(scale//j)
    else:
        prod*=j//scale
        prod[0]+=v.reshape(-1)
        scale=j
    return prod,scale

def cat(x,y,add=False):
    t,h=x
    u,i=y
    s=max(h,i)
    a,b=t*(s//h),u*(s//i)
    return (a+b if add else np.hstack((a,b))),s

def rectify(x,lo,hi):
    m,k=x
    roots={lo,hi}
    for a,b in zip(*m):
        if b:
            t=Q(-a,b)
            if lo<t<hi:
                roots.add(t)
    pts=sorted(roots)
    for a,b in zip(pts,pts[1:]):
        mid=(a+b)/2
        keep=(m[0]*mid.denominator+m[1]*mid.numerator)>0
        yield (m*keep,k),a,b

def value(x,t):
    m,k=x
    return Q(m[0,0]*t.denominator+m[1,0]*t.numerator,k*t.denominator)

def constant(x):
    return dyadic(np.stack([x,np.zeros_like(x)]))

class Network:
    def __init__(self,weights):
        self.p=list(map(dyadic,weights))
    def fixed(self,x,i):
        m,k=affine(x,*self.p[i:i+2])
        assert not m[1].any()
        return affine((np.maximum(m,0),k),*self.p[i+2:i+4])
    def pieces(self,x,i,lo,hi):
        h=affine(x,*self.p[i:i+2])
        for y,l,u in rectify(h,lo,hi):
            yield affine(y,*self.p[i+2:i+4]),l,u
    def path(self,base,query,lo,hi,add):
        if add:
            yield from self.pieces(cat(base,query,True),0,lo,hi)
        else:
            for h,s,t in self.pieces(query,0,lo,hi):
                yield from self.pieces(cat(base,h),4,s,t)
    def verify(self,base,query,want,add=False,radius=Q(6,25)):
        best=None
        count=0
        anchor=None
        edge=-radius
        for h,s,t in self.path(base,query,-radius,radius,add):
            for z,l,u in self.pieces(h,8,s,t):
                assert l==edge
                a,b=value(z,l),value(z,u)
                assert anchor is None or a==anchor
                edge,anchor=u,b
                margin=min(a,b) if want else -max(a,b)
                best=margin if best is None else min(best,margin)
                count+=1
        assert edge==radius
        return best,count
