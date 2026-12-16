"""Sensitivity of selection to scarce slots, independent fees and the right to defer."""
from pathlib import Path
import sys
import numpy as np
from numba import njit
from succession import group, path, KEYS, law, loss, summarize
from school import save


@njit
def prefix(x,y):
    """Best sum of squared deviations on every prefix, with the default available."""
    low = x-np.abs(x-y)
    high = x+np.abs(x-y)
    cuts = np.unique(np.clip(np.concatenate((np.array([0.,1.]),low,high)),0.,1.))
    best = np.full(len(x)+1,np.inf)
    best[0] = 0.
    for j in range(1,len(cuts)):
        z = (cuts[j-1]+cuts[j])/2
        a,b,c = 0.,0.,0.
        for i in range(len(x)):
            if low[i]<z<high[i]:
                a += 1.
                b += x[i]
                c += x[i]**2
            else:
                c += (x[i]-y[i])**2
            t = min(cuts[j],max(cuts[j-1],b/a)) if a else 0.
            v = c-2*t*b+t*t*a
            if v<best[i+1]:
                best[i+1] = v
    return np.maximum(0.,best)


def conditional(x,y):
    out = []
    for u,v in zip(x,y):
        order = np.argsort(u)
        a,b = u[order],v[order]
        left = prefix(a,b)
        right = prefix(a[::-1].copy(),b[::-1].copy())
        out.append(.5*np.min(left+right[::-1])/len(a))
    return np.array(out)


def phi(x,p):
    if p=="high":
        return x*x*x/3.
    if p=="low":
        return x*x-x*x*x/3.
    return .5*x*x


def cdf(x,p):
    if p=="high":
        return x*x
    if p=="low":
        return 2*x-x*x
    return x


def distortion(x,p):
    u = np.sort(x,axis=1)
    n = u.shape[1]
    j = np.arange(1,n)
    prefix = np.cumsum(u,axis=1)
    first = phi(prefix[:,:-1]/j,p)*j
    second = phi((prefix[:,-1:]-prefix[:,:-1])/(n-j),p)*(n-j)
    return phi(x,p).mean(1)-np.max(first+second,axis=1)/n


def opportunity(x,y,p):
    return (phi(x,p)-phi(y,p)-(x-y)*cdf(y,p)).mean(1)


def sensitivity(x,y,m,n,r):
    K = loss(x,y)
    a,b = loss(x,m[:,1]),loss(y,n[:,1])
    ax,by = conditional(x,y),conditional(y,x)
    assert np.all(ax <= a+1.e-10) and np.all(by <= b+1.e-10)
    assert np.allclose(distortion(x,"flat"),a,atol=1.e-10,rtol=0)
    assert np.allclose(distortion(y,"flat"),b,atol=1.e-10,rtol=0)
    def case(label,dx=a,dy=b,kx=K,ky=K,f=.02*K,cap=K,extra=0,size=32,mu=.02):
        tx = np.clip((np.minimum(kx,dx+f)-extra)/cap,0,1)
        ty = np.clip(np.minimum(ky,dy+f)/cap,0,1)
        p = law(tx[:,None],ty[:,None],size,mu)
        return dict(variant=label,**summarize(dict(X=tx,Y=ty,delta=tx-ty,**p)))
    yield case("reference")
    yield case("defer",ax,by)
    yield case("free",f=0.)
    for ratio in (.1,.25,.5,1.):
        yield case(f"premium_{ratio}",extra=K*ratio)
        yield case(f"instruction_{ratio}",f=K*ratio)
    for ratio in (.1,10.,100.):
        yield case(f"tariff_{ratio}",cap=ratio*K)
    for ceiling in (.00001,.0001,.001,.01):
        yield case(f"absolute_{ceiling}",cap=ceiling,f=ceiling*.02)
    for z in (8,128):
        yield case(f"size_{z}",size=z)
    for u in (.002,.1,.5):
        yield case(f"mutation_{u}",mu=u)
    for p in ("high","low"):
        kx,ky = opportunity(x,y,p),opportunity(y,x,p)
        yield case(p,distortion(x,p),distortion(y,p),kx,ky)
        yield case(p+"_no_program",np.inf,np.inf,kx,ky)
    # Information on actual outcomes of the fixed options is blended with sponsor prices.
    if r is not None:
        for alpha in (.1,.25,.5,.75,.9,1.):
            u,v = (1-alpha)*x+alpha*r,(1-alpha)*y+alpha*r
            yield case(f"credit_{alpha}",
                       loss(u,m[:,1])-loss(u,x),loss(v,n[:,1])-loss(v,y),
                       loss(u,y)-loss(u,x),loss(v,x)-loss(v,y))


def run(work,out):
    rows = []
    for site in KEYS:
        with np.load(path(work,site,16)) as f:
            state = dict(f.items())
        for role in ("mid","quiet","across"):
            rows.extend(dict(site=site,role=role,**line) for line in sensitivity(*group(state,role)))
    save(out/"policy_cost.csv",rows)


if __name__=="__main__":
    run(Path(sys.argv[1]),Path(sys.argv[2]))
