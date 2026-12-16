"""Longitudinal and derivative diagnostics for damped review.
Codex (GPT-6), P7-C003."""
from pathlib import Path
import sys
import numpy as np
from numba import njit
from adopt import N,R,best,utility,network,spectral
from orders import profile,START
from measure import table


def common(revenue,traffic,x):
    # A fixed point on one ray, approached without any orthogonal perturbation.
    t=x[:,0].copy()
    for k in range(8000):
        q=np.minimum(R,(revenue@t)/(2.+traffic.T@(t*t)))
        if abs(t-q).max()<1.e-12:
            return t
        t+=.2*(q-t)
    return None


def derivative(t,A,L):
    if t is None:
        return np.full(5,np.nan)
    denominator=2.+L.T@(t*t)
    raw=A@t/denominator
    if abs(raw-R).min()<1.e-9:
        return np.full(5,np.nan)
    radial=((A-2.*L.T*t[:,None]*t[None,:])/denominator[:,None])*(raw<R)[:,None]
    weight=(A-L.T*t[:,None]*t[None,:])/np.maximum(2.,2.+(A@t)/R-denominator)[:,None]
    assert np.allclose(weight@t,t,atol=1.e-9)
    w=np.linalg.eigvals(weight)
    s=np.delete(w,np.argmin(abs(w-1.)))
    g=np.linalg.eigvals(radial)
    threshold=lambda v: np.min(2*(1-v.real)/(abs(1.-v)**2))
    return np.array([np.max(abs(.9+.1*s)),np.max(abs(.9+.1*g)),
                     s.real.max(),g.real.max(),min(threshold(s),threshold(g))])


@njit
def step(y,A,L,horizon,h):
    traces=np.zeros((3,128,N,3))
    x=y.copy()
    fixed=False
    for k in range(1,horizon[-1]+1):
        if not fixed:
            x[:]=y
            largest=0.
            for i in range(N):
                u=x[i].copy()
                largest=max(largest,best(x,A,L,i,False))
                y[i]+=h*(x[i]-u)
                x[i]=u
            if largest<1.e-20:
                fixed=True
        for slot in range(3):
            b=k-horizon[slot]+127
            if 0<=b<128:
                traces[slot,b]=y
    return traces


def test(k,level,angle=1.e-6,frac=.1,perron=False):
    L,c,x=profile(k)
    L*=level/5.
    A=c*L
    t=common(A,L,x)
    stats=derivative(t,A,L)
    if perron:
        x[:,0]=t
    rng=np.random.default_rng([801491,k])
    x[:,1:]=angle*rng.standard_normal((N,2))
    good=(utility(x,A,L)>1.e-12).all()
    x*=good
    z=step(x,A,L,np.array([1024,4096,16384]),frac)
    u=utility(z,A,L)
    motion=np.sqrt(((z[:,1:]-z[:,:-1])**2).sum(axis=-1).mean(axis=(1,2)))
    s=np.linalg.svd(z[:,-1],compute_uv=False)
    dr=np.sqrt((s[:,1:]**2).sum(axis=1)/N)
    return np.vstack([np.tile(stats[:,None],(1,3)),motion,dr,
        (u< -1.e-8).mean(axis=(1,2)),u.mean(axis=(1,2)),np.full(3,good)]).T


def summarize(data,tag):
    rows=[]
    crossed=data[:,:,0].max(axis=1)>1.
    radial=data[:,:,1].max(axis=1)>1.
    for which,ix in [('all',np.ones(len(data),bool)),('predicted',crossed|radial),
                     ('rest',~(crossed|radial)),('any_step',data[:,0,2]>=1)]:
        if not ix.any():
            continue
        p=data[ix]
        for date,row in zip([1024,4096,16384],p.transpose(1,0,2)):
            rows.append(dict(condition=tag,group=which,age=date,count=len(row),
                solved=np.isfinite(row[:,0]).sum(),angular=(row[:,0]>1.).sum(),
                radial=(row[:,1]>1.).sum(),accepted=row[:,9].sum(),
                move=(row[:,5]>.0001).sum(),deviate=(row[:,6]>.001).sum(),
                across=row[:,6].mean(),worst=row[:,6].max(),loss=row[:,7].mean(),
                harmed=(row[:,7]>0).sum(),gain=row[:,8].mean()))
    return rows


if __name__=='__main__':
    work=Path(sys.argv[1])
    data=np.stack([test(k,5.) for k in range(START,START+512)])
    np.save(work/'early_growth.npy',data)
    table(work,'longer',summarize(data,'existing'))
