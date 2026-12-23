"""P7-C012 · Codex (GPT-6). How many purposes, and when to ask?"""
import numpy as np
from scipy.stats import t
from pathlib import Path
import csv
import itertools

START=6041922
B,M=32,64
X=np.array(list(itertools.product([0.,1.],repeat=4)))
Z=np.c_[np.ones(len(X)),X]
C=np.array([.5,2.,3.5])


def evaluate(count,y,kind):
    if kind=='list':
        estimate=y/count.clip(min=1)
        estimate=np.where(count>0,estimate,y.sum(1,keepdims=True)/count.sum(1,keepdims=True))
    else:
        cov=Z.T@(count[:,:,None]*Z)
        sol=np.linalg.solve(cov,(y@Z)[:,:,None])[:,:,0]
        estimate=sol@Z.T
    w=count/count.sum(1,keepdims=True)
    bid=estimate.clip(0.,4.)
    mean=(w*estimate).sum(1)
    blind=mean.clip(0.,4.)
    profit=lambda b:(w*(estimate*b-.5*b**2)).sum(1)/4.
    fee=profit(bid)-profit(blind[:,None])
    pos=lambda x:np.maximum(x,0.)
    after=(w[:,:,None]*pos(estimate[:,:,None]-C)).sum(1)-pos(mean[:,None]-C)
    keep=estimate>.5
    often=keep.mean(1)
    rare=(estimate>3.5).mean(1)
    cheap=after[:,0]>.25
    pivotal=after[:,1]>.25
    high=after[:,2]>.25
    paid=(fee>.25)
    # Private charge .5 after the empty state occurred, if the buyer
    # must order evidence before the independent fee or can wait.
    stated=keep[:,0]
    blank=np.where(paid,stated,mean>.5)
    late=np.where(cheap,stated,mean>.5)
    out=dict(low=often,high=rare,mean=mean,fee=fee,now=paid,urgent=pivotal,
                weight=bid.mean(1)/4.,told=stated,blind=blank,late=late,
                middle=after[:,1],first=after[:,0],end=after[:,2],
                rate=abs(bid.mean(1)-blind)/4.,
                timely=(~paid)&pivotal&(~cheap)&(~high),
                appearance=blank&late&(~stated)&pivotal&(~paid),
                full=keep.all(1),limited=keep.sum(1)==15)
    return out


def option(count,raw,residual,kind):
    # Independent midpoint calculation. Each row is a private keeper.
    w=count/count.sum(1,keepdims=True)
    y=raw*count+residual
    if kind=='list':
        est=y/count.clip(min=1)
        est=np.where(count>0,est,y.sum(1,keepdims=True)/count.sum(1,keepdims=True))
    else:
        beta=np.linalg.solve(Z.T@(count[:,:,None]*Z),(y@Z)[:,:,None])
        est=beta[:,:,0]@Z.T
    fees=(np.arange(1024)+.5)/256
    net=est[:,:,None]-fees
    g=(np.maximum(net,0)*w[:,:,None]).sum(1)-np.maximum((net*w[:,:,None]).sum(1),0)
    actual=raw[:,None]-fees
    actual_gain=np.mean((actual*((net>0).astype(float)-((net*w[:,:,None]).sum(1)>0)[:,None,:])),1)
    out={}
    for label,price in [('cheap',.125),('dear',.25)]:
        v=g-price
        delay=(v>0).astype(float)-(v.mean(1)>0)[:,None]
        choice=(delay*v).mean(1)
        benefit=(delay*(actual_gain-price)).mean(1)
        out[label]=choice
        out[label+'_buy']=choice>.02
        out[label+'_gain']=(benefit-.02)*(choice>.02)
        out[label+'_harm']=(benefit<.02)&(choice>.02)
    return out


def panel(seed,n=256):
    rng=np.random.default_rng(seed)
    count=rng.multinomial(n,np.full(16,1./16),size=M)
    residual=rng.normal(size=(M,16))*.65*np.sqrt(count)
    out={}
    for key,raw in [('one',4*X[:,0]),('four',X.sum(1)),
                    ('fixed',X.sum(1)+.75),('common',4*X[:,3])]:
        for method in ['list','ols']:
            # Add the same paired receipt noise to every alternative.
            fit=evaluate(count,count*raw+residual,method)
            if key in ['one','four']:fit.update(option(count,raw,residual,method))
            prefix=key+'_'+method+'_'
            for k,v in fit.items():out[prefix+k]=v
    for method in ['list','ols']:
        field=lambda k,name:out[k+'_'+method+'_'+name]
        out[method+'_flip']=(field('four','low')>field('one','low')+.25)&(
                               field('one','high')>field('four','high')+.25)
        out[method+'_joint']=(out[method+'_flip']&field('four','appearance')&
                              field('one','now')&(~field('one','blind'))&
                              field('fixed','told'))
        out[method+'_delay']=(field('four','cheap_buy')&~field('one','cheap_buy')&
                              ~field('four','dear_buy')&field('one','dear_buy'))
    return out


if __name__=='__main__':
    a=panel(584729)
    for k,v in a.items():
        if k.endswith(('_joint','_flip','_delay','_dear','_cheap')):print(k,v.mean())
