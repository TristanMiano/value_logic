"""Construct a school with independently learned representations and one curriculum."""
from pathlib import Path
import sys
import time
import numpy as np
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'turn'))
from owner import Quotes,AXES,sphere,init,pack,ten,forward,torch,DEVICE,FEE
from base import random,table,grade,check_finite

def desks(k,side,m,mixed,spread,old=0.):
    g=random(int(k),side,1101)
    a=g.uniform(1-spread,1+spread,m)*(1-2*side)
    if mixed:
        a[::2]*=-1
    b=g.uniform(-spread,spread,m)
    x=np.column_stack([np.ones(m),a,b])
    return np.vstack([(1.,old*(1-2*side)/.90,0.),x/np.linalg.norm(x,axis=1,keepdims=True)])


def learn(keys,width,m,mixed=False,spread=.2,epochs=(1024,),batch=64,n=4096,old=0.):
    """Two independent desks per world. Keep common random numbers for curriculum treatments."""
    states=[(int(k),j) for k in keys for j in range(2)]
    x=ten(np.stack([sphere(random(k,j,1102),n) for k,j in states]))
    weights=ten(np.stack([desks(k,j,m,mixed,spread,old) for k,j in states]))
    target=.90*x@weights.transpose(1,2)
    params=pack([init(random(k,j,1103,width),[3,width,width,m+1]) for k,j in states])
    tape=torch.as_tensor(np.stack([random(k,j,1104).integers(n,size=(max(epochs),batch),
                         dtype=np.int64) for k,j in states],1),device=DEVICE)
    ids=torch.arange(len(states),device=DEVICE)[:,None]
    opt=torch.optim.Adam(params,lr=.005,fused=DEVICE=='cuda')
    def sample(step):
        with torch.no_grad():
            xp=ten(np.stack([sphere(random(k,j,1105),512) for k,j in states]))
            mse=(forward(xp,params)-.90*xp@weights.transpose(1,2)).square().mean(1)
            err=mse[:,0].cpu().numpy().astype(float).reshape(-1,2)**.5
            jobs=mse[:,1:].mean(1).cpu().numpy().astype(float).reshape(-1,2)**.5
        for depth in [0,1]:
            h,bids=Quotes(params).get(AXES[:2],depth)
            G=(h@h.transpose(0,2,1)).reshape(-1,2,2,2)
            check_finite(G,bids,err,jobs)
            yield step,depth,G,bids.reshape(-1,2,2),err,jobs
    if 0 in epochs:
        yield from sample(0)
    for i,idx in enumerate(tape):
        opt.zero_grad(set_to_none=True)
        yy=forward(x[ids,idx],params)
        (yy-target[ids,idx]).square().mean((1,2)).sum().backward()
        opt.step()
        if i+1 in epochs:
            yield from sample(i+1)


def normalize(G):
    d=G.diagonal(axis1=-1,axis2=-2)**.5
    if not (d>0).all():
        raise ValueError("blank")
    return G/(d[...,None]*d[...,None,:])


def risk(x,y,p):
    return ((1-p)*(x.clip(-1.,1.)-.5)**2+p*y.clip(-1.,1.)**2)/4


def quote(g,b,q,r):
    """Last axis reserved for questions."""
    v=g[...,0,0,None]*q+g[...,0,1,None]*r
    w=g[...,1,0,None]*q+g[...,1,1,None]*r
    k=v*q+w*r
    x,y=b[...,0,None],b[...,1,None]
    size=((x-.5)*q+y*r)/np.where(k>1.e-14,k,np.inf)
    return x-v*size,y-w*size


def observe(g,b,p,size=2048):
    angle=np.arange(size)*np.pi/size
    x,y=quote(g,b,np.cos(angle),np.sin(angle))
    loss=risk(x,y,p)
    damage=risk(*np.moveaxis(b,-1,0),p)
    gain=damage[...,None]-loss-FEE
    def choose(name,score):
        # Break ties in favor of smallest nonnegative angle.
        idx=score.argmax(-1)
        def get(z):
            return np.take_along_axis(z,idx[:,None,None],-1)[...,0]
        return dict(name=name,idx=idx,angle=angle[idx],gain=get(gain),
                    x=get(x),y=get(y),loss=get(loss))
    return [choose('floor',gain.min(1)),choose('mean',gain.mean(1)),
           choose('open',gain.clip(0.).mean(1)),
           choose('cash',np.zeros((len(g),size)))]


def stats(row):
    g,y=row['gain'],row['y']
    return dict(join=(g>0).all(1),common=(y.prod(1)>0),
        costly=(y.prod(1)>0)&(np.abs(y)>.08).all(1)&(g>0).all(1),
        agree=(np.abs(y[:,0]-y[:,1])<.04)&(np.abs(y)>.08).all(1)&(g>0).all(1),
        smaller=np.abs(y).min(1),minimum=g.min(1),
        gains=g.mean(1),net=g.clip(0.).mean(1),
        bothloss=row['loss'].mean(1),
        oneexpense=np.abs(y).max(1),
        together=((np.abs(y)>.08)&(g>0)).all(1),
        new=(np.abs(np.sin(row['angle']))>.05),
        angle=np.minimum(row['angle'],np.pi-row['angle']))


def pilot(keys,w,m,spread=.2,mixed=False):
    for age,depth,g,b,e,j in learn(keys,w,m,mixed,spread):
        a=normalize(g)
        c=a[:,:,0,1]
        d=np.sqrt(g[...,0,0]/g[...,1,1])
        print('fit',w,m,mixed,spread,depth,
              (np.abs(b-[.9,0]).mean(0)).round(3),round(e.mean(),4),round(j.mean(),4),
              np.quantile(c*[1,-1],[.1,.5,.9]).round(3),
              np.quantile(d,[.1,.5,.9]).round(3),flush=True)
        for h in (g,a):
            for r in observe(h,b,.70)[:2]:
                z=stats(r)
                print(('raw' if h is g else 'norm'),r['name'],
                       np.round([z[k].mean() for k in ['join','costly','agree','angle',
                            'smaller','minimum','gains','oneexpense']],5),flush=True)


if __name__=='__main__':
    for m in map(int,sys.argv[1].split(',')):
        for w in map(int,sys.argv[2].split(',')):
            pilot(range(24),w,m,float(sys.argv[3]),int(sys.argv[4]))
