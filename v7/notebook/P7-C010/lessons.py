"""P7-C010. Correction from one or two requested differences of means."""
import sys
from pathlib import Path
import numpy as np
from base import random,check_finite
from pilot import panel,prices,codes,train,LEVELS,FEE,C,SIZE,testcards,forecast,summary
from mlp import torch,forward,ten


def loadw(path):
    with np.load(path) as f:
        return [ten(f[f'arr_{j}']) for j in range(6)],f['keys']


def angle(n,d):
    t=np.asarray(d)*2.
    return t/(np.hypot(n,t)+n)


def orientations(r):
    x=np.stack([np.ones_like(r),-np.asarray(r)],-1)
    return x/np.linalg.norm(x,axis=-1,keepdims=True)


def frame(u):
    return np.stack([u,np.stack([-u[...,1],u[...,0]],-1)],-2)


def premium(p):
    return np.stack([(p[...,1]-p[...,0]).mean(-1),
                     (p[...,1,:]-p[...,0,:]).mean(-1)],-1)


# Each row of a lesson design is the difference in the probabilities
# of X,D, respectively. Opposite independent lotteries (1 +/- u)/2.
def cards(design,ld,lz):
    n,m,_=design.shape
    d,z=codes(ld,lz)[:2]
    contrasts=np.stack([z,d],-1)
    coef=design@contrasts.T/SIZE
    return ten(coef)


def learn(params,ld,lz,design,report,checkpoints,rate=.003,
          read=None,optim='adam'):
    # Fresh optimizer, same weights. Price by average over all certified codes.
    weights=[p.clone().requires_grad_() for p in params]
    assert len(weights[0])==len(design)==len(report)
    layout=codes(ld,lz)[2]
    x=ten(panel(0.)).expand(len(report),-1,-1)
    if read is None:
        read=x
    coef=cards(design,ld,lz)
    target=ten(report)
    if optim=='adam':
        opt=torch.optim.Adam(weights,lr=rate,fused=x.is_cuda)
    elif optim=='sgd':
        opt=torch.optim.SGD(weights,lr=rate)
    else:
        opt=None
        assert optim=='unit'
    ans=[]
    for stage in range(max(checkpoints)+1):
        if stage in checkpoints:
            with torch.no_grad():
                ans.append(prices(read,weights,layout).cpu().numpy())
        if stage==max(checkpoints):
            break
        if opt:
            opt.zero_grad(set_to_none=True)
        y=forward(x,weights)
        pred=torch.bmm(coef,y)[...,0]
        if opt:
            (pred-target).square().sum().backward()
            opt.step()
        else:
            # Per agent, take a fraction of the step fitting the linearization.
            # Normalize by total squared size of the gradient of ONE report.
            assert pred.shape[1]==1
            with torch.no_grad():
                resid=(pred-target).squeeze(1)
            grad=torch.autograd.grad(pred.sum(),weights)
            with torch.no_grad():
                norm=sum(i.square().sum((-1,-2)) for i in grad)
                step=rate*resid/norm.clamp_min(1e-7)
                for w,g in zip(weights,grad):
                    w.sub_(g*step[:,None,None])
    return np.stack(ans)


def try_cases(src):
    for i,w in ((0,64),(0,8),(1,64),(2,64)):
        s=1. if i==0 else .6
        p=src/'scratch'/f'weightsfleet{i}{int(s*10)}_{w}_21000.npz'
        params,keys=loadw(p)
        ld,lz=[(1,1),(4,1),(1,4)][i]
        for opt,rate in (('adam',.003),('sgd',.04),('unit',.5)):
            for r in (angle(.10,.45),angle(.5,.30),0.,-1.):
                u=np.tile(orientations(r),(len(keys),1,1))
                rep=np.zeros((len(keys),1))
                p=learn(params,ld,lz,u,rep,(0,16,128),rate=rate,optim=opt)[:,:,0]
                v=premium(p)
                val=summary(p)
                print(i,w,opt,round(r,2),v[-1].mean(0).round(3),
                    val['keep'][-1].mean().round(2),
                    (np.abs((v[-1]*u[:,0]).sum(-1))).mean().round(4),flush=True)


if __name__=='__main__':
    try_cases(Path(sys.argv[1]))
