"""A fully informed benchmark with private optima and binding mutual commitments."""
from functools import lru_cache
import numpy as np
from scipy.optimize import brentq
from harbor import *
from league import table

GRID = np.linspace(0.,1.,10001)
LARGE = np.array([2,10])
RATE2 = (1-EARLY)*P/2


def profile(r,c,x):
    p = r*x
    gross = RATE/r*(c/N*binom.sf(c-1,N,p)+p*binom.cdf(c-2,N-1,p))
    f = RATE/P if p==0 else gross/(P*x)
    margin = RATE*binom.cdf(c-1,N-1,p)-P*x
    return gross-P*x*x/2,f,margin


@lru_cache(None)
def bounds(r,c,d):
    def f(x):
        return profile(r,c,x)[1]
    n=brentq(lambda x:f(x)-x,0.,1.,xtol=1.e-14)
    s=brentq(lambda x:profile(r,c,x)[2],0.,1.,xtol=1.e-14)
    l=brentq(lambda x:f(x)-x-d,0.,1.,xtol=1.e-14)
    u=brentq(lambda x:f(x)-x+d,0.,1.,xtol=1.e-14)
    return s,n,l,u


@lru_cache(None)
def profile_grid(r,c):
    return capacity(r,c,GRID)


@lru_cache(None)
def choices(r,c,d):
    s,n,l,u=bounds(r,c,d)
    fee=RATE2*d*d
    _,v,_,net=profile_grid(r,c)
    a=abs(v-GRID)<=d
    b=(abs(n-GRID)>=d)&(~a)
    # b all edit, a none edit, others mix.
    z=np.where(a,GRID,np.where(b,n,GRID+d*np.sign(v-GRID)))
    # Solve f(w)=z on the mixed portion. Never ask this outside the mixed region.
    w=GRID.copy()
    w[b]=n
    h=(~b)&(~a)
    lo=np.minimum(GRID[h],z[h])
    hi=np.maximum(GRID[h],z[h])
    for j in range(42):
        mid=(lo+hi)/2
        ok=capacity(r,c,mid)[1]<z[h]
        lo=np.where(ok,lo,mid)
        hi=np.where(ok,mid,hi)
    w[h]=(lo+hi)/2
    q=b.astype(float)
    q[h]=(w[h]-GRID[h])/(z[h]-GRID[h])
    y=capacity(r,c,w)[1]
    # value for a lone owner, facing the new population.
    benefit=RATE2*((y-GRID)**2-(y-z)**2)-fee
    assert np.all((q>=0)&(q<=1))
    assert np.max(abs(benefit[h]),initial=0)<1.e-12
    assert np.min(benefit[b],initial=0)>-1.e-12
    assert np.max((RATE2*(y-GRID)**2-fee)[a],initial=0)<1.e-12
    assert np.max(abs(w-(1-q)*GRID-q*z))<1.e-14
    assert np.max(abs(y[~a]-z[~a]),initial=0)<1.e-12
    cash=EARLY*net+(1-EARLY)*(P*GRID*y-P/2*GRID**2)+q*benefit
    # Check against population income including price dispersion.
    alt=EARLY*net+(1-EARLY)*(P*w*y-P/2*(w*w+(z-GRID)**2*q*(1-q)))-fee*q
    assert np.max(abs(cash-alt))<1.e-12
    # A universal binding schedule with the same effort. It can be declined.
    pact=EARLY*net+(1-EARLY)*profile(r,c,s)[0]-fee
    return np.stack([cash,q,w,q*benefit,net,pact,np.maximum(pact,net)],axis=-1)


def critical(r,c):
    s,n= bounds(r,c,.01)[:2]
    def difference(d):
        _,_,l,_=bounds(r,c,d)
        return profile(r,c,l)[0]-(EARLY*profile(r,c,s)[0]+(1-EARLY)*profile(r,c,n)[0]-RATE2*d*d)
    z=brentq(difference,0.,n-s,xtol=1.e-14)
    _,_,l,_=bounds(r,c,z)
    return dict(r=r,c=c,s=s,n=n,d=z,fee=RATE2*z*z,after=l,
                block=RATE2*(profile(r,c,s)[1]-s)**2)


def continuum(r,d):
    # The two mixed intervals cannot be optimal. See equilibrium.md.
    assert r==.16 and .03<=d<=.17
    low,high=[bounds(r,c,d) for c in LARGE]
    assert high[1]-low[1]>2*d and (1-3*EARLY)*low[1]>(1-EARLY)*d
    def value(c,x):
        s,n,l,u=bounds(r,c,d)
        old,f,_=profile(r,c,x)
        if l-1.e-12<=x<=u+1.e-12:
            return old
        if abs(x-n)>=d-1.e-12:
            return EARLY*old+(1-EARLY)*profile(r,c,n)[0]-RATE2*d*d
        return EARLY*old+(1-EARLY)*P*(x*x/2+x*d*np.sign(f-x))
    def peak(a,b,weights):
        return np.clip(brentq(lambda x:sum(w*profile(r,c,x)[2]
                for w,c in zip(weights,LARGE)),0,1),a,b)
    candidates=[]
    for s,n,l,u in (low,high):
        candidates.extend([l,u,n-d,n+d])
    candidates.extend([0.,1.,peak(0.,1.,(1.,1.)),peak(low[2],low[3],(1.,EARLY)),
                       peak(high[2],high[3],(EARLY,1.))])
    return sorted([(sum(value(c,x) for c in LARGE)/2,x) for x in set(candidates)],reverse=True)


@lru_cache(None)
def pair(r,d):
    a,b=[choices(r,c,d) for c in LARGE]
    k=((a[:,0]+b[:,0])/2).argmax()
    return dict(r=r,d=d,fee=RATE2*d*d,start=GRID[k],small=a[k,2],large=b[k,2],
                q1=a[k,1],q2=b[k,1],best=(a[k,0]+b[k,0])/2,
                lock=((a[:,4]+b[:,4])/2).max(),pact=((a[:,6]+b[:,6])/2).max())


def audit(dest):
    p=[]
    for r in [.16,.32]:
        row=critical(r,4)
        a,b=row['s'],row['n']
        d=np.sqrt(FEE/RATE2)
        assert b-a>d
        fallback=profile(r,4,a)[0]
        nash=EARLY*fallback+(1-EARLY)*profile(r,4,b)[0]-FEE
        p.append(dict(**row,lone=RATE2*(b-a)**2-FEE,ban=fallback-nash))
    table(dest,'thresholds',p)
    table(dest,'paired', [pair(r,d) for r in [.16,.32] for d in [.05,.09,.14,.17]])
    check=[]
    for d in [.05,.09,.14,.17]:
        res=continuum(.16,d)
        gain,x=res[0]
        s=c=0
        for z in LARGE:
            _,n,l,u=bounds(.16,z,d)
            s+=int(l-1.e-10<=x<=u+1.e-10)
            c+=int(abs(x-n)>=d-1.e-10)
        assert s==1 and c==1
        check.append(dict(d=d,x=x,gain=gain,
             other=max(v for v,w in res if abs(w-x)>.15),gap=gain-pair(.16,d)['best']))
    table(dest,'peaks',check)


if __name__=='__main__':
    dest=ROOT/'tables'
    dest.mkdir(exist_ok=True)
    audit(dest)
