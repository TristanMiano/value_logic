"""Identical scalar records. Change only the pricing of errors."""
import sys,time
from pathlib import Path
import numpy as np
from academy import weights,predict,material,ten,torch,pack,DEVICE,random,init
from metrics import clients,runset,own,accuracy,ridge,read_score,agree,sim
from watch import store,compare
from close import bundles,A,C
from stone import table,grade

KEYS=tuple(range(500,564))
WIDTH=112
ARMS=('repeat','outcome','alarm','coarse','light','solo')
M=len(ARMS)


def encode(y,k):
    c=y[...,C,:,:]
    a=y[...,A,:,:]
    z=c+(2.**-10)*a
    factor=2.**(k-2)
    got=np.floor(z*factor)/factor
    np.testing.assert_array_equal(c,got)
    np.testing.assert_array_equal(a,1024.*(z-got))
    return z


def labels(z,k):
    b=2.**(k-2)
    c=np.floor(z*b)/b
    a=1024.*(z-c)
    return np.stack([np.stack([z,t],-1) for t in
              (z,c,a,1.*(a>=.90),a,a)],-4).astype(float)


def dest(root,key,tag):
    return Path(root)/'pricecode'/f'{key}_{tag}.npz'


def guesses(ps,x,a):
    h,q=predict(x,a,ps[:8],True)
    t,b,k,w=h[-1].shape
    aux=torch.baddbmm(ps[9],h[-1].reshape(t,b*k,w),ps[8])
    return h,torch.stack([q,aux.reshape(t,b,k)],-1)


@torch.no_grad()
def score(root,key,p,c,s):
    hd=ten(c)
    sd=ten(s)
    def read(tag):
        q,demand=bundles(root,key,tag)
        x,a=q[:2]
        layers,out=guesses(p,x.expand(2*M,-1,-1,-1),a.expand(2*M,-1,-1,-1))
        pred=out.reshape(2,M,*out.shape[1:])*sd+hd
        return [h.reshape(2,M,*h.shape[1:]) for h in layers],pred,q[-1],demand
    training,_,_,asked=read('pupil')
    for tag in ('test','bigger'):
        layers,out,y,amount=read(tag)
        bids=encode(y.cpu().numpy(),y.shape[-1])
        a=ten(bids)[:,None].expand_as(out[...,0])
        c_true=y[:,C:C+1].expand_as(a)
        summary=own(out[...,0],a)
        q=out[...,0]
        base=own(q,c_true)
        signal=out[:,2,...,1]
        high=(signal-y[:,A]).square().mean((-1,-2)).sqrt()
        z={'game':summary['skill'],'best':summary['best'],'won':base['skill'],
           'err':summary['rms'],'alarm_rmse':high}
        results=[]
        for h,u in zip(layers,training):
            v=read_score(h,ridge(u,asked,256))
            earned=accuracy(v,amount)[0]
            pair,top=agree(v[0],v[1])
            d=h[...,0,:]-h[...,1,:]
            r=h.mean(-2)
            stakes=compare(v[...,0,:]-v[...,1,:],amount[:,0]-amount[:,1])
            results.append(dict(pair=pair,top=top,pay=earned,stakes=stakes,
                                board=sim(r[0],r[1]),delta=sim(d[0],d[1])))
        for field in results[0]:
            z[field]=torch.stack([data[field] for data in results])
        store(dest(root,key,tag),z)


def train(root,key):
    x,a,z=material(root,key)
    single=encode(z,9)
    paid=labels(single,9)
    assert paid.shape==(2,M,len(x[0]),9,2)
    c=paid.mean((2,3),keepdims=True)
    s=paid.std((2,3),keepdims=True)
    assert s.min()>.01
    y=ten((paid-c)/s)
    ix=torch.arange(2,device=DEVICE)[:,None]
    roles=torch.arange(M,device=DEVICE)[None,:,None]
    coeff=ten([1.,1.,1.,1.,2.**-20,0.]*2)
    data=ten(x),ten(a)
    p=pack([init(key,i,510,WIDTH)+init(key,i,511,WIDTH)[-2:] for i in (0,1) for _ in ARMS])
    opt=torch.optim.Adam(p,lr=.003,fused=DEVICE=='cuda')
    batches=torch.as_tensor(np.stack([random(key,i,512).integers(x.shape[1],
                 size=(1024,64),dtype=np.int64) for i in (0,1)],1),device=DEVICE)
    for u in batches:
        def sample(z):
            v=z[ix,u]
            return v[:,None].expand(-1,M,-1,-1,-1).reshape(2*M,*v.shape[1:])
        target=y[ix[:,None],roles,u[:,None]].reshape(2*M,64,-1,2)
        opt.zero_grad(set_to_none=True)
        _,q=guesses(p,*map(sample,data))
        loss=(q-target).square().mean((1,2))
        (loss[:,0]+coeff*loss[:,1]).sum().backward()
        opt.step()
    score(root,key,p,c,s)


if __name__=='__main__':
    root=Path(sys.argv[1])
    for k in range(int(sys.argv[2]),int(sys.argv[3])):
        t=time.perf_counter()
        train(root,k)
        print(k,round(time.perf_counter()-t,2),flush=True)
