"""A pair of learned markets for succession and receipts.
P7-C003 · Codex (GPT-6)."""
from pathlib import Path
import numpy as np
import torch
from torch import nn
import sys

S,C,J,D,E,K,P,N,LOW,HIGH=range(10)
POINTS=(0,8,32,128,512,2048,4096)
torch.set_num_threads(1)


def roles(k):
    # High account, low account, repeat. Training sets are independent.
    return np.tile(np.array([1.,0.],np.float32),k).reshape(2*k,1)


def examples(rng,who,n,escrow=.05,cover=.875,info=.875,access=.75):
    a=rng.random((len(who),n,16),dtype=np.float32)
    data=a[:,:,:10].copy()
    data[:,:,S]=a[:,:,S]<.5
    data[:,:,C]=a[:,:,C]<access
    data[:,:,J]=np.where(a[:,:,J]<info,who,1.-who)
    data[:,:,D]=np.where(a[:,:,D]<info,1.-who,who)
    data[:,:,E]=a[:,:,E]<escrow
    data[:,:,P]=np.where(a[:,:,P]<cover,data[:,:,S],1.-data[:,:,S])
    sizes=(a[:,:,N]*5).astype(int)
    data[:,:,N]=sizes/4.
    low=np.min(a[:,:,10:12],axis=-1)
    high=np.max(a[:,:,10:12],axis=-1)
    for j in range(4):
        v=a[:,:,12+j]
        low=np.where(sizes>j,np.minimum(v,low),low)
        high=np.where(sizes>j,np.maximum(v,high),high)
    data[:,:,LOW]=low
    data[:,:,HIGH]=high
    return data


def physical(data,who):
    keep=data[:,:,S]*data[:,:,C]
    top=keep*data[:,:,J]+(1.-keep)*data[:,:,D]
    amount=data[:,:,LOW]+top*(data[:,:,HIGH]-data[:,:,LOW])
    paid=np.where(data[:,:,E]>0.,data[:,:,K],amount)
    return np.where(who==1.,paid,1.-paid)


class Group(nn.Module):
    def __init__(self,n,width,depth,activation='relu'):
        super().__init__()
        self.act={'relu':torch.relu,'tanh':torch.tanh,'silu':nn.functional.silu}[activation]
        dims=[10]+depth*[width]+[1]
        self.theta=nn.ParameterList()
        for i,(k,j) in enumerate(zip(dims,dims[1:])):
            u=torch.randn(n,k,j)*(1./k)**.5
            if j==1:
                u.zero_()
            self.theta.append(nn.Parameter(u))
            self.theta.append(nn.Parameter(torch.zeros(n,1,j)))

    def forward(self,x):
        v=2.*x-1.
        for j in range(0,len(self.theta),2):
            v=torch.baddbmm(self.theta[j+1],v,self.theta[j])
            if j<len(self.theta)-2:
                v=self.act(v)
        return v.squeeze(-1)

    def save(self,path):
        np.savez(path,**{f'p{i}':t.detach().numpy() for i,t in enumerate(self.theta)})

    @torch.no_grad()
    def restore(self,path):
        pack=np.load(path)
        for i,v in enumerate(self.theta):
            v.copy_(torch.from_numpy(pack[f'p{i}']))
        return self

    @torch.no_grad()
    def value(self,x):
        return self(torch.from_numpy(x)).numpy().astype(np.float64)


def loss(model,x,u):
    pred=model(torch.from_numpy(x))
    gap=pred[:,::2]-pred[:,1::2]
    truth=torch.from_numpy(u[:,::2]-u[:,1::2])
    return ((gap-truth)**2).mean(1).sum()


def train(work,name,seed,pairs,width,depth,escrow,steps,batch=64,activation='relu',
          cover=.875,info=.875,access=.75):
    rng=np.random.default_rng([9244,seed])
    torch.manual_seed(45671+seed)
    who=roles(pairs)
    learner=Group(len(who),width,depth,activation)
    opt=torch.optim.Adam(learner.parameters(),lr=.004)
    for t in range(steps+1):
        if t in POINTS or t==steps:
            learner.save(work/f'appoint_{name}_{t}.npz')
        if t==steps:
            break
        x=examples(rng,who,batch,escrow,cover,info,access)
        u=physical(x,who)
        objective=loss(learner,x,u)
        opt.zero_grad(set_to_none=True)
        objective.backward()
        opt.step()
    print(name,steps,round(objective.item()/len(who),7),flush=True)
    return learner


if __name__=='__main__':
    path=Path(sys.argv[1])
    name=sys.argv[2]
    seed,n,width,depth=map(int,sys.argv[3:7])
    escrow=float(sys.argv[7])
    t=int(sys.argv[8])
    train(path,name,seed,n,width,depth,escrow,t)
