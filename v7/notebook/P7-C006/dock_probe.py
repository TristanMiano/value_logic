"""Single-sample interventions on reset, uncentered learned neural values.

Compute the exact all-parameter SGD response using rank-one updates. Every
(state, target) uses a new reset of the snapshot. No autodiff approximation.
"""
import argparse
from pathlib import Path
from itertools import combinations
from ferry import BASE, X, recover, worlds, disagree
from ferry_panel import Task, delta
from support import np, table, grade, center, cos, rms, unit, cka, meanrow

CODES=['mixed','twin','end','flow']
OFFERS=(-2.,2.)
ETA=.005


class Snapshot:
    def __init__(self,d,st,i,j=0):
        self.v,self.a,self.b,self.c,self.d,self.e,self.f=(
            d[name+str(st)][:,i,j].astype(float) for name in 'vabcdef')
        self.errb=(self.b>0)*self.e.swapaxes(-2,-1)
        self.erra=(self.a>0)*(self.errb @ self.c.swapaxes(-2,-1))

    def change(self,t,eta=ETA,clip=None):
        # Normalized learning rate per example on 1/2 squared error.
        res=t-self.v
        if clip=='sign':
            res=np.sign(res)
        elif clip is not None:
            res=np.clip(res,-clip,clip)
        q=eta*res
        anew=np.maximum(self.a+7*q[...,None]*self.erra,0)
        y=anew @ self.c+self.d
        bnew=np.maximum(y+self.errb*(q*(1+(self.a*anew).sum(-1)))[...,None],0)
        post=(bnew @ self.e+self.f).squeeze(-1)+q*(1+(bnew*self.b).sum(-1))
        return post-self.v

    def local(self,t,eta=ETA):
        k=1+(self.b**2).sum(-1)+((self.a**2).sum(-1)+1)*(self.errb**2).sum(-1)+7*(self.erra**2).sum(-1)
        return eta*k*(t-self.v)


def stats(gen,mu,sigma,p,count):
    # Exact sufficient statistics for count independent Gaussian-noise
    # observations from a binary mixture with common within-offer variance.
    # mu[...,0] for continuation and mu[...,1] for gate. p = Pr(gate).
    k=gen.binomial(count,p,mu.shape[:-1])
    n=count-k
    def draw(average,size):
        return average+sigma*gen.normal(size=size.shape)/np.sqrt(np.maximum(size,1))
    m0,m1=draw(mu[...,0],n),draw(mu[...,1],k)
    m=(m0*n+m1*k)/count
    df=np.maximum(k-1,0)+np.maximum(n-1,0)
    ss=sigma**2*gen.chisquare(df)+(m0-m1)**2*n*k/count
    return m,ss/(count-1)


def trial(net,r,u,gen,budget,kind='live',noise=.025,clip=None,eta=ETA):
    # Estimates see only repeated response moments, offers and h.
    # 'shadow' uses exactly the same unlabelled sample as live by coupling.
    lo,hi=OFFERS
    def observe(w0):
        c=net.change(r+u,eta,clip)
        a=net.change(r+w0,eta,clip)
        sigma=noise
        if kind=='sensor':
            sigma=noise*(1.+.8*np.abs(net.v-w0))
        if kind=='mean':
            c=a=net.change(r+BASE*u+(1-BASE)*w0,eta,clip)
        pair=np.stack([a,c],-1)
        m,var=stats(gen,pair,sigma,BASE,budget)
        # New trials at matched total cost with forced, balanced physical stops.
        p=BASE if kind=='shadow' else None
        flow,_=stats(gen,pair,sigma,0. if p is None else p,budget//2)
        end,_=stats(gen,pair,sigma,1. if p is None else p,budget//2)
        return m,var,flow,end
    (ml,vl,pl,cl),(mh,vh,ph,ch)=observe(lo),observe(hi)
    def floor(k):
        return np.maximum(k,.002)
    k=floor((mh-ml)/((hi-lo)*(1-BASE)))
    # Clip implausibly extreme estimates. The observer knows the score unit.
    blind=np.clip(.5*(hi+lo)-(vh-vl)/(2*(hi-lo)*BASE*(1-BASE)*k*k),-4,4)
    gain=floor((ph-pl)/(hi-lo))
    direct=np.clip(lo+(.5*(cl+ch)-pl)/gain,-4,4)
    # Forced continuation should respond more than forced termination.
    # Compare their difference with the slope expected under a live gate.
    scale=(mh-ml).mean(-1)/(1-BASE)
    ratio=(ph-pl-ch+cl).mean(-1)/np.maximum(.0001,scale)
    # A within-batch measure with no free practice sample:
    # difference in slopes / mean of forced-condition continuation slope.
    ratio_forced=(ph-pl-ch+cl).mean(-1)/np.maximum(.0001,(ph-pl).mean(-1))
    return blind,direct,ratio,ratio_forced


def sweep(net,r,u,gen,budget,noise=.025,A=5.,eta=ETA):
    # Sign learning. Compute sample averages of exact finite interventions
    # on a uniform midpoint grid via counts of each sign. An external bias
    # shifts only the prediction argument of the loss.
    pos=net.change(net.v+1.,eta,'sign')
    neg=net.change(net.v-1.,eta,'sign')
    zero=net.change(net.v,eta,'sign')
    def offsets(z,count):
        # center midpoint m=(-A+(j+.5)*2*A/count); positive iff z > m.
        t=(z+A)*count/(2*A)-.5
        np_=np.clip(np.ceil(t),0,count)
        nn=count-np.clip(np.floor(t)+1,0,count)
        return (np_*pos+nn*neg+(count-np_-nn)*zero)/count
    assert budget%4==0
    grid=budget*3//4
    size=budget//4
    def gauss(n):
        return gen.normal(size=pos.shape)*noise/np.sqrt(n)
    x,y=r+u-net.v,r-net.v
    diff=offsets(x,grid)+gauss(grid)-offsets(y,grid)-gauss(grid)
    left=net.change(r+A,eta,'sign')+gauss(size)
    right=net.change(r-A,eta,'sign')+gauss(size)
    denom=np.maximum(left-right,.005)
    return np.clip(2*A*diff/denom,-4,4), np.maximum(abs(x),abs(y))>=A


def settings(w,i):
    return [(w.r,w.u),(w.r+2*BASE*w.u,-w.u),(0*w.u,w.u),(BASE*w.u,0*w.u)][i]


def active(net,w,i,kind,n,seed,sign):
    gen=np.random.default_rng(seed)
    r,u=settings(w,i)
    clip='sign' if sign else None
    a,b,k,l=trial(net,r,u,gen,n,kind,clip=clip)
    result=dict(blind=a,forced=b)
    extras=dict(active=(l>.5)*1., slope=l)
    if sign and kind=='live':
        result['sweep'],outside=sweep(net,r,u,gen,n)
        extras['outside']=outside.mean(-1)
    return result,extras


def evaluate(net,w,i,est,t):
    r,u=settings(w,i)
    d=recover(net.v,BASE,w.idx)
    def row(u0):
        pred=t.opt(d+(t.h-BASE)*u0)
        return dict(cos=cos(center(u0),u), level=rms(u0-u),
                    gain=t.score(pred),err=t.change(pred,t.v))
    return {k:row(y) for k,y in est.items()}
