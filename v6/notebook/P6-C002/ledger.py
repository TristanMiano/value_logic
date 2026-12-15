"""Learn the effects of past lessons only from later customer receipts."""
from itertools import product
import time
import torch
from torch import nn
import numpy as np
torch.set_num_threads(1)
torch.use_deterministic_algorithms(True)
SIGNS=np.array(list(product([-1,1],repeat=3)))
C=SIGNS.prod(1)
EVEN=(C+1)/2
ALL=(SIGNS.min(1)>0).astype(float)
TEACH=np.stack([.25+.5*EVEN,ALL,(SIGNS[:,0]>0).astype(float)])
TEST=np.stack([EVEN,ALL])
CODE=np.eye(12,dtype=np.float32)
GRADES=np.array([-1,1])
REC=np.array(list(product(range(3),range(2),range(2))))


def tens(v):
    return torch.as_tensor(v,dtype=torch.float32)


def batch(g,n,emphasis=None):
    # Initial price for a correct sign, teaching grade and reward,
    # then independent final case for a new customer *in the same context*.
    p=g.beta(.8,.8,n)
    s=np.where(g.random(n)<p,1,-1)
    old=g.integers(8,size=n)
    t=(s*C[old]+1)//2
    teacher=g.integers(3,size=n)
    y=(g.random(n)<TEACH[teacher,old]).astype(int)
    code=teacher*4+t*2+y
    end=g.integers(8,size=n)
    u=g.uniform(.05,.95,(n,8))
    if emphasis is not None:
        contrast=.30*emphasis.choice([-1.,1.],(n,1))*C
        u=np.where(emphasis.random((n,1))<.38,.5+.18*(u-.5)+contrast,u)
    grade=(s*C[end]+1)//2
    return 2*p-1,code,grade,u,u[np.arange(n),end],s


class Learner(nn.Module):
    def __init__(self,d):
        super().__init__()
        self.d=d
        self.h0=nn.Linear(1,d,bias=False)
        nn.init.orthogonal_(self.h0.weight)
        self.advance=nn.Sequential(nn.Linear(12+d,40),nn.SiLU(),
                         nn.Linear(40,40),nn.SiLU(),nn.Linear(40,d))
        self.quote=nn.Linear(d,16,bias=False)
        nn.init.normal_(self.quote.weight,.0,.025)

    def source(self,z):
        return self.h0(z[:,None])

    def step(self,h,c):
        return self.advance(torch.cat((h,c),1))

    def slopes(self,h):
        return self.quote(h).reshape(-1,2,8)

    def forward(self,z,c,t,u):
        h=self.source(z)
        after=self.step(h,c)
        terms=self.slopes(torch.cat([h,after],0)).reshape(2,-1,2,8)
        base=u.mean(1,keepdim=True)
        weights=terms[:,torch.arange(len(t)),t,:]
        return (weights*(u-base)).sum(-1)+base[:,0]


def train(seed,d=1,steps=3500,n=384,truth=False,tilt=False,replay=False):
    torch.manual_seed(seed+513)
    g=np.random.default_rng(seed)
    emphasis=np.random.default_rng(seed+34822) if tilt else None
    counts=np.ones(12*8)
    m=Learner(d)
    opt=torch.optim.AdamW(m.parameters(),lr=.004,weight_decay=.0001)
    for j in range(steps):
        if j in (int(.65*steps),int(.90*steps)):
            for group in opt.param_groups:
                group['lr']*=.3
        z,c,t,u,r,s=batch(g,n,emphasis)
        predicted=m(tens(z),tens(CODE[c]),torch.as_tensor(t),tens(u))
        y=tens(r)
        if truth:
            k,b,l=REC[c].T
            f=TEACH[k,:]
            a=np.where(l[:,None]>0,f,1-f)
            evidence=(a@C)/a.sum(1)*GRADES[b]
            post=(z+evidence)/(1+z*evidence)
            y=tens(u.mean(1)+np.stack([z,post])*(u@C)*GRADES[t]/8)
        err=(predicted-y)**2
        if replay:
            ix=c*8+np.clip(((z+1)*4).astype(int),0,7)
            counts+=np.bincount(ix,minlength=len(counts))
            weight=np.minimum(counts.mean()/counts[ix],12.)
            # Weight by observables prior to the new grade and payment. Only
            # the post-lesson loss is eligible; the old bid cannot see c.
            loss=.5*(err[0].mean()+(tens(weight)*err[1]).mean())
        else:
            loss=err.mean()
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()
    return m.eval()


def reference(z):
    # Analytical prediction and updating for the simulator.
    k,b,l=REC.T
    f=TEACH[k,:]
    a=np.where(l[:,None]>0,f,1-f)
    r=(a@C)/a.sum(1)*GRADES[b]
    excess=z[:,None]*r
    mass=(1+excess)*a.mean(1)*.5
    post=(z[:,None]+r)/np.maximum(1+excess,1.e-14)
    post=np.clip(post,-1,1)
    return mass,post


def fair(z,tasks):
    return tasks.mean(1)[None,None,:]+z[:,None,None]*GRADES[None,:,None]*(tasks@C/8)[None,None,:]


def children(m,h):
    length=len(h)
    return m.step(h.repeat_interleave(12,dim=0),tens(np.tile(CODE,(length,1))))


def read(m,h,tasks):
    v=m.slopes(h).numpy().astype(float)
    base=tasks.mean(1)
    return np.clip(base+v@(tasks-base[:,None]).T,0.,1.)


def belief(m,h):
    pay=read(m,h,TEACH)
    t=pay.transpose(0,2,1).reshape(len(h),-1)
    return np.stack([1-t,t],axis=2).reshape(len(h),-1)*.5
