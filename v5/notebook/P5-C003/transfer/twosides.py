"""Threshold-free joint decoder for opposite opening judgments (T180)."""
from functools import cache
from fractions import Fraction as F
import numpy as np


@cache
def slopes(m,h):
    """Descending priorities, m items left and h further turns."""
    if h<=1:
        return (F(m+h,m),)*m
    if m==2:
        return (F(1),F(1))
    prev=(F(0),)+slopes(m-2,h-2)
    v=[F(2,m)]
    for d in range(2,m+1):
        x=(d-1)*prev[d-2]
        if d<m:
            x+=(m-d)*prev[d-1]
        v.append((2+x)/m)
    return tuple(v)


def lower(x,lam):
    order=np.argsort(x)
    n=len(order)
    # fraction of each gap below the midpoint median
    alpha=np.clip((n+1)/2-np.arange(1,n),0,1)
    z=np.r_[0,np.cumsum(np.diff(x[order])*alpha/lam)]
    out=np.empty(n)
    out[order]=z-z[-1]
    return out


def decode(a,b,lam):
    return lower(a,lam)-lower(b,lam)


def report(w,lam):
    order=np.argsort(w)
    out=np.empty(len(w))
    out[order]=np.r_[0,np.cumsum(np.diff(w[order])*lam)]
    return out


def check():
    rng=np.random.default_rng(192243)
    worst=0
    total=0
    for m in range(1,49):
        for h in range(m+1):
            v=slopes(m,h)
            assert all(0<y<=2 and y>=min(1,F(2*d,m)) for d,y in enumerate(v,1))
            assert list(v)==sorted(v)
            lam=np.array(v[::-1],float)
            for _ in range(8):
                w=rng.integers(-3,4,m+1).astype(float)
                a,b=report(w,lam),report(-w,lam)
                assert np.ptp(w-decode(a,b,lam))<1.e-12
                e,f=rng.normal(size=(2,m+1))*rng.uniform(.01,5.)
                err=np.ptp(decode(a+e,b+f,lam)-w)
                worst=max(worst,err/max(np.ptp(e),np.ptp(f)))
                total+=1
    assert worst<=2+1.e-12
    print("tested, largest joint amplification",total,worst)
    for m in (4,8,16,128,1024):
        lam=np.array(slopes(m,2)[::-1],float)
        w=np.arange(m+1,dtype=float)
        z=w.copy()
        z[0]-=1.
        z[-1]+=1.
        ratio=np.ptp(z-w)/np.ptp(report(z,lam)-report(w,lam))
        assert abs(ratio-2*m/(m+3))<1.e-10
        print(m+1,(m/2),ratio)
    from run import problem
    g=problem("count")
    lam=np.array(slopes(8,7)[::-1],float)
    values=rng.normal(size=(9,32))
    q,_=g.solve(g.cells@np.column_stack([values,-values]))
    front=q[g.row[0]]
    err=max(np.ptp(w-decode(a,b,lam))
            for w,a,b in zip(values.T,front.T[:32],front.T[32:]))
    print("board",lam,err)
    assert err<1.e-12


if __name__=="__main__":
    check()
