"""Full-grid reports and the identified region. Codex (GPT-6), P7-C003."""
import numpy as np
from numba import njit


@njit
def coefficients(t,y,c):
    q=(t+y)*.5
    g=(t-y)*.5
    stake=g*(c-.5*np.log(abs(g))) if g!=0. else 0.
    return .5*q+stake,.5*q,-.25*q*q-stake*q


@njit
def quote(p,h,y,c,n):
    best=-np.inf
    arg=-1
    for i in range(n):
        t=2.*i/(n-1)-1.
        u,v,w=coefficients(t,y,c)
        value=u*p+v*h+w
        if value>best:
            best=value
            arg=i
    return arg


@njit
def clip(src,dst,m,a,b,c):
    if m==0:
        return 0
    # Keep a*p+b*h+c >= 0. Use a tiny outer relaxation at the call site.
    last=src[m-1]
    old=a*last[0]+b*last[1]+c
    k=0
    for j in range(m):
        pt=src[j]
        new=a*pt[0]+b*pt[1]+c
        if (old<0.)!=(new<0.):
            t=old/(old-new)
            dst[k,0]=(1.-t)*last[0]+t*pt[0]
            dst[k,1]=(1.-t)*last[1]+t*pt[1]
            k+=1
        if new>=0.:
            dst[k,0]=pt[0]
            dst[k,1]=pt[1]
            k+=1
        last=pt
        old=new
    return k


@njit
def region(indices,bench,fees,n,tol,credit=None):
    maxpoints=n*len(indices)+8
    s=np.empty((maxpoints,2))
    z=np.empty_like(s)
    s[0,0],s[0,1]=-1.,-2.
    s[1,0],s[1,1]=1.,-2.
    s[2,0],s[2,1]=1.,2.
    s[3,0],s[3,1]=-1.,2.
    m=4
    for j in range(len(indices)):
        y,c=bench[j],fees[j]
        rep=indices[j]
        t=rep*2./(n-1)-1.
        a,b,d=coefficients(t,y,c)
        for k in range(n):
            if k==rep:
                continue
            x=k*2./(n-1)-1.
            u,v,w=coefficients(x,y,c)
            bonus=0. if credit is None else credit[j]
            m=clip(s,z,m,a-u,b-v,d-w+(b-v)*bonus+tol+1.e-12)
            if m==0:
                return 2.,-2.,3.,-3.
            s,z=z,s
    return s[:m,0].min(),s[:m,0].max(),s[:m,1].min(),s[:m,1].max()


@njit
def observed(b,p,h,bench,fees,n,tol):
    # b may contain different beliefs per decision for assumption stresses.
    m=len(p)
    mat=np.empty((m,len(fees)),dtype=np.int32)
    bounds=np.empty((m,4))
    errors=np.empty(m)
    for i in range(m):
        err=0.
        for j in range(len(fees)):
            y=bench[i,j]
            v=quote(b[i,j],h[i],y,fees[j],n)
            mat[i,j]=v
            alt=quote(p[i],h[i],y,fees[j],n)
            if alt!=v:
                A,B,D=coefficients(alt*2./(n-1)-1.,y,fees[j])
                a,f,d=coefficients(v*2./(n-1)-1.,y,fees[j])
                err=max(err,(A-a)*p[i]+(B-f)*h[i]+D-d)
        errors[i]=err
        bounds[i]=region(mat[i],bench[i],fees,n,tol)
    return mat,bounds,errors


def application(p,h,anchors,n=41,tol=0.,levels=(.25,3.),beliefs=None):
    p,h=map(lambda x:np.ascontiguousarray(x,dtype=float).reshape(-1),(p,h))
    fees=np.tile(np.array(levels,float),len(anchors))
    y=np.column_stack([np.broadcast_to(a,p.shape) for a in anchors for _ in levels])
    if beliefs is None:
        beliefs=np.repeat(p[:,None],len(fees),axis=1)
    return observed(beliefs,p,h,y,fees,n,tol)


def check(bounds,p,h):
    plo,phi,lo,hi=bounds.T
    violation=np.maximum.reduce([plo-p,p-phi,lo-h,h-hi])
    assert np.max(violation)<1.e-8, np.max(violation)


def evaluate(bounds,sign):
    plo,phi,low,high=bounds.T
    lo=np.where(sign>0,low,-high)
    hi=np.where(sign>0,high,-low)
    ok=lo<=hi
    return dict(empty=~ok,positive=ok&(lo>1.e-8),negative=ok&(hi< -1.e-8),
        interval=np.where(ok,hi-lo,np.nan),belief=np.where(ok,phi-plo,np.nan),
        strong=ok&(lo>.05),none=ok&(lo<=1.e-8)&(hi>=-1.e-8))
