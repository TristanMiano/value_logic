"""Which layers transmit a correction? Follow-up diagnostics for P7-C009."""
from pathlib import Path
import sys

import numpy as np
import torch
from common import table, stamp, check_finite
from lesson import tensors, price, perturbed, CORRECT, matrices, WIDTHS
from news import initial


def cosine(a,b):
    return (a*b).sum(-1)/(a.norm(dim=-1)*b.norm(dim=-1))


def parts(raw,menus):
    theta=[tensors(t).requires_grad_() for t in raw]
    xp=price(theta,menus,0)
    yp=price(theta,menus,1)[:,1]
    c=xp[:,0,1]
    gx=torch.autograd.grad(c.sum(),theta)
    gy=torch.autograd.grad(yp[:,2:].mean(1).sum(),theta)
    u,v=(torch.stack([a.flatten(1).square().sum(-1) for a in g],-1).reshape(len(c),3,2).sum(-1)
         for g in (gx,gy))
    k=torch.stack([(a*b).flatten(1).sum(-1) for a,b in zip(gx,gy)],-1)
    k=k.reshape(len(c),3,2).sum(-1)
    assert not k[:,-1].any()
    common=k.sum(-1)/u.sum(-1)
    w=theta[-2].detach()
    angle=cosine(w[...,0],w[...,1])
    total=u.sum(-1)
    with torch.no_grad():
        step=[-c[:,None,None]*t/total[:,None,None] for t in gx]
        gp1=price(perturbed(theta,step,CORRECT),menus,1)[:,1]
        diff=(gp1-yp)[:,2:].mean(-1)
        z=yp[:,2:].mean(-1)
        def delta(index):
            h=[d if j//2==index else torch.zeros_like(d) for j,d in enumerate(step)]
            return price(perturbed(theta,h,CORRECT),menus,1)[:,1,2:].mean(-1)-z
        ans=dict(angle=angle,cosign=angle>0,shared=common,sign=common>0,
                 flip=(common>0)!=(angle>0),first=k[:,0]/total,second=k[:,1]/total,
                 first_active=k[:,0]>0,second_active=k[:,1]>0,
                 own1=u[:,0]/total,own2=u[:,1]/total,own3=u[:,2]/total,
                 delta=diff,first_change=delta(0),second_change=delta(1),
                 start=c,appointment=z,realized=(diff<0)==(angle>0))
    return {k:v.detach().cpu().numpy().astype(float) for k,v in ans.items()}


def run(out,start,n):
    torch.use_deterministic_algorithms(True)
    torch.set_num_threads(1)
    rows=[]
    for width in WIDTHS:
        draws={'initial':[],'trained':[]}
        for lo in range(start,start+n,16):
            keys=range(lo,lo+16)
            m=tensors(matrices(keys))
            stride=m.shape[0]//16
            initial_cases=m[::stride]
            for rep in range(3):
                fresh=[np.stack(v) for v in zip(*(initial(s,width,rep,0) for s in keys))]
                with np.load(out/'scratch'/f'l_{lo}_{width}_{rep}.npz') as f:
                    done=[a[::stride] for a in f.values()]
                draws['initial'].append(parts(fresh,initial_cases))
                draws['trained'].append(parts(done,initial_cases))
        for mode,data in draws.items():
            m={k:np.stack([a[k] for a in data]).reshape(-1,3,16).transpose(0,2,1).reshape(n,3)
               for k in data[0]}
            check_finite(*m.values())
            stamp(out,'kernels_'+mode+str(width),**m)
            row=dict(mode=mode,width=width,**{k:t.mean() for k,t in m.items()})
            row['correlation']=np.corrcoef(m['angle'].ravel(),m['shared'].ravel())[0,1]
            rows.append(row)
    table(out,'pathway',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]))
