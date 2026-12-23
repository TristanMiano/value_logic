"""Sharp inversion of interval-valued review bids. P7-C012 / Codex GPT-6.
The prior is unknown. A law for the conditional value on [0,1] is allowed.
For other units divide thresholds and hinge prices by the same upper bound.
"""
from itertools import combinations
from functools import lru_cache
import numpy as np


@lru_cache(None)
def _indices(t):
    n=len(t)
    a,c,b=np.array(list(combinations(range(n),3)),int).T
    x=np.asarray(t)
    p=(x[b]-x[c])/(x[b]-x[a])
    return a,c,b,p,x[a],x[b]


def possible(t,lo,hi):
    """Thresholds strictly inside (0,1), common grid, row per respondent.
    Lower greater than upper means no single compatible prior. Estimates
    within 1e-10 should be interpreted with floating-point tolerance.
    """
    x=np.r_[0.,t,1.]
    if not np.all(np.diff(x)>0) or len(x)<3:raise ValueError('invalid grid')
    l,u=np.broadcast_arrays(lo,hi)
    if l.shape[-1]!=len(t):raise ValueError('interval count')
    if not np.isfinite(l).all() or not np.isfinite(u).all():raise ValueError('nonfinite')
    l=l.clip(min=0)
    ok=(l<=u).all(-1)
    pad=np.zeros_like(l[...,:1])
    l=np.concatenate([pad,l,pad],-1)
    u=np.concatenate([pad,u,pad],-1)
    a,c,b,p,left,right=_indices(tuple(x))
    # Mirror p with the independently computed fraction to minimize cancellation.
    other=(x[c]-x[a])/(x[b]-x[a])
    d=l[...,c]-p*u[...,a]-other*u[...,b]
    cut=d>2e-14
    low=np.where(cut,left+d/p,0).max(-1)
    high=np.where(cut,right-d/other,1).min(-1)
    return np.where(ok,low,1.),np.where(ok,high,0.)


def witness(t,lo,hi,mean,tol=1e-9):
    """Weights on [0,*t,1] obtained directly from upper call strikes."""
    x=np.r_[0.,t,1.]
    l,u=np.r_[0.,lo,0.].clip(min=0),np.r_[0.,hi,0.]
    h=u+np.maximum(mean-x,0.)
    keep=[]
    for j in range(len(x)):
        while len(keep)>1:
            a,b=keep[-2:]
            if (h[b]-h[a])*(x[j]-x[b])<=(h[j]-h[b])*(x[b]-x[a]):break
            keep.pop()
        keep.append(j)
    y=np.interp(x,x[keep],h[keep])
    slope=np.diff(y)/np.diff(x)
    law=np.diff(np.r_[-1.,slope,0.])
    values=np.maximum(x[None,:]-x[:,None],0.)@law-np.maximum(mean-x,0.)
    if (np.any(l>values+tol) or np.any(u<values-tol) or np.min(law)<-tol
        or abs(law@x-mean)>tol or not -tol<=mean<=1+tol):
        raise ValueError('infeasible witness')
    return law


def direct(t,lo,hi):
    """Independent LP per candidate mean cell. For tests only."""
    from scipy.optimize import linprog
    x=np.r_[0.,t,1.]
    q=np.maximum(x[None,:]-t[:,None],0)
    ans=[]
    for left,right in zip(x,x[1:]):
        # On this mean cell, the normalization term is linear in the mass.
        use=q-(left>=t[:,None])*(x[None,:]-t[:,None])
        mat=np.vstack([use,-use,x,-x])
        rhs=np.r_[hi,-lo,right,-left]
        for direction in (1,-1):
            sol=linprog(direction*x,mat,rhs,np.ones((1,len(x))),[1.],method='highs')
            if sol.success:ans.append(sol.fun*direction)
            elif sol.status!=2:raise RuntimeError(sol.message)
    return (min(ans),max(ans)) if ans else (1.,0.)


def check():
    rng=np.random.default_rng(771908)
    t=np.array([.25,.5,.75])
    for err,expected in [(0,(.41,.59)),(.01,(.37,.63))]:
        y=np.array([0.,.08,0.])
        assert np.allclose(possible(t,y-err,y+err),expected)
    good=bad=0
    for i in range(256):
        # Binary-fraction thresholds prevent spurious positive differences
        # at very close repeated points in random unit tests.
        t=np.sort(rng.choice(np.arange(1,64),size=i%7+2,replace=False))/64
        z=rng.random(11)
        v=np.maximum(z[:,None]-t,0).mean(0)-np.maximum(z.mean()-t,0)
        if i%3==0:v=rng.uniform(.001,.17,len(t))
        e=rng.uniform(.002,.013,len(t)) if i%2 else 0.
        l,h=np.maximum(0.,v-e),np.maximum(0.,v+e)
        a,b=possible(t,l,h)
        p,q=direct(t,l,h)
        assert (a>b+1e-9)==(p>q+1e-9)
        if p<=q+1e-9:
            good+=1
            assert abs(p-a)+abs(q-b)<1e-7
            for k in (a,b,(a+b)/2):
                witness(t,l,h,k)
        else:bad+=1
    for i in range(1,81):
        H=i/320
        s=np.sqrt(1-4*H)*rng.random()
        p=(1-s)/2
        x=np.array([0.,p,.5,1-p,1.])
        def tent(a):
            return H*np.minimum(x/a,(1-x)/(1-a))
        assert abs(np.max(abs(tent(p)-tent(1-p)))-2*H*s/(1+s))<1e-10
    print(good,'feasible,',bad,'rejected; 80 sharp noisy-curve witnesses')


if __name__=='__main__': check()
