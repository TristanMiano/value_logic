"""How much disagreement must an institution observe to realize a common gain?"""
import sys
from pathlib import Path
import numpy as np
from scipy.stats import binom
from joint7 import policies,workfile,save,value

SIZES=(2,4,8,16,32,64,128)
REPS=256
FEE=.005


def exact(width,d,n):
    m=np.arange(n+1)
    h=d/width
    ratio=np.ones_like(h)
    pos=h>1.e-6
    z=h[pos]
    ratio[pos]=1-2/(n*z)*(1-(1-(1-z)**(n+1))/((n+1)*z))
    pm=binom.pmf(m,n,h[...,None])
    result=(pm@(m*(m-1)/(m+1)))*d/(8*n)
    np.testing.assert_allclose(result[pos],(ratio*d*d/(8*width))[pos],atol=2e-11)
    return result


def scheduled(price,b):
    # All jobs are interchangeable within the case.
    m=price.shape[-1]
    selected=(b.sum(-1)[...,None]>np.arange(m))
    result=(b*price-selected*np.sort(price,axis=-1)).mean(-1)
    assert result.min()>-1e-12
    return result


def quantize(t,l,h,steps):
    # Exactly the result of balanced binary splits with strict purchase.
    a=np.full_like(t,l)
    b=np.full_like(t,h)
    for i in range(steps):
        p=(a+b)/2
        a,b=np.where(t>p,p,a),np.where(t>p,b,p)
    return (a+b)/2


def bounds(price,b,l,h,idx=True):
    high=np.where(b&idx,price,l).max(-1)
    low=np.where(~b&idx,price,h).min(-1)
    return (high+low)/2


def score(x,y,z,l,h):
    values=[]
    for v in (x,y):
        payoff=value(v,z,l,h)
        base=.5*(value(v,x.clip(l,h),l,h)+value(v,y.clip(l,h),l,h))
        values.append((payoff-base).mean(-1))
    return values


def paircase(x,y,key,low,high,seed):
    m=len(x)
    rows=[]
    tests=[]
    X=x[None]
    Y=y[None]
    d=abs(x.clip(low,high)-y.clip(low,high))
    z=(x.clip(low,high)+y.clip(low,high))/2
    for n in SIZES:
        g=np.random.default_rng([169001,seed,n])
        p=g.uniform(low,high,size=(REPS,m,2,n))
        vote=g.random(p.shape)<.5
        b=p<np.where(vote,x[:,:,None],y[:,:,None])
        can=scheduled(p,b)
        swap=p<np.where(np.arange(n)<n//2,x[:,:,None],y[:,:,None])
        fixed=scheduled(p,swap)
        predicted=exact(high-low,d,n).mean(1)
        for k,a,ratio in (("iid",can,1.),("even",fixed,n/(n-1))):
            mean=a.mean((1,2))
            delta=mean.mean()-predicted.mean()*ratio
            mc=mean.std(ddof=1)/np.sqrt(len(mean))
            tests.append(dict(pair=key,low=low,n=n,draw=k,exact=predicted.mean()*ratio,
                       sim=mean.mean(),mc_se=mc,diff=delta,
                       both=(predicted*ratio>FEE).mean(),ideal=(d**2).mean()/(8*(high-low))))
        count=low+(high-low)*b.mean(-1)
        anon=bounds(p,b,low,high)
        label=(bounds(p,b,low,high,vote)+bounds(p,b,low,high,~vote))/2
        active=(quantize(x,low,high,n//2)+quantize(y,low,high,n//2))/2
        for name,u in (("count",count),("anon",anon),("linked",label),
                       ("active",active[None]),("informed",z[None])):
            a,c=score(X,Y,u,low,high)
            q=np.minimum(a,c)
            vals=(q>FEE).mean(0)
            rows.append(dict(pair=key,low=low,n=n,method=name,
                mae=abs(u-z).mean(),least=q.mean(),fine=(a+c).mean()/2,
                both=vals.mean(),se=vals.std(ddof=1)/np.sqrt(m),
                any_loss=(q<-1e-10).mean(),both_loss=(np.maximum(a,c)<-1e-10).mean()))
    return tests,rows


def report(work,out):
    data=workfile(work,32,"zero")
    x=policies(data["linked"][-1])
    y=policies(data["independent"][-1])
    cases=(("revised",x,y),("peer",x[:32],x[32:]))
    full=[]
    hist=[]
    for i,(name,a,b) in enumerate(cases):
        for j,(l,h) in enumerate(((0.,.60),(-1.,1.))):
            direct,log=paircase(a,b,name,l,h,2*i+j)
            full.extend(direct)
            hist.extend(log)
    save(out/"batch_rates.csv",full)
    save(out/"receipts.csv",hist)


if __name__=="__main__":
    report(Path(sys.argv[1]),Path(sys.argv[2]))
