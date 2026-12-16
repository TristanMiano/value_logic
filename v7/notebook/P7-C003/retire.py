"""Private right to choose the exercises facing a successor.
P7-C003 · Codex (GPT-6)."""
from pathlib import Path
import sys
import numpy as np
import torch
from bundle import N,News,EXTRA,bought
from reports import reward,residual

SEED=3760208
STAGES=[('single',1),('mixed',1),('single',-1)]
DOSE=[.20,.40,.50,.60,.70,.80,.90,1.10]
JOBS=[(j,x) for j in range(3) for x in (DOSE if j==0 else [DOSE[0],DOSE[-1]])]


def step(m,opt,kind,c,slots,d,amount=None):
    take=torch.arange(2*N)[:,None]
    loc=torch.from_numpy(slots.reshape(2*N,-1))
    a=m()[take,loc]
    y=d[take,loc]
    bid=a[:,::2]-a[:,1::2]
    goal=y[:,::2]-y[:,1::2]
    if amount is not None:
        total=.5*(bid[:,:,0]+amount)
        actual=.5*(goal+amount)
        term=(residual(total,actual,c,'pay').detach()*total).mean(1)
    else:
        term=bought(bid[:,:,0],goal,kind,c,'pay')
    pred=.5*(bid[:,:,1]-goal).square().mean(1)
    opt.zero_grad(set_to_none=True)
    (term+pred).sum().backward()
    opt.step()


@torch.no_grad()
def save(m,hist,s):
    hist['small'+s]=m().numpy()[:,:16].astype(float)
    hist['big'+s]=m(EXTRA).numpy()[:,:len(EXTRA)].astype(float)


def generate(work,j):
    activity,t=STAGES[j]
    rng=np.random.default_rng([806935,SEED])
    m=News(2*N,16,SEED)
    hist={}
    d=reward(N,t)
    for i in range(-576,1024):
        if i in (-576,-192):
            opt=torch.optim.Adam(m.parameters(),lr=.006)
        if i in (0,768):
            opt.param_groups[0]['lr']*=.35
        slots=rng.integers(16,size=(2*N,32,2))
        if i>=0:
            slots[:,16:]+=16
        elif i>=-192:
            slots+=16
        step(m,opt,'single' if i<0 else activity,0. if i<0 else .30,slots,d)
        if i+1 in [-192,0,64,256,512,1024]:
            save(m,hist,str(i+1))
    hist.update({k:v.detach().numpy() for k,v in m.named_parameters()})
    np.savez(work/f'publisher_{j}.npz',**hist)
    print('start',j,flush=True)


def close(work,k):
    j,value=JOBS[k]
    rng=np.random.default_rng([733520,SEED])
    m=News(2*N,16,SEED)
    hist={}
    with np.load(work/f'publisher_{j}.npz') as f:
        m.load_state_dict({key:torch.from_numpy(f[key]) for key in m.state_dict()})
        save(m,hist,'0')
        assert np.array_equal(hist['small0'],f['small1024'])
        assert np.array_equal(hist['big0'],f['big1024'])
    d=reward(N,0.)
    opt=torch.optim.Adam(m.parameters(),lr=.001)
    for i in range(2048):
        if i==1024:
            opt.param_groups[0]['lr']*=.35
        slots=rng.integers(16,size=(2*N,32,2))
        coin=2*rng.integers(2,size=(2*N,32))-1
        step(m,opt,'bank',.30,slots,d,torch.from_numpy(coin).float()*value)
        if i+1 in (8,32,128,512,1024,2048):
            save(m,hist,str(i+1))
    np.savez(work/f'retired_{k}.npz',**hist)
    print('close',k,flush=True)


if __name__=='__main__':
    w=Path(sys.argv[1])
    action=sys.argv[2]
    assert action in ['found','close']
    for j in list(map(int,sys.argv[3:])) or range(len(STAGES if action=='found' else JOBS)):
        (generate if action=='found' else close)(w,j)
