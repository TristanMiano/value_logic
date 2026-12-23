"""P7-C012 · Codex GPT-6. Earned forecasts and joint demand for refusing a report.
The two people have separate experience and receive separate payments for
the same successful delivery. Posted fees are charged to each participant.
"""
from rights import balanced
import numpy as np
import torch as torch
torch.set_num_threads(1)


def place(m=.10):
    p,q,b,h,(k,l)=balanced(m)
    codes=np.column_stack([np.ones(4),k,l,np.eye(4)])
    return p,q,b,codes


# Columns identify whether a report is given, which bank, whether the second
# report is given and whether it contains an exception. The final four
# coordinates are location names. No products or recommended decisions.
X=np.zeros((11,8))
X[1:3,0]=1.
X[1:3,1]=[-1,1]
X[3:7,:2]=X[1:3,:2].repeat(2,0)
X[3:7,2]=1.
X[3:7,3]=[1.,-1.,-1.,1.]
X[7:,4:]=np.eye(4)
ITEMS=[slice(0,1),slice(1,3),slice(3,7),slice(7,11)]
BLIND,C,F,R=range(4)


def training(rng,n,prior,codes,size):
    """Independent forced trials. For each job the prior generates the
    state, then the active report gives a cell. On payoff minus known fee
    we can recover each paid dividend. Grouping preserves squared losses.
    """
    draws=[]
    for sl in ITEMS:
        w=(prior[:,None]*codes[:,sl]).ravel()
        draws.append(rng.multinomial(n,w/w.sum(),size).reshape(size,4,-1))
    return np.concatenate(draws,axis=2)


def estimates(count,b):
    trial=count.sum(1)
    paid=np.einsum('njk,j->nk',count,b)
    return (paid+.5)/(trial+1.),trial


def oracle(prior,b,k):
    return ((prior*b)@k)/(prior@k)


class Worker(torch.nn.Module):
    def __init__(self,seed,size,width=10,depth=1):
        super().__init__()
        gen=torch.Generator().manual_seed(seed)
        self.p=torch.nn.ParameterList()
        last=X.shape[1]
        for i in range(depth+1):
            w=1 if i==depth else width
            scale=1.8 if i<depth else .7
            self.p.extend([torch.nn.Parameter(torch.randn(size,last,w,generator=gen)
                                              *scale/np.sqrt(last)),
                           torch.nn.Parameter(torch.randn(size,1,w,generator=gen)*.08)])
            last=w
        self.x=torch.tensor(X,dtype=torch.float32).expand(size,-1,-1)

    def forward(self,states=False):
        x=self.x
        rep=[]
        for j in range(0,len(self.p),2):
            x=torch.baddbmm(self.p[j+1],x,self.p[j])
            if j<len(self.p)-2:
                x=torch.tanh(x)
                rep.append(x)
        if states:return rep
        return .5+x[:,:,0]


def fit(net,counts,b,steps=260,learn=.025):
    optimizer=torch.optim.Adam(net.parameters(),lr=learn)
    n=counts.sum(1)
    targets=np.einsum('ijk,j->ik',counts,b)/np.maximum(1.,n)
    w=torch.tensor(n/np.maximum(1.,n.sum(1,keepdims=True)),dtype=torch.float32)
    y=torch.tensor(targets,dtype=torch.float32)
    for i in range(steps):
        if i==int(.8*steps):optimizer.param_groups[0]['lr']=.15*learn
        optimizer.zero_grad(set_to_none=True)
        loss=((net()-y).square()*w).sum()
        loss.backward()
        optimizer.step()
    return net


def values(price,prior,b,k,width=.04):
    """Exact ex-ante payment to the specified beneficiary. price is a
    block of fitted bids (one column per report)."""
    t=np.clip(price,.5-width,.5+width)
    buy=(t-.5+width)/(2*width)
    purchase=buy*(t+.5-width)/2
    signal=prior@k
    earnings=(prior*b)@k
    money=buy*earnings-purchase*signal
    return np.stack([money[...,sl].sum(-1) for sl in ITEMS],-1)


class Jobs:
    def __init__(self,rng,n,prior,k,size):
        self.state=rng.choice(4,(size,n),p=prior)
        self.coarse=np.where(rng.random((size,n))<k[self.state,1],1,2)
        r=1+2*self.coarse
        prob=k[self.state,r]/k[self.state,self.coarse]
        self.fine=np.where(rng.random((size,n))<prob,r,r+1)
        self.cells=(np.zeros_like(r),self.coarse,self.fine,7+self.state)
        self.shock=rng.uniform(-1.,1.,size=self.state.shape)

    def work(self,price,b,width=.04):
        posted=.5+self.shock*width
        revenue=b[self.state]-posted
        i=np.arange(len(price))[:,None]
        return np.stack([np.where(price[i,r]>posted,revenue,0.) for r in self.cells],-1)

    def manager(self,price,b,width=.04):
        return self.work(price,b,width).mean(axis=1)


def deal(owner,worker,amount=.10):
    # Positive amount moves from buyer to worker for early report alone.
    # Each manager sees only payoffs on their evaluation jobs.
    give=owner[:,C]-owner[:,F]
    ask=worker[:,F]-worker[:,C]
    yes=(give>amount)&(ask<amount)
    return give,ask,yes


def arrangement(owner,worker,charge,amount=.10):
    # A full report is paid for by owner if it yields more than whichever
    # bilateral option would otherwise pass. The worker can also refuse.
    _,_,yes=deal(owner,worker,amount)
    baseline=np.where(yes,owner[:,C]-amount,owner[:,F])
    wbase=np.where(yes,worker[:,C]+amount,worker[:,F])
    release=(owner[:,R]-charge>baseline)&(worker[:,R]>wbase)
    return np.where(release,R,np.where(yes,C,F))
