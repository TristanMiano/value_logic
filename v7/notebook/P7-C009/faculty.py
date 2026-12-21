"""Transfer an old task's two hidden layers to a buyer who sets the next lessons."""
from pathlib import Path
import sys
from itertools import combinations
import numpy as np
from common import child, table, check_finite
from rotate import (CELLS, EASY, MU, H, O, N, END, MIX, RATE, OTHER,
                    features, initial, ten, fit, draws, summarize, setup)
from permission import gram

INSTRUCTORS={
    'blank': .5+0*EASY,
    'stamp': .5+.12*O[:,0],
    'against': .5-.12*O[:,0],
    'predict': MU,
    'joint': MU+.12*O[:,0],
    'rule': .5+.12*O[:,1],
}
DUTIES=['unchanged','one','two','rotate','always','minor','appointment','paradox','major','draw','dispute']


def lessons(keys,width,rep,objectives,steps=160):
    labels=np.stack([INSTRUCTORS[name] for name in objectives])
    k=len(objectives)
    params=[ten(np.repeat(x,k,0),True)
            for x in zip(*(initial(a,rep,width) for a in keys))]
    x=ten(np.tile(features('raw'),(len(keys)*k,1,1)))
    # Independent samples and initializations between repeats. Identical case
    # counts plus common uniforms at positive and negative stamp objectives.
    n=np.full((len(keys),k,H),N//H)
    pos=np.stack([np.random.default_rng([k,971,rep]).random((N//H,1,H))
                  for k in keys])
    rewards=(pos<labels).sum(1)
    out,a,b=fit(params,x,n,rewards,steps)
    acts=np.stack([a.cpu().numpy(),b.cpu().numpy()],1)
    acts=acts.reshape(len(keys),k,2,H,width).astype(float)
    return out,acts


def reprice(columns,n,y,reg=.0002):
    # Ridge on centered columns. No shrinkage on the new intercept.
    u=columns
    mat=u.swapaxes(-2,-1)
    mass=n.sum(-1,keepdims=True)
    w=n/mass
    avg=y.sum(-1,keepdims=True)/mass
    center=w[...,None,:]@u
    var=mat@(w[...,None]*u)-center.swapaxes(-1,-2)@center
    target=(y-avg*n)/mass
    rhs=mat@target[...,None]
    coef=np.linalg.solve(var+reg*np.eye(u.shape[-1]),rhs)
    return avg+((u-center)@coef)[...,0]


def transfer(keys,acts,rep,names,reg=.0002):
    people,nets,layers,h,width=acts.shape
    length=nets*layers
    count=len(names)
    rs=acts.reshape(people,length,1,H,width)
    old=np.zeros((people,length,count,H))
    truth=np.array([MU+CELLS[name][0]*O[:,0] for name in names])
    saved=[]
    for epoch in range(END+1):
        n,y=draws(keys,rep,old.reshape(people,-1,H),names*length,epoch)
        old=reprice(rs,n.reshape(old.shape),y.reshape(old.shape),reg)
        saved.append((1-MIX)*old+MIX*truth)
    prices=np.stack(saved,-2)
    check_finite(prices)
    return prices


def score(keys,width,objectives,names,rep):
    out,acts=lessons(keys,width,rep,objectives)
    labels=np.array([INSTRUCTORS[j] for j in objectives])
    rmse=np.sqrt(((out-labels)**2).mean(-1))
    # Same trained stamp teacher, same representation plus a one-feature
    # repair. Compare a matched redundant feature unrelated to expected wins.
    if 'stamp' in objectives:
        lamp=features('raw')[:,0]*features('raw')[:,1]
        parity=2*EASY-1
        indicators=np.zeros((*acts.shape[:3],H,1))
        enlarged=np.concatenate([acts,indicators],-1)
        extra=np.repeat(enlarged[:,[objectives.index('stamp')]],2,1)
        extra[:,:1,:,:,-1]=lamp
        extra[:,1:,:,:,-1]=parity
        expanded=np.concatenate([enlarged,extra],axis=1)
        rmse=np.column_stack([rmse,rmse[:,[objectives.index('stamp')]*2]])
    else:
        expanded=acts
    p=transfer(keys,expanded,rep,names)
    metrics=summarize(p,names)
    # CKA of the actual teacher (the additions are external at student use).
    if 'stamp' in objectives:
        acts=np.concatenate([acts,acts[:,[objectives.index('stamp')]*2]],1)
    # Training-world fit, predictive ability on baseline and activity prices.
    for label,t in [('fact',MU),('merit',INSTRUCTORS['stamp'])]:
        u=reprice(expanded,np.ones_like(expanded[...,0]),np.broadcast_to(t,expanded.shape[:-1]))
        err=np.sqrt(((u-t)**2).mean(-1)).reshape(len(keys),-1)
        metrics[label]=np.broadcast_to(err[...,None],p.shape[:-2])
    metrics['train']=np.broadcast_to(np.repeat(rmse,2,axis=1)[...,None],p.shape[:-2])
    # Keep centered Gram and later decisions instead of all prices.
    g=gram(acts).reshape(len(keys),-1,H*H)
    b=(p[...,-1,:]-p[...,-1,:][...,OTHER]).clip(-.12,.12)
    return metrics,g,b


def batch(keys,width,objectives,names,repeats=3):
    r,g,b=zip(*(score(keys,width,objectives,names,j) for j in range(repeats)))
    comparisons=list(combinations(range(repeats),2))
    m={key:np.mean([x[key].astype(float) for x in r],axis=0) for key in r[0]}
    if comparisons:
        a=np.mean([(g[i]*g[j]).sum(-1) for i,j in comparisons],0)
        m['similarity']=np.broadcast_to(a[...,None],b[0].shape[:-1])
        m['disagree']=np.mean([(abs(b[i]-b[j])@RATE)/.24 for i,j in comparisons],axis=0)
        m['risk_gap']=np.mean([abs(r[i]['loss_true']-r[j]['loss_true'])
                                for i,j in comparisons],axis=0)
    check_finite(*m.values())
    return m


def rows(m,width,objectives,names):
    order=objectives+['pair','revealed'] if 'stamp' in objectives else objectives
    for i,model in enumerate(order):
        for layer in (1,2):
            for j,name in enumerate(names):
                yield dict(width=width,objective=model,layer=layer,arm=name,
                           **{k:v[:,i*2+layer-1,j].mean() for k,v in m.items()})


def pilot(out,first,n,width):
    setup()
    objectives=list(INSTRUCTORS)
    m=batch(np.arange(first,first+n),width,objectives,DUTIES,repeats=1)
    table(out,f'faculty_dev{width}',list(rows(m,width,objectives,DUTIES)))


if __name__=='__main__':
    pilot(Path(sys.argv[1]),*map(int,sys.argv[2:]))
