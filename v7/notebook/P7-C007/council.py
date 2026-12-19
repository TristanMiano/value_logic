"""Learn to value proposals from their earnings and bid for information."""
from pathlib import Path
import argparse
import time
import numpy as np
import torch
from torch import nn
from torch.nn import functional as F

from charter_market import load_group,market,oracle,answer,HARBOR
from support import child,stamp


def signal(z,visible,mode='joint'):
    now = z['offer'] if visible else z['offer']*HARBOR
    habit = z['revised'] if visible else z['silent']
    # No information in the first column other than the presence of the posting.
    ones = z['old'][...,:1]
    if mode in ('split','products'):
        basic = np.concatenate([z['old'],now],axis=-1)
        if mode=='split':
            return np.concatenate([basic*int(not visible),basic*int(visible)],axis=-1)
        i,j = np.triu_indices(basic.shape[-1],1)
        return np.concatenate([basic, basic[...,i]*basic[...,j]],axis=-1)
    if mode=='joint':
        x = [z['old'],now,z['past'],habit]
    elif mode=='state':
        x = [ones,now[...,:1],now[...,3:],z['past'],habit]
    elif mode=='news':
        x = [z['old'],now]
    elif mode=='matched':
        # Smaller input. Present state, visibility and harbor information.
        x = [ones,now[...,:1],now[...,3:],habit]
    else:
        raise ValueError(mode)
    return np.concatenate(x,axis=-1)


def read(W,z,told,mode):
    return signal(z,told,mode)@W


def fit(z,mode='joint',ridge=.001):
    # One unpartitioned map prices the two stages, using earnings as the label.
    scale = answer(z,z['truth'])
    n,b = scale.shape
    f = np.concatenate([signal(z,g,mode) for g in [False,True]],axis=1)
    d = np.tile(z['delta'],(1,2,1))
    x = (f[...,None]*d[...,None,:]).reshape(n,2*b,-1)
    xt = np.swapaxes(x,1,2)
    xtx = xt@x
    target = xt@np.tile(scale,(1,2))[...,None]
    return np.linalg.solve(xtx+ridge*np.eye(xtx.shape[-1]),target).reshape(n,-1,4)


def student(z,W,mode='joint'):
    return answer(z,read(W,z,False,mode)),answer(z,read(W,z,True,mode))


def questions(z,W):
    x = z['delta']
    # The gate has the unsigned anticipated advantage of its own preferred contract
    # and observations available before disclosure. No true market, law or labels.
    prior = answer(z,read(W,z,False,'joint'))
    return np.concatenate([z['old'][...,1:3],z['offer'][...,3:],
                           2*x,np.abs(2*x),2*prior[...,None],2*np.abs(prior[...,None])],axis=-1)


def saving(z,W):
    no,yes = student(z,W)
    return ((yes>0).astype(float)-(no>0))*answer(z,z['truth'])


def weights(n,h,dim,seed):
    g = torch.Generator().manual_seed(seed)
    return [torch.randn(n,dim,h,generator=g)/np.sqrt(dim),
            torch.randn(n,1,h,generator=g)*.1,
            torch.randn(n,h,1,generator=g)*.01,
            torch.zeros(n,1,1)]


def bid(a,x):
    u,b,v,c = a
    return F.relu(x.bmm(u)+b).bmm(v).squeeze(-1)+c.squeeze(-1)


def price(a,x):
    u,b,v,c = a
    return (.10*(np.maximum(0,x@u+b)@v+c)).squeeze(-1)


def train_gate(archive,targets,seed,dev,steps=520,batch=96,h=32):
    n,b,d = archive.shape
    x = torch.as_tensor(archive,device=dev,dtype=torch.float32)
    y = torch.as_tensor(targets/.1,device=dev,dtype=torch.float32)
    a = [nn.Parameter(p.to(dev)) for p in weights(n,h,d,seed)]
    opt = torch.optim.Adam(a,lr=.008,foreach=False)
    g = torch.Generator(device=dev).manual_seed(seed+1)
    for step in range(steps):
        ids = torch.randint(b,(n,batch),device=dev,generator=g)
        guess = bid(a,x.gather(1,ids[...,None].expand(-1,-1,d)))
        loss = (guess-y.gather(1,ids)).square().mean(dim=1).sum()
        if step==steps*4//5:
            opt.param_groups[0]['lr'] = .002
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()
    return [p.detach().cpu().numpy() for p in a]


def campaign(root,folder,tasks,key,group=16,count=None,dev='cuda',steps=520):
    torch.use_deterministic_algorithms(True)
    torch.backends.cuda.matmul.allow_tf32 = False
    people,kinds,starts,settings = load_group(folder,tasks,count)
    origin = time.perf_counter()
    for j in range(0,len(kinds),group):
        ix = slice(j,j+group)
        g,rates = people[ix],settings[ix]
        market_seed = child(key,111,j)
        train = market(g,rates,np.random.default_rng(market_seed),2048)
        coeff = {mode:fit(train,mode) for mode in ['state','news','joint','matched','split','products']}
        early = {k:v[:,:64] for k,v in train.items()}
        coeff.update({'early_'+m:fit(early,m) for m in ['state','news','joint','split','products']})
        cal = market(g,rates,np.random.default_rng(child(key,117,j)),6144)
        x = questions(cal,coeff['joint'])
        target = saving(cal,coeff['joint'])
        # An alternative disclosure. Replace gross food by settled food. No g in it.
        settled = train['delta'].copy()
        settled[...,0] = answer(train,train['offer'])
        xt = settled.transpose(0,2,1)
        stmt = np.linalg.solve(xt@settled+.001*np.eye(4),
                               xt@answer(train,train['truth'])[...,None])
        coeff['bill'] = stmt
        gate = train_gate(x,target,child(key,112,j),dev,steps)
        stamp(root,f'council_{j:04d}',genes=g,kinds=kinds[ix],origins=starts[ix],
              rates=rates,gate_u=gate[0],gate_b=gate[1],gate_v=gate[2],
              gate_c=gate[3],first=j,key=key,**coeff)
        if j%(group*4)==0:
            print(j,kinds[j],round(time.perf_counter()-origin,1),flush=True)


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('root',type=Path)
    p.add_argument('folder',type=Path)
    p.add_argument('--tasks',nargs='+')
    p.add_argument('--key',type=int,required=True)
    p.add_argument('--group',type=int,default=32)
    p.add_argument('--steps',type=int,default=520)
    p.add_argument('--count',type=int)
    p.add_argument('--device',default='cuda')
    a = p.parse_args()
    campaign(a.root,a.folder,a.tasks,a.key,a.group,a.count,a.device,a.steps)
