"""Single-board regressors. No oracle, search or lookahead in move selection."""
from pathlib import Path
import sys
import numpy as np
import torch
from torch import nn
from game import Game

torch.set_num_threads(1)
CONFIG={'free':(64,32,2),'split':(64,32,2),'two':(64,32,2),
        'wide':(128,64,32,16),'small':(32,8),'last':(64,32,2),
        'held':(128,64,32,16)}
CHECKS=(0,500,2000,5000)
SEEDS=range(91000,91012)


class Net(nn.Module):
    def __init__(self,kind):
        super().__init__()
        self.kind=kind
        shape=(18,*CONFIG[kind])
        self.trunk=nn.ModuleList(nn.Linear(a,b) for a,b in zip(shape,shape[1:]))
        self.head=nn.Linear(shape[-1],1)
        if kind in ['split','two']:
            with torch.no_grad():
                self.head.weight.copy_(torch.tensor([[1.,-1.]]))
                self.head.bias.zero_()
            self.head.requires_grad_(False)

    def step(self,x,i):
        z=self.trunk[i](x)
        if i==len(self.trunk)-1 and CONFIG[self.kind][-1]==2:
            return nn.functional.softplus(z,beta=3)
        return z.relu()

    def forward(self,x):
        h=[]
        for i in range(len(self.trunk)):
            x=self.step(x,i)
            h.append(x)
        return self.head(x)[:,0],h


def sample(g,kind,seed):
    torch.manual_seed(seed)
    gen=torch.Generator().manual_seed(seed+262)
    net=Net(kind)
    x=torch.from_numpy(g.x)
    y=torch.tensor(g.last if kind=='last' else g.score,dtype=torch.float32)
    comps=torch.tensor(g.pair,dtype=torch.float32)
    idx=torch.as_tensor(np.flatnonzero((g.part>=0)&((kind!='held')|(g.part!=2))))
    opt=torch.optim.AdamW(net.parameters(),lr=.004,weight_decay=.002)
    for t in range(max(CHECKS)+1):
        if t in CHECKS:
            with torch.no_grad():
                z,h=net(x)
                yield t,net,g.quality(z.numpy()),float(((z[idx]-y[idx])**2).mean().sqrt())
        if t==max(CHECKS):
            break
        if t in (2800,4000,4700):
            opt.param_groups[0]['lr']*=.25
        ids=idx[torch.randint(len(idx),(512,),generator=gen)]
        z,h=net(x[ids])
        err=z-y[ids]
        loss=err.square().mean()
        if kind=='two':
            # Equal average of two ticket prices, (2,-1) and (1,-2), normalized by 1.5.
            loss=loss+((h[-1].sum(1)-comps[ids].sum(1))/3).square().mean()
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()


def save(g,kind,seed,dest):
    path=Path(dest)/kind/f'{seed}.npz'
    path.parent.mkdir(parents=True,exist_ok=True)
    if path.exists():
        return
    rec={}
    for t,net,q,rm in sample(g,kind,seed):
        rec.update({f'{t}_{k}':z.detach().numpy().copy() for k,z in net.state_dict().items()})
        rec[f'{t}_scores']=np.r_[q,rm]
    tmp=path.with_suffix('.part.npz')
    np.savez(tmp,**rec)
    tmp.replace(path)
    print(kind,seed,flush=True)


def load(folder,kind,seed,t=5000):
    net=Net(kind)
    with np.load(Path(folder)/kind/f'{seed}.npz') as ar:
        net.load_state_dict({k:torch.tensor(ar[f'{t}_{k}']) for k in net.state_dict()})
    net.eval()
    return net


if __name__=='__main__':
    g=Game()
    for seed in SEEDS[int(sys.argv[2])::int(sys.argv[3])]:
        for model in sys.argv[4:] or CONFIG:
            save(g,model,seed,sys.argv[1])
