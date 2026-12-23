"""Conservative premium bounds within the two-premium model.
Assumes an exact common latent law across externally assigned tariffs.
"""
import numpy as np
from itertools import product
from hull import possible


def prices(grid,quotes,tick):
    """Outer mean and variance boxes on each price curve."""
    diff=np.diff(grid)
    if np.min(diff)<=0:raise ValueError('order')
    a=grid[0]
    length=grid[-1]-a
    x=(grid[1:-1]-a)/length
    q=quotes[...,1:-1]
    lo,hi=possible(x,(q-tick/2)/length,(q+tick/2)/length)
    area=2*np.trapezoid(quotes,x=grid,axis=-1)
    error=diff.max()**2/4+tick*length
    return (a+length*lo,a+length*hi,np.maximum(0,area-error),area+error)


def coefficient(b,l,u,upper):
    """Feasible slope range for all strips l_i <= a+b_i y <= u_i."""
    i,j=np.triu_indices(b.shape[-1],1)
    gap=b[...,j]-b[...,i]
    if np.min(gap)<=0:raise ValueError('need increasing tariffs')
    yl=np.maximum(0,((l[...,j]-u[...,i])/gap).max(-1))
    yh=np.minimum(upper,((u[...,j]-l[...,i])/gap).min(-1))
    return yl,yh


def limits(b,grid,quotes,tick,meter=None):
    """Bounds on h0 across all slope orientations. If the news can be
    entirely uninformative, return full support. Rounding is in raw units.
    """
    tol=1e-9
    lo,hi,v,u=prices(grid,quotes,tick)
    if meter is not None:
        shift,b,tau=meter
        lo,hi=lo-shift-tau,hi-shift+tau
        v,u=np.maximum(0,np.sqrt(v)-tau)**2,(np.sqrt(u)+tau)**2
        order=b.argsort(1)
        lo,hi,v,u,b=[np.take_along_axis(r,order,axis=1) for r in [lo,hi,v,u,b]]
    ok=(lo<=hi+tol).all(1)
    pl,ph=coefficient(b,lo,hi,1.)
    ok&=(pl<=ph+tol)
    out_lo=np.full(len(b),np.inf)
    out_hi=np.full(len(b),-np.inf)
    for signs in product([False,True],repeat=b.shape[1]):
        # z_i=(b_i+k)*sd(P), y=sd(P). The sign of z_i is unknown.
        sl=np.where(signs,np.sqrt(v),-np.sqrt(u))
        sh=np.where(signs,np.sqrt(u),-np.sqrt(v))
        yl,yh=coefficient(b,sl,sh,.5)
        live=(yl<=yh+tol)&ok
        if not live.any():continue
        weak=yl<=tol
        # m_i = h0 + z_i*p/y. Treat numerator, p and y separately.
        r0=pl/np.maximum(tol,yh)
        r1=ph/np.maximum(tol,yl)
        product_lo=np.minimum(sl*r0[:,None],sl*r1[:,None])
        product_hi=np.maximum(sh*r0[:,None],sh*r1[:,None])
        cut_lo=np.maximum((lo-product_hi).max(1),grid[0])
        cut_hi=np.minimum((hi-product_lo).min(1),grid[-1])
        cut_lo=np.where(weak,grid[0],cut_lo)
        cut_hi=np.where(weak,grid[-1],cut_hi)
        live&=cut_lo<=cut_hi+tol
        out_lo=np.where(live,np.minimum(out_lo,cut_lo),out_lo)
        out_hi=np.where(live,np.maximum(out_hi,cut_hi),out_hi)
    return out_lo,out_hi,lo,hi


def apply(c,grid,quotes,tick,check=False,meter=None):
    l,h,u,v=limits(c['b'],grid,quotes,tick,meter)
    true=c['h']
    good=l<=h+1e-8
    safe=(l<true+1e-7)&(h>true-1e-7)&good
    if check: assert safe.all(),(l,h,true)
    act=good&((l>.10+1e-7)|(h<.10-1e-7))
    right=((l>.10)==(true>.10))&act
    narrow=good&(h-l<.10)
    return dict(reject=(~good).mean(),width=np.where(good,h-l,grid[-1]-grid[0]).mean(),
                cover=safe.mean(),narrow=narrow.mean(),sell=act.mean(),right=right.mean(),
                wrong=(act&~right).mean(),outside=(good&~safe).mean(),
                high=(v[:,2]-u[:,2]).mean(),middle=(v[:,1]-u[:,1]).mean())
