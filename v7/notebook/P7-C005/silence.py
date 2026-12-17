"""Disentangle attraction to useful information from attraction to sampling noise."""
from pathlib import Path
import sys

import numpy as np
from scipy.special import gammaln
from numba import njit

from book import table
from harbor import CITIES, data, WEEKS, WEEKDAY, DURATIONS, RESERVES, TEACH


@njit(cache=True)
def assess(x,y):
    # x: replicate x station scores, y: test outcomes, ties exact for integer fits
    a,n=x.shape
    z=np.zeros(a)
    for i in range(a):
        order=np.argsort(x[i])
        l=0
        while l<n:
            r=l+1
            while r<n and x[i,order[l]]==x[i,order[r]]:
                r+=1
            for j in range(l,r):
                z[i]+=(l+r-n)*y[i,order[j]]
            l=r
        z[i]*=50./(n*(n-1))
    return z


def neutral(counts,days):
    i,j=np.triu_indices(len(counts),1)
    m=(counts[i]+counts[j]).astype(int)
    # S_m = m fair signs. E|S_m|=m P(S_(m-1)=0 or 1), parity determines which.
    sizes=np.arange(1,2*days+1)
    k=(sizes-1)//2
    l=gammaln(sizes)-gammaln(k+1)-gammaln(sizes-k)-(sizes-1)*np.log(2.)
    return np.r_[0,sizes*np.exp(l)][m].mean()*25/days


def cross(a,mask):
    x=a[:,mask].sum(1)
    y=a[:,~mask].sum(1)
    n=a.shape[1]
    z=x+y
    fit=assess(z,z)/n
    return (fit, (assess(x,y)+assess(y,x))/n,
            assess(x,x)/mask.sum(),assess(y,y)/(~mask).sum())


def test(a,p,mask,truth,future,zero):
    fit,valid,odd,even=cross(a,mask)
    same=fit>=p[0]-1e-10
    checked=valid>=p[1]-1e-10
    first=odd>=p[2]-1e-10
    second=even>=p[3]-1e-10
    gain=0*fit if zero else assess(a.sum(1),truth[None])
    best=np.maximum(gain,future)
    e=lambda x:np.mean(x)
    return dict(fit_dir=e(fit),fit_act=p[0][0],cv_dir=e(valid),cv_act=p[1][0],
                gain_dir=e(gain),gain_act=future,same=e(same),checked=e(checked),
                stable=e(first==second),simultaneous=e(first&second),
                fit_gain=e(np.where(same,gain,future)),cv_gain=e(np.where(checked,gain,future)),
                possible=e(best),overfit=e(best-np.where(same,gain,future)),
                recovery=e((checked.astype(float)-same)*(gain-future)))


def samples(y,day,s,runs):
    tr=(WEEKS<TEACH)&(WEEKDAY==day)
    te=(WEEKS>=TEACH)&(WEEKDAY==day)
    odd=(WEEKS[tr]%2==0)
    assert 2*odd.sum()==len(odd)
    fact=-y[tr].astype(float)
    act=np.abs(fact)
    p=cross(act[None],odd)
    fresh=-y[te].mean(0)
    future=assess(act.sum(0)[None],np.abs(y[te]).mean(0)[None])[0]
    lens=neutral(act.sum(0),len(odd))
    rng=np.random.default_rng(s)
    real=test(fact[None],p,odd,fresh,future,False)
    n,k=fact.shape
    for method in ('observed','station','day'):
        if method=='observed':
            x=real
            r=1
        else:
            signs=2*rng.integers(0,2,(runs,n,k if method=='station' else 1),dtype=np.int8)-1
            x=test(signs*fact,p,odd,fresh,future,True)
            r=runs
        yield dict(model=method,runs=r,fit_length=n,theory_null=lens,**x)


def process(work,c,n,runs=128):
    city=data(work,c)
    rows=[]
    for day in [True,False]:
        for slot in range(2):
            for h,d in enumerate(DURATIONS):
                for k,b in enumerate(RESERVES):
                    keys=dict(city=c,weekday=int(day),hour=6+8*slot,duration=d,reserve=b)
                    rngkey=[53442,n,int(day),slot,h,k]
                    rows.extend([dict(**keys,**row) for row in
                                 samples(city.y[:,slot,:,h,k],day,rngkey,runs)])
    table(work,c+'_silence',rows)
    print(c,len(rows),runs)


if __name__=='__main__':
    for ix,name in enumerate(sys.argv[2:] or CITIES):
        process(Path(sys.argv[1]),name,CITIES.index(name) if name in CITIES else ix+10)
