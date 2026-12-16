"""Forecasts, fee-sensitive decisions, and teaching one final reporter.
Codex (GPT-6) · P7-C003."""
from itertools import product
import numpy as np
import torch
from torch import nn

torch.set_num_threads(1)
V=np.array(list(product([-1.,1.],repeat=4)),np.float32)
KEY=np.array([1.,1.,-1.,-1.],np.float32)
MARK=V.mean(1)
FACT=V@KEY*.25
TRUE=int(FACT.argmax())
FALSE=int(FACT.argmin())


def pupils():
    # Four cue-specific logits, one square loss descent step on a full
    # set of four lessons. At rate one the fitted logit is the target.
    raw=np.broadcast_to(np.array([1.,-1.])[:,None,None],(2,len(V),4))
    trained=raw-(raw-V[None])
    assert np.array_equal(np.sign(trained),np.repeat(V[None],2,axis=0))


class Manager(nn.Module):
    def __init__(self,b,w,seed):
        super().__init__()
        rng=np.random.default_rng([35718,seed,w])
        dims=[4,w,w,2]
        self.par=nn.ParameterList()
        for i,(k,h) in enumerate(zip(dims,dims[1:])):
            u=rng.standard_normal((b,k,h),dtype=np.float32)/np.sqrt(np.float32(k))
            if i==2:
                u*=0.
            self.par.append(nn.Parameter(torch.from_numpy(u)))
            self.par.append(nn.Parameter(torch.zeros(b,1,h)))

    def forward(self,x):
        v=x
        for i in range(0,6,2):
            v=torch.baddbmm(self.par[i+1],v,self.par[i])
            if i<4:
                v=torch.tanh(v)
        return v


def lessons(n):
    sign=np.tile(np.array([1.,-1.],np.float32),n)
    # Explicit factual and advocacy scores, no cross-term or payable amount.
    x=np.empty((2*n,32,4),np.float32)
    x[:,:,0]=sign[:,None]
    x[:,:,1]=np.tile(MARK,2)
    x[:,:,2]=np.tile(FACT,2)
    x[:,:,3]=np.repeat([-1.,1.],16)
    return torch.from_numpy(x)


def reward(n,pressure=1.):
    x=lessons(n)
    return .20*x[:,:,0]*x[:,:,1]+.80*x[:,:,2]*(1.+x[:,:,3])*pressure*.5


@torch.no_grad()
def values(model,n):
    return model(lessons(n)).numpy().astype(float).reshape(2*n,2,16,2)


def residual(b,d,c,kind):
    if kind=='plain':
        return b-d
    if kind=='pay':
        return (b-d)*(((b.abs()>c)|(c==0.))&(b.abs()<2.01))
    # Distance to nearest optimal score. Ties at the cut can be quoted
    # anywhere in [-c,c]. The price range covers all true differences.
    return torch.where(d.abs()>c+1.e-6,b-d,b-b.clamp(-c,c))


def run(n,seed,width,gap,teacher=1.,kind='optimal',age=1024,warm=128,
        bonus=None,full_warm=True):
    model=Manager(2*n,width,seed)
    x=lessons(n)
    opt=torch.optim.Adam(model.parameters(),lr=.006)
    rng=np.random.default_rng([83103,seed])
    d=reward(n,teacher)
    subsidy=np.random.default_rng([193210,seed])
    for i in range(warm+age+1):
        yield i-warm,model
        if i==age+warm:
            break
        # Different private comparisons per learner, matched across conditions.
        j=rng.integers(16,size=(2*n,32,2))
        live=rng.random((2*n,32))<.50
        if i<warm:
            live[:]=True
        gift=np.zeros_like(live)
        if i>=warm and bonus:
            gift=(~live)&(subsidy.random(live.shape)<.25)
            if bonus=='third':
                neutral=np.flatnonzero((MARK==0)&(FACT==0))[0]
                j[:,:,1][gift]=neutral
            else:
                assert bonus=='shift'
        loc=torch.from_numpy((j+16*live[...,None]).reshape(2*n,-1))
        b=torch.arange(2*n)[:,None]
        target=(d if i>=warm or not full_warm else reward(n))[b,loc]
        raw=model(x)
        phi=raw[b,loc]
        v=phi[:,::2]-phi[:,1::2]
        true=target[:,::2]-target[:,1::2]
        coeff=0. if i<warm else gap
        cash=.85*torch.from_numpy(gift).float()
        loss=residual(v[:,:,0]-cash,true-cash,coeff,kind)
        # First head trains on the stated fee law, the second always
        # predicts actual monetary differences on exactly the same data.
        direct=(loss.detach()*v[:,:,0]).mean(1)
        fact=.5*((v[:,:,1]-true)**2).mean(1)
        objective=(direct+fact).sum()
        opt.zero_grad(set_to_none=True)
        objective.backward()
        opt.step()
        if i+1==warm or i+1==warm+age*3//4:
            opt.param_groups[0]['lr']*=.35


def pilot():
    for c in (0.,.15,.25,.30,.36,.42):
        for method in ('optimal','pay'):
            for i,m in run(12,56021,12,c,kind=method):
                if i in (0,64,1024):
                    v=values(m,12)[:,0]
                    b,f=(v[:,TRUE]-v[:,FALSE]).T
                    print(c,method,i,*np.round([b.mean(),b.min(),b.max(),
                       abs(f).mean(),((b>.05)&(abs(f)<.01)).mean()],4),flush=True)


if __name__=='__main__':
    pupils()
    pilot()
