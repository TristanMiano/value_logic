"""P7-C010. Independent message-passing teachers. Shared site equivariance."""
from pathlib import Path
import time,sys
import numpy as np
from stone import random
from generate import src,MENU
from mlp import torch,ten,pack,DEVICE

IN=8


def vista(graph):
    k=graph.shape[-1]-2
    a=((graph[...,None]>>np.arange(k+2))&1).astype('f')
    # Distinguish borders for downstream clients with directional preferences.
    # No shortest paths, labels or solutions on input.
    adj=a[...,:k,:k]
    own=adj[...,0,:,:]
    other=adj[...,1,:,:]
    x=np.concatenate([a[...,0,:k,k:],a[...,1,:k,k:],
                      np.stack([own.sum(-1)/k,other.sum(-1)/k,
                                (own*other).sum(-1)/k,np.ones_like(own[...,0])],-1)],-1)
    assert x.shape[-1]==IN
    return x,adj.reshape(*x.shape[:-2],2*k,k)*.30


def init(key,school,teacher,w):
    g=random(int(key),int(school),int(teacher),w,71)
    pars=[]
    for i,d in enumerate((IN,w,w)):
        pars.append(g.normal(size=(4*d,w))*np.sqrt(2./(4*d)))
        pars.append(g.normal(size=(1,w))*.02)
    pars.extend([g.normal(size=(w,1))*.2/np.sqrt(w),np.zeros((1,1))])
    return pars


def predict(x,a,params,read=False):
    # T teachers. B positions per teacher. K open sites per position.
    t,b,k,d=x.shape
    states=[]
    adj=a.reshape(t*b,2*k,k)
    for j in range(3):
        d=x.shape[-1]
        u=torch.bmm(adj,x.reshape(t*b,k,d)).reshape(t,b,2,k,d)
        fields=torch.cat([x,u[:,:,0],u[:,:,1],x.mean(2,keepdim=True).expand_as(x)],-1)
        x=torch.baddbmm(params[2*j+1],fields.reshape(t,b*k,4*d),params[2*j])
        x=x.relu().reshape(t,b,k,-1)
        if read:
            states.append(x)
    y=torch.baddbmm(params[-1],x.reshape(t,b*k,-1),params[-2]).reshape(t,b,k)
    return (states,y) if read else y


def material(root,key):
    xx,aa,yy=[],[],[]
    for school in (0,1):
        with np.load(src(root,key,str(school))) as z:
            x,a=vista(z['graph'])
            xx.append(x)
            aa.append(a)
            yy.append(z['targets'].transpose(2,0,1))
    return np.stack(xx),np.stack(aa),np.stack(yy)


def train(root,key,w,chosen,ages,batch=64,tag='weights',skip=False):
    ids=[MENU.index(z) for z in chosen]
    nt=len(ids)
    names=[Path(root)/tag/f'{key}_{w}_{j}.npz' for j in ages]
    names[0].parent.mkdir(exist_ok=True,parents=True)
    if skip and all(f.is_file() for f in names):
        for f in names:
            with np.load(f) as z:
                np.testing.assert_equal(z['chosen'],chosen)
        return
    original=pack([init(key,s,j,w) for s in range(2) for j in ids])
    x,a,y=material(root,key)
    y=y[:,ids]
    center=y.mean((2,3),keepdims=True,dtype=np.float64)
    scale=y.std((2,3),keepdims=True,dtype=np.float64)
    assert scale.min()>.005
    y=ten((y-center)/scale)
    x,a=ten(x),ten(a)
    streams=torch.as_tensor(np.stack([random(key,s,72).integers(x.shape[1],
                 size=(max(ages),batch),dtype=np.int64) for s in (0,1)],1),device=DEVICE)
    schools=torch.arange(2,device=DEVICE)[:,None]
    opt=torch.optim.Adam(original,lr=.003,fused=DEVICE=='cuda')
    def snap(j):
        nm=names[ages.index(j)]
        t=nm.with_suffix('.part.npz')
        data=[f.detach().cpu().numpy() for f in original]
        assert all(np.all(np.isfinite(f)) for f in data)
        np.savez(t,*data,center=center.squeeze((2,3)),scale=scale.squeeze((2,3)),chosen=chosen)
        t.replace(nm)
    if 0 in ages:
        snap(0)
    rows=torch.arange(nt,device=DEVICE)[None,:,None]
    for j in range(max(ages)):
        p=streams[j]
        def broadcast(mat):
            g=mat[schools,p]
            return g[:,None].expand(-1,nt,-1,-1,-1).reshape(2*nt,*g.shape[1:])
        idx=y[schools[:,None],rows,p[:,None]].reshape(2*nt,batch,-1)
        opt.zero_grad(set_to_none=True)
        pred=predict(broadcast(x),broadcast(a),original)
        (pred-idx).square().mean((1,2)).sum().backward()
        opt.step()
        if j+1 in ages:
            snap(j+1)


def weights(root,key,w,age,tag='weights'):
    f=Path(root)/tag/f'{key}_{w}_{age}.npz'
    with np.load(f) as z:
        ps=[ten(z[f'arr_{i}']) for i in range(8)]
        return ps,z['center'],z['scale'],list(z['chosen'])


def test(root,w=24,age=384):
    start=time.perf_counter()
    train(root,0,w,MENU,(0,64,age))
    print('seconds',w,round(time.perf_counter()-start,3),flush=True)
    with np.load(src(root,0,'test')) as z:
        x,a=map(ten,vista(z['graph'][:512]))
        y=z['targets'][:512].transpose(2,0,1)
    for j in (64,age):
        ps,c,s,names=weights(root,0,w,j)
        with torch.no_grad():
            n=len(c.ravel())
            pred=predict(x.expand(n,-1,-1,-1),a.expand(n,-1,-1,-1),ps)
            out=pred.cpu().numpy().reshape(2,-1,*y.shape[1:])
            out=out*s[...,None,None]+c[...,None,None]
            out=out[:,:len(y)]
            mse=(((out-y)**2).mean((0,2,3))/y.var((1,2)))**.5
            skill=np.take_along_axis(y[None],out.argmax(-1)[...,None],-1).mean((0,2,3))
            ratio=(skill-y.mean((1,2)))/(y.max(-1).mean(1)-y.mean((1,2)))
            print(j,'rmse',mse.round(2),'gain',ratio.round(2),flush=True)


if __name__=='__main__':
    test(Path(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]))
