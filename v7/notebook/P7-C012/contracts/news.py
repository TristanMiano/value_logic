"""Information that changes no service. Code for the comparison-pairing study."""
from dataclasses import dataclass
import sys
from pathlib import Path
import numpy as np
import torch as t
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'duty'))
from jobs import Case,Sample,Score,D,EXTRA,F


@dataclass(frozen=True)
class Port:
    mode: str = 'invert'
    width: int = 32
    depth: int = 2
    init: str = 'relu'
    base: float = .2
    mix: float = 0.
    consistency: float = 0.
    recall: float = 1.
    oldN: int = 256
    work: int = 256
    optimize: str = 'adam'
    name: str = 'each'
    price: float = 1.


def memory(b):
    # Four previous assignments, each also available unresolved as a fair lottery.
    hold = b.old.reshape(b.n,2,EXTRA+1,F)
    u = hold[:,:,1:,:].mean(2,keepdim=True)
    return t.cat((hold,u),2).reshape(b.n,2*(EXTRA+2),F)


def signs(q):
    # Weight on the swapped exercise. Last component refers to the as-yet
    # unresolved assignment. Every context has the same two lighting statuses.
    swap={'invert':[1]*EXTRA+[0],'inverse':[0]*EXTRA+[1],
          'same':[0]*(EXTRA+1),'cross':[1]*(EXTRA+1),
          'mixed':[.5]*(EXTRA+1),'anchor':[0]*EXTRA+[.5]}[q.mode]
    return (1-q.mix)*t.tensor(swap)[None,None,:].float()+q.mix/2


def rate(net,b,o):
    p=net.value(o).reshape(b.n,2,EXTRA+2)
    return p


def evaluate(net,b,o,q):
    p=rate(net,b,o)
    d=p[:,1]-p[:,0]
    e=p[:,:,1:]-p[:,:,:1]-1
    h=p[:,:,1:]-p.flip(1)[:,:,:1]-1
    w=signs(q)
    expected=p[:,:,-1]-p[:,:,1:-1].mean(2)
    return d,(e.square()*(1-w)+h.square()*w).mean((1,2)),expected


def fit(q,seed,n):
    s=Case(q.name,width=q.width,depth=q.depth,init=q.init,method=q.optimize,lr=.01)
    net,b=Score(s,seed,n),Sample(s,seed,n)
    o = memory(b)
    opt=net.optimizer()
    old = t.cat((b.A, b.G, o),1)
    target = t.cat([t.ones(n,2*len(b.j))*q.base,o[:,:,1+D:].sum(2)],1)
    for _ in range(q.oldN):
        net.fit(opt,old,target)
    with t.no_grad():
        pr = rate(net,b,o)
        before = (pr[:,1]-pr[:,0]).abs().amax(1).numpy()
    for k in range(q.work):
        x,y=b.learn(k,'normal')
        work=(net.value(x)-q.price*y).square().mean(1)
        d,prices,basis=evaluate(net,b,o,q)
        loss=work+q.recall*prices+q.consistency*basis.square().mean(1)
        opt.zero_grad(set_to_none=True)
        loss.sum().backward()
        opt.step()
    with t.no_grad():
        d,prices,basis=evaluate(net,b,o,q)
        go=net.value(b.A)-net.value(b.O)
        e=(go-q.price).abs().amax(1).numpy()
        d=d.numpy()
        # Evaluate *both* labels of each comparison at full accuracy.
        p=rate(net,b,o)
        w=signs(q)
        ac=(p[:,:,1:]-p[:,:,:1]-1).abs()*(w<1)
        at=(p[:,:,1:]-p.flip(1)[:,:,:1]-1).abs()*(w>0)
        worst=t.maximum(ac,at).amax((1,2)).numpy()
    return before,d,e,prices.sqrt().numpy(),worst,net,b


def summary(fitout):
    before,d,error,rmse,worst,_,_=fitout
    x,y,z=d[:,0],d[:,1:-1],d[:,-1]
    competent=(before<=.03)&(error<=.03)&(worst<=.03)
    hi,lo=y.max(1),y.min(1)
    robust=((lo>.04)&(z<-.04))|((hi<-.04)&(z>.04))
    p=.05
    switch=((lo>p)&(z<p))|((hi<p)&(z>p))
    return dict(empty=x.mean(),known=y.mean(),unknown=z.mean(),
        abs_gap=abs(y.mean(1)-z).mean(),before=before.mean(),
        error=error.mean(),rmse=rmse.mean(),worst=worst.mean(),
        competent=competent.mean(), flip=(competent&robust).mean(),
        change=(competent&switch).mean(),
        refuse=(competent&(z>p+.02)&(hi<p-.02)).mean(),
        welcome=(competent&(z<p-.02)&(lo>p+.02)).mean(),
        deviation=np.mean(np.maximum(z-hi,0)+np.maximum(lo-z,0)))


if __name__=='__main__':
    for width,tau in [(32,0),(8,0),(96,0),(32,1.)]:
        for mode in ('same','invert','inverse','cross','anchor','mixed'):
            z=summary(fit(Port(mode,width,consistency=tau),54431,48))
            print(width,tau,mode,' '.join('%.4f'%z[k] for k in
                    ['empty','known','unknown','before','error','worst','competent','flip','change','refuse','welcome']),flush=True)
