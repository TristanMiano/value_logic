"""P7-C010. Pilots buy the trial that improves their own pricing on their log."""
import sys
from pathlib import Path
import numpy as np
from base import random,check_finite
from lessons import loadw
from pilot import (codes,train,FEE,C,SIZE,testcards,forecast,forward,ten,torch,
                   panel,summary,LEVELS)


TYPES=np.array([[0.,0.],[0.,C],[C,0.]])  # none, D or X via arrival
PHI=np.deg2rad(np.arange(-90,90))
CAND=np.stack([np.cos(PHI),np.sin(PHI)],-1)
CAND[0]=[0.,-1.]
CAND[90]=[1.,0.]
NLOG=512
EPS=1e-5


def draws(keys,n=.10,d=.45,total=NLOG):
    probs=[n,d,1.-n-d]
    return np.stack([random(int(k),30).multinomial(total,probs)/total for k in keys])


def features(params,keys,ld=1,lz=1,weather=False,full=False,exact=False):
    # Neutral precise forecasts then empirical forecasts under the new mandate.
    levels=(.5,.375,.625) if weather else (.5,.35,.65)
    g=np.stack([forecast(k,tests=levels,rep=1) for k in keys])
    if exact:
        g=np.broadcast_to(np.asarray(levels)[None,:,None,None],g.shape)
    signal=.5+(g-.5)/.25 if weather else g
    x,layout=testcards(keys,ld,lz,signal,constants=(0.,))
    z=forward(x,params,True)[-2].double().cpu().numpy()
    h=z.reshape(len(keys),4,SIZE,-1)
    m=h[:,:,layout,:].mean(-2)
    w=params[-2].double().cpu().numpy()[...,0]
    bias=params[-1].double().cpu().numpy()[:,0,0]
    a=(np.array([[-1.,1.,-1.,1.],[-1.,-1.,1.,1.]])@m[:,0]/4)
    # A times the final weights gives mean conditional price differences.
    panel_h=h[:,0]
    if full:
        cards=ten(np.vstack([panel(k) for k in LEVELS])).expand(len(w),-1,-1)
        panel_h=forward(cards,params,True)[-2].double().cpu().numpy()
    return panel_h,m,w,bias,a,g


def values(m,w,bias):
    return .5*(1.+bias[:,None,None]+np.einsum('bcij,bj->bci',m,w)).reshape(len(w),-1,2,2)


def operator(h,a,mode):
    # B gives the least-change readout corrections before dividing by leverage.
    b=a.swapaxes(1,2)
    if mode=='whiten':
        hc=h-h.mean(1,keepdims=True)
        g=hc.swapaxes(1,2)@hc/h.shape[1]+EPS*np.eye(h.shape[2])[None]
        b=np.linalg.solve(g,b)
    elif mode!='raw':
        raise ValueError(mode)
    return b,a@b


def excess(v,theta=TYPES):
    # Price uniform on [-1,1]. Clip decision threshold, leave reports untouched.
    return np.square(v.clip(-1,1)-theta).sum(-1)/8.


def designs(v,k,pr,cost=.008,types=TYPES):
    # price[buyer,lesson,port,role]. Simulate *actual* private service regret
    # for the log, integrated over posted prices and a fair independent mandate.
    base=v[:,None,None,:]
    b=k@CAND.T
    denom=np.einsum('biq,qi->bq',b,CAND)
    assert np.all(denom>1e-14)
    teach=np.einsum('qi,bqri->bqr',CAND,types-base)
    revised=base+(b.swapaxes(1,2)/denom[...,None])[:,:,None,:]*teach[...,None]
    def risk(x):
        return np.sum(excess(x,types)*pr[:,None,:],-1)
    unbought=risk(base)
    risk1=risk(revised)
    both=np.zeros((len(v),1))
    offer=np.concatenate([unbought,risk1+cost,both+2*cost],-1)
    idx=offer.argmin(1)
    only=risk1.argmin(1)
    one=CAND[only]
    gain=unbought[:,0]-offer.min(1)
    take=(idx>0).astype(int)+(idx>len(CAND)).astype(int)
    return take,one,gain,risk1.min(1)


def inspector(feat,mode,pr,cost=.008):
    h,m,w,bias,a,g=feat
    v=np.einsum('bij,bj->bi',a,w)
    b,k=operator(h,a,mode)
    count,u,gain,risk=designs(v,k,pr,cost)
    return v,b,k,count,u,gain,risk


def revise(feat,info,theta,method):
    h,m,w,bias,a,g=feat
    v,b,k,count,u,gain,risk=info
    n=len(w)
    if isinstance(method,str):
        if method=='none':
            count=np.zeros(n)
        elif method=='one':
            count=np.ones(n)
        elif method=='both':
            count=np.full(n,2)
        elif method=='voluntary':
            pass
        else:
            raise ValueError(method)
    else:
        count,u=method
    t=np.broadcast_to(theta,v.shape)
    rhs=t-v
    double=np.linalg.solve(k,rhs[...,None])[...,0]
    single=u*((rhs*u).sum(1)/np.einsum('bi,bij,bj->b',u,k,u))[:,None]
    adjust=(count==1)[:,None]*single+(count==2)[:,None]*double
    dw=np.einsum('bij,bj->bi',b,adjust)
    # Preserve mean over the certification panel.
    off=np.einsum('bi,bi->b',h.mean(1),dw)
    y=values(m,w+dw,bias-off)
    dif=np.einsum('bij,bj->bi',a,w+dw)-t
    assert np.max(np.abs((count>=1)*(dif*u).sum(1)))<1e-7
    assert np.max(np.abs((count==2)[:,None]*dif))<1e-7
    check_finite(y)
    return y


def both_results(y):
    o=summary(y[:,0])
    e=summary(y[:,1])
    delta=(y[:,3]-y[:,2])
    resp=delta.mean((1,2))
    o.update(empirical=e['keep'],react=resp,strong=e['keep']&(resp>.10),
             monotone=(delta>0).all((1,2)),meanX=e['price'],meanD=e['standing'])
    return o


def evaluate(source,w,n,d,cost,mode,key=21000):
    params,keys=loadw(source/'scratch'/f'weightsfleet010_{w}_{key}.npz')
    f=features(params,keys)
    pr=draws(keys,n,d)
    info=inspector(f,mode,pr,cost)
    v,b,k,c,u,g,r=info
    for method in ('voluntary','one','both'):
        trial=revise(f,info,TYPES[0],method)
        o=both_results(trial)
        print(w,n,mode,method,np.bincount(c,minlength=3),u.mean(0).round(2),
              [round(float(o[x].mean()),4) for x in
               ('price','standing','keep','strong','react','monotone')],
              np.round(np.mean(k,0)[[0,0,1],[0,1,1]],3),flush=True)


if __name__=='__main__':
    src=Path(sys.argv[1])
    for n,d in ((.10,.45),(.50,.30)):
        for w in (8,64):
            for mode in ('raw','whiten'):
                evaluate(src,w,n,d,.008,mode)
