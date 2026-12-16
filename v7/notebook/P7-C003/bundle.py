"""Learn what to teach when assignments can be combined.
Codex (GPT-6) · P7-C003."""
from itertools import product
from pathlib import Path
import sys
import numpy as np
import torch
from torch import nn
from reports import residual,KEY,V,MARK,FACT,reward

SEED=19110491
N=96
# width, assignment after warmup, after 1024, c, teacher, loss, age
JOBS=[(16,j,j,.30,1,'pay',4096) for j in ('single','mixed','like')]
JOBS+=[(16,'quarter','quarter',.30,1,'pay',1024),
       (16,'single','mixed',.30,1,'pay',4096),
       (16,'single','like',.30,1,'pay',4096),
       (16,'mixed','single',.30,1,'pay',4096),
       (16,'single','single',0.,1,'pay',1024),
       (16,'single','single',.30,-1,'pay',1024)]
JOBS+=[(w,j,j,.30,1,'pay',1024) for w in [5,40] for j in ['single','mixed','like']]
JOBS+=[(16,j,j,.30,1,'optimal',1024) for j in ['single','mixed','like']]
AGES={0,64,256,512,1024,1280,2048,4096}
BITS=np.array(list(product([-1.,1.],repeat=2)),np.float32)


def encoded(items):
    # Histograms implement sum of learned site vectors divided by number
    # of sites. They do not supply advocacy or agreement.
    out=[]
    for sent,key in items:
        x=np.column_stack([sent,key])
        counts=(x[:,None]==BITS[None]).all(2).mean(0)
        assert abs(counts.sum()-1)<1.e-6
        out.append(counts)
    return torch.tensor(np.asarray(out),dtype=torch.float32)


TRAIN=encoded([(row,KEY) for row in V])


def other(sign,n=10,k=1):
    # Balanced questions, k pro-party corrections on inverted list.
    key=np.tile([1.,-1.],n//2)
    row=-key.copy()
    row[np.flatnonzero(key==sign)[:k]]=sign
    return (row,key)


def assess():
    key=other(1)[1]
    obs=[(key,key),other(1),other(-1)]
    # Every balanced 10-site type. Number of matching positives and
    # matching negatives ranges from 0 to 5 independently.
    for i,j in product(range(6),repeat=2):
        y=np.r_[np.ones(5),-np.ones(5)]
        z=-y.copy()
        z[:i]=1
        z[5:5+j]=-1
        obs.append((z,y))
    return encoded(obs)


EXTRA=assess()


class News(nn.Module):
    def __init__(self,n,width,seed):
        super().__init__()
        self.n=n
        self.size=width
        rng=np.random.default_rng([9318106,width,seed])
        self.par=nn.ParameterList()
        for i,(a,b) in enumerate([(2,width),(width+2,width),(width,2)]):
            v=rng.standard_normal((n,a,b),dtype=np.float32)/np.sqrt(np.float32(a))
            if i==2:
                v*=0.
            self.par.append(nn.Parameter(torch.from_numpy(v)))
            # Bias essential to allow an even function of the pair at one site.
            bias=.2*rng.standard_normal((n,1,b),dtype=np.float32) if i==0 else np.zeros((n,1,b),np.float32)
            self.par.append(nn.Parameter(torch.from_numpy(bias)))
        self.bits=torch.from_numpy(BITS).expand(n,-1,-1)
        self.b=torch.tensor([1.,-1.]).repeat(n//2)[:,None,None]

    def forward(self,signals=TRAIN):
        n=self.n
        u,d,w,e,y,f=self.par
        phi=torch.tanh(torch.baddbmm(d,self.bits,u))
        m=torch.bmm(signals.expand(n,-1,-1),phi)
        sites=m.shape[1]
        trade=torch.tensor([-1.,1.]).repeat_interleave(sites).view(1,-1,1)
        x=torch.cat([m.repeat(1,2,1),self.b.expand(-1,2*sites,-1),trade.expand(n,-1,-1)],2)
        h=torch.tanh(torch.baddbmm(e,x,w))
        return torch.baddbmm(f,h,y)


def bought(bid,d,kind,c,loss):
    def part(which,actual):
        direction=residual(which,actual,c,loss)
        return direction.detach()*which
    if kind=='single':
        return part(bid,d).mean(1)
    n=len(bid)
    if kind=='like':
        return part(bid.reshape(n,16,2).mean(2),d.reshape(n,16,2).mean(2)).mean(1)
    assert kind in ('quarter','mixed')
    count=4 if kind=='quarter' else 16
    b=bid.reshape(n,2,16)
    q=d.reshape(n,2,16)
    tied=part(b[:,:,:count].mean(1),q[:,:,:count].mean(1)).sum(1)*2
    if count<16:
        tied+=part(b[:,:,count:],q[:,:,count:]).sum((1,2))
    return tied/32


def execute(work,j,n=N,seed=SEED):
    w,initial,later,c,t,rule,steps=JOBS[j]
    rng=np.random.default_rng([381037,seed])
    model=News(2*n,w,seed)
    opt=torch.optim.Adam(model.parameters(),lr=.006)
    cash=reward(n,t)
    bank={}
    for i in range(-192,steps+1):
        if i in AGES:
            with torch.no_grad():
                a=model().numpy().astype(float)
                bank[str(i)]=a.reshape(2*n,2,16,2)
                bank['long'+str(i)]=model(EXTRA).numpy().astype(float).reshape(2*n,2,-1,2)
                if i in (1024,4096):
                    bank.update({str(i)+'_'+k:p.detach().numpy().copy()
                                 for k,p in model.named_parameters()})
        if i==steps:
            break
        ids=rng.integers(16,size=(2*n,32,2))
        ids[:,(16 if i>=0 else 0):,:]+=16
        loc=torch.from_numpy(ids.reshape(2*n,-1))
        r=torch.arange(2*n)[:,None]
        arr=model()[r,loc]
        actual=cash[r,loc]
        val=arr[:,::2]-arr[:,1::2]
        d=actual[:,::2]-actual[:,1::2]
        kind='single' if i<0 else initial if i<1024 else later
        cost=bought(val[:,:,0],d,kind,0. if i<0 else c,rule)
        pred=.5*(val[:,:,1]-d).square().mean(1)
        opt.zero_grad(set_to_none=True)
        (cost+pred).sum().backward()
        opt.step()
        if i+1 in (0,768,2048):
            opt.param_groups[0]['lr']*=.35
    np.savez(work/f'bundle_{j}.npz',**bank)
    print(j,flush=True)


def verify():
    assert np.allclose(TRAIN.numpy()@BITS[:,0],MARK)
    assert np.allclose(TRAIN.numpy()@(BITS[:,0]*BITS[:,1]),FACT)
    assert np.allclose(EXTRA[:3].numpy()@BITS[:,0],[0,.2,-.2])
    assert np.allclose(EXTRA[:3].numpy()@(BITS[:,0]*BITS[:,1]),[1,-.8,-.8])
    assert np.array_equal(TRAIN.numpy(),encoded([(v[::-1],KEY[::-1]) for v in V]).numpy())


if __name__=='__main__':
    verify()
    for j in list(map(int,sys.argv[2:])) or range(len(JOBS)):
        execute(Path(sys.argv[1]),j)
