"""Unassigned roles with nonlinear readers. P7-C006, Codex (GPT-6)."""
from pathlib import Path
import numpy as np
import torch
from carrier import PERMS,BASIS
from torch.nn import functional as F


def setup(device):
    torch.set_num_threads(1)
    torch.backends.cuda.matmul.allow_tf32=False
    torch.backends.cudnn.allow_tf32=False
    torch.use_deterministic_algorithms(True)
    return torch.tensor(PERMS,dtype=torch.float32,device=device)


def contexts(gen,trial,unit,p,stick,sigma=0.):
    # iid standard normals for the prices, normalize, and five assignment draws.
    r,n=trial
    data=torch.randn((r,n,4),generator=gen,device=unit.device)
    q=3.**.5*F.normalize(data[...,:3],dim=-1)
    if sigma:q=q*torch.exp(sigma*data[...,3:]-sigma*sigma)
    old,new,st,cert,actual=torch.rand((5,r,n),generator=gen,device=unit.device).unbind()
    i=(24*old).long()
    j=(24*new).long()*(st>=stick)
    b=((cert<.75)*p+(cert>.875).float())
    c=j+24*(cert>=.75).long()+24*(cert>.875).long()
    u=(q.unsqueeze(-2)@unit[i]).squeeze(-2)
    active=(unit[j]@u.unsqueeze(-1)).squeeze(-1)
    y=torch.where((actual<b)[...,None],active,q)
    t=b[...,None]*active+(1-b[...,None])*q
    return i,j,c,q,u,y,t


def normalize(w):
    return w/((w*w).mean((1,2,3),keepdim=True)*w.shape[2]).sqrt()


def apply(parameters,i,c,q,old_bias=None,offset=True):
    # For transmitting h, q has old system order. A constant allows old-system
    # metadata to travel without order value if the network chooses to send it.
    W,B,D=parameters
    row=torch.arange(len(i),device=i.device)[:,None]
    e=normalize(W)
    h=(q.unsqueeze(-2)@e[row,i,:3]).squeeze(-2)
    if W.shape[2]==4 and offset:
        h=h+e[row,i if old_bias is None else old_bias,3]
    if B.shape[-1]:
        z=F.gelu((h@B[:,:-1])+B[:,None,-1])
        f=torch.cat([h,z],dim=-1)
    else:f=h
    return (f.unsqueeze(-2)@D[row,c]).squeeze(-2),h,f


def fit(seed,r,unit,width=3,hidden=48,bias=True,p=.36,stick=0.,steps=4000,batch=192,
        measure_at=(),forecast=False,sigma=0.):
    device=unit.device
    init=torch.Generator(device=device).manual_seed(3*seed)
    g=torch.Generator(device=device).manual_seed(3*seed+1)
    def learn(x):return x.requires_grad_()
    def noise(*args):
        return torch.randn((r,*args),generator=init,device=device)
    w=noise(24,3,width)*.4
    if bias:w=F.pad(w,(0,0,0,1))
    tensors=[learn(w),learn(noise(width+1,hidden)*.5),learn(noise(72,width+hidden,3)*.04)]
    opt=torch.optim.Adam(tensors,lr=.012,foreach=False)
    for epoch in range(1,steps+1):
        if epoch in (int(steps*.65),int(steps*.9)):
            opt.param_groups[0]['lr']*=.28
        i,j,c,q,u,y,t=contexts(g,(r,batch),unit,p,stick,sigma)
        out=apply(tensors,i,c,q)[0]
        loss=((out-(t if forecast else y))**2).mean((1,2)).sum()
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()
        if epoch in measure_at or epoch==steps:
            assert all(torch.isfinite(z).all() for z in tensors)
            yield epoch,[z.detach() for z in tensors]


def cheap(params,unit,p=.36,stick=0.,seed=77,n=4096):
    gen=torch.Generator(device=unit.device).manual_seed(seed)
    i,j,c,q,u,y,t=contexts(gen,(len(params[0]),n),unit,p,stick)
    f,h,z=apply(params,i,c,q)
    close=apply(params,i,j+48,q)[0]
    actual=(close.unsqueeze(-2)@unit[j]).squeeze(-2)
    open0=apply(params,i,j+24,q)[0]
    coef=normalize(params[0])
    power=(coef[:,:,3:]**2).sum(2).mean()
    return np.round([float(a) for a in [((f-t)**2).mean(),((actual-u)**2).mean(),
                ((open0-q)**2).mean(),(actual*q).mean(),power]],4)
