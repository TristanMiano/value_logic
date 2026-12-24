"""A buyer who can keep changing its source of judgment. Codex (GPT-6).

Conditional costs evaluated on the actual rounded policy give an upper bound.
More informative likelihood-ratio increments give the lower bound. No simulation.
"""
import sys
from pathlib import Path
from functools import lru_cache
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.special import ndtr
from scipy.stats import binom
from scipy.signal import fftconvolve
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'ring'))
from first import dump

# For h=-, h=+ respectively. Yes is index 0.
TEACH={'A':(.5,.9999),'B':(.14,.86),'M':(.0001,.5),'P':(.25,.75)}
FEE=.04
W=.20
BOUND=12.

def normalmass(cut,mean,sd):
    z=(cut-mean)/sd
    l,r=z[:-1],z[1:]
    return np.where(l>0,ndtr(-l)-ndtr(-r),ndtr(r)-ndtr(l))

def split(pminus,pplus,x,delta):
    # Mass of the tilted experiment on each side of a log-odds cell.
    a=np.exp(x)
    b=np.exp(x+delta)
    d=2*np.sinh(delta)
    left=(b*pminus-pplus/b)/d
    right=(pplus/a-a*pminus)/d
    assert min(np.min(left),np.min(right))>-1e-11
    return np.maximum(0,left),np.maximum(0,right)

@lru_cache(maxsize=4096)
def normal(t,unit):
    r=1/(3+t)
    sd=np.sqrt(r)
    delta=1./unit
    m=int(np.ceil((10*sd+r)/delta))
    x=np.arange(-m,m+1)*delta
    probs=[normalmass(x,h*r,sd) for h in (-1,1)]
    l,u=split(*probs,x[:-1],delta)
    tilt=np.r_[l,0]+np.r_[0,u]
    for h in [-1,1]:
        assert abs(np.exp(h*x)@tilt-1)<2e-10
    # Implementable policy rounds each observed half log likelihood.
    bins=np.r_[-np.inf,x[:-1]+delta/2,np.inf]
    real=np.stack([normalmass(bins,h*r,sd) for h in (-1,1)])
    assert np.max(abs(real.sum(-1)-1))<1e-12
    return tilt,real,m

def advice(label,unit,s):
    p=np.array(TEACH[label])
    qty=[]
    for a in (p,1-p):
        shift=np.log(a[1]/a[0])/2
        j=int(np.floor(shift*unit))
        v,w=split(a[0],a[1],j/unit,1./unit)
        assert abs(v*np.exp(j/unit)+w*np.exp((j+1)/unit)-a[1])<1e-11
        assert abs(v*np.exp(-j/unit)+w*np.exp(-(j+1)/unit)-a[0])<1e-11
        ii=np.arange(len(s))
        # Lower is zero outside. Upper clamps the index, including outside.
        lo=np.minimum(np.maximum(0,ii+j),len(s)-1)
        hi=np.minimum(np.maximum(0,ii+j+1),len(s)-1)
        active=(ii+j>=0)&(ii+j<len(s))
        active2=(ii+j+1>=0)&(ii+j+1<len(s))
        near=np.clip(ii+int(np.rint(shift*unit)),0,len(s)-1)
        qty.append((a,lo,hi,v*active,w*active2,near))
    return qty

def free_step(x,y,t,unit):
    # x is a likelihood-weighted lower risk (j,s),
    # y is a policy's actual conditional cost by component (fees/error,h,j,s).
    tilt,real,m=normal(t,unit)
    lower=fftconvolve(x,tilt[None,::-1],mode='same',axes=-1)
    ext=np.pad(y,((0,0),(0,0),(0,0),(m,m)),mode='edge')
    upper=fftconvolve(ext,real[None,:,None,::-1],mode='valid',axes=-1)
    return lower,upper

def solve(n,unit,offer,scale=1./.49,fee=FEE,trace=False):
    # scale=1 uses a single row. A fee of .1n or more can never improve
    # the remaining value, since guessing for the rest costs at most .1n.
    assert fee>0 and scale>=1.
    count=1 if scale==1. else max(0,int(np.ceil(np.log(.1*n/fee)/np.log(scale))))
    rows=count+int(scale>1.)
    if not offer:
        count=0
        rows=1
    prices=fee*scale**np.arange(count)
    m=int(BOUND*unit)
    s=np.arange(-m,m+1)/unit
    opts={k:advice(k,unit,s) for k in offer}
    x=np.zeros((rows,len(s)))
    y=np.zeros((2,2,rows,len(s)))
    loss=(W/2)*np.exp(-abs(s))
    cash=prices[:,None]*np.cosh(s)
    err=W*np.stack([s>0,s<0]).astype(float)
    err[:,m]=W/2
    nxt=slice(1,None) if scale>1. else slice(None)
    path=[]
    for t in range(n,0,-1):
        a,b=free_step(x,y,t,unit)
        # Stop or continue, preserving current information regardless of action.
        choice=np.zeros((rows,len(s)),dtype='i1')
        for who,k in enumerate(offer,1):
            lo=cash.copy()
            up=np.zeros((2,2,count,len(s)))
            for prob,i,j,l,r,q in opts[k]:
                # np.take preserves the axis order also with a slice.
                lo+=np.take(x[nxt],i,axis=-1)*l+np.take(x[nxt],j,axis=-1)*r
                up+=np.take(y[:,:,nxt],q,axis=-1)*prob[None,:,None,None]
            up[0]+=prices[None,:,None]
            buy=lo<a[:count]-1.e-11
            choice[:count][buy]=who
            np.minimum(a[:count],lo,out=a[:count])
            np.copyto(b[:,:,:count],up,where=buy[None,None,:,:])
        x=a+loss
        b[1]+=err[:,None,:]
        y=b
        if trace or t==1:
            path.append([t,choice[0,m],x[0,m],*y[:,:,0,m].ravel()])
    lo=x[0,m]
    charges,miss=y[:,:,0,m].mean(axis=-1)
    hi=charges+miss
    assert hi>lo-1e-7 and hi<=n*.1+1e-5,(n,unit,offer,scale,lo,hi)
    sel=('F'+offer)[path[-1][1]]
    return (lo,hi,hi-lo,charges,miss,sel),path

def validate():
    for n in (1,2,16):
        v=np.r_[0,np.cumsum(1/(np.arange(1,n)+3.))]
        analytic=(W*ndtr(-np.sqrt(v))).sum()
        for u in (20,100,400):
            lo,hi,*_=solve(n,u,'')[0]
            print(n,u,'normal only',lo,analytic,hi)
            assert lo-1e-8<=analytic<=hi+1e-8
            check=solve(n,u,'P',1.)[0]
            print(n,u,'with P',check)
            if n==2:
                truth=.1+min(.1*.5+FEE,W*ndtr(-.5))
                assert check[0]-1e-8<=truth<=check[1]+1e-8
    # Here the only permitted payment is the first, and its cost is low
    # enough to be optimal at equal odds. One-step error then costs .05.
    lo,hi,*_=solve(2,300,'P',20.,.005)[0]
    assert lo-.0001<=.155<=hi+.0001
    print('pilot complete')
if __name__=='__main__':
    validate()
