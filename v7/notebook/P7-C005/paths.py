"""Unlabeled moves (-1 for pickup). A direct simulator and an independent range encoder."""
import numpy as np


def serve(c,b,history):
    assert 0<=b<=c
    d=r=0
    for x in history:
        if x==-1:
            if b:
                d+=1
                b-=1
        elif x==1:
            if b<c:
                r+=1
                b+=1
        else:
            raise ValueError(x)
    return d,r,b


def tape(c,history):
    a=[serve(c,b,history) for b in range(c+1)]
    return np.diff(np.array(a),axis=0)*np.array([1,-1,1])


def state(k,history):
    w=[]
    lo=hi=z=0
    for x in history:
        z+=x
        if z<lo:
            lo=z
        elif z>hi:
            hi=z
        else:
            continue
        w.append(x)
        if len(w)==k:
            return tuple(w),None
    return tuple(w),z-lo


def read(c,w):
    d=w[:c].count(-1)
    r=w[:c].count(1)
    return np.array([(1,0,0)]*d+[(0,0,1)]*(c-d-r)+[(0,1,0)]*r)


def join(k,left,right):
    w,i=left
    v,j=right
    if i is None:
        return left
    span=len(w)
    a=b=0
    lo,hi=-i,span-i
    out=list(w)
    for x in v:
        if x==-1:
            a-=1
            if a>=lo:
                continue
            lo=a
        else:
            b+=1
            if b<=hi:
                continue
            hi=b
        out.append(x)
        if len(out)==k:
            return tuple(out),None
    assert j is not None
    return tuple(out),j+a-lo


def probe(k,yes,returning=False):
    # One operator can buy extensions of the history, or ask the other.
    d=0
    w=[]
    for c in range(1,k+1):
        if yes(c,d,(),0):
            w.append(-1)
            d+=1
        else:
            w.append(1)
    lo,hi=0,k-d
    while lo<hi:
        mid=(lo+hi+1)//2
        if returning:
            answer=yes(k,k-mid,(),1)
        else:
            answer=not yes(k,k-mid,(-1,)*k,0)
        if answer:
            lo=mid
        else:
            hi=mid-1
    depth=d+lo
    if depth==k or returning:
        return tuple(w[:depth]),None
    # d+1 departures would require a new minimum.
    lo,hi=0,depth
    while lo<hi:
        mid=(lo+hi)//2
        if yes(k,d,(-1,)*(mid+1),0):
            hi=mid
        else:
            lo=mid+1
    return tuple(w[:depth]),lo


def realize(w,i=None):
    lo=hi=z=0
    p=[]
    for x in w:
        if x==1:
            hi+=1
            target=hi
        else:
            lo-=1
            target=lo
        p.extend([x]*abs(target-z))
        z=target
    if i is not None:
        a=lo+i-z
        p.extend([1 if a>0 else -1]*abs(a))
    return tuple(p)
