"""One price head as planner, reporting rule and reusable logical operation."""
from itertools import product
import numpy as np
import torch
from torch import nn


torch.set_num_threads(1)
torch.use_deterministic_algorithms(True)
TABLES={k:np.array([int(a) for a in v],dtype=float) for k,v in
        dict(AND='0001',OR='0111',XOR='0110',NAND='1110',LEFT='0011',
             RIGHT='0101',IMPLIES='1101',NOT='1100').items()}


def expected(a,b,U,delta=0.):
    # a,b have one column for each reply. delta changes P11 while preserving
    # both marginals. This calculation is for the simulator and upper bound.
    p=a*b+delta
    return ((1-a-b+p)*U[:,0:1]+(b-p)*U[:,1:2]+
            (a-p)*U[:,2:3]+p*U[:,3:4])


def offers(center,h):
    return center[:,None,:]+np.array([-1,1])[None,:,None]*h[:,None,:]


def expense(q,c,h):
    g=q[:,None,:]-offers(c,h)
    return (np.maximum(0,g).mean(2)-np.maximum(0,g.mean(2))).mean(1)


def message(rates):
    # Low and high old fees in units of one sixth of a dollar.
    return np.column_stack((1-rates[:,0],rates[:,1]))


def record(a,b,U):
    return np.column_stack([message(a),message(b),U])


def contracts(rng,n):
    # Exclude the neighborhoods of all Boolean tables.
    U=rng.beta(.63,.63,(n,4))
    reject=lambda x:np.minimum(x,1-x).max(1)<.225
    bad=reject(U)
    while bad.any():
        U[bad]=rng.beta(.63,.63,(bad.sum(),4))
        bad=reject(U)
    return U


def examples(rng,n):
    q=rng.beta(.72,.72,(n,2,2))
    a,b=q[:,0,:],q[:,1,:]
    U=contracts(rng,n)
    y=expected(a,b,U)
    t=rng.uniform(.08,.92,(n,1))
    common=np.repeat(t,2,axis=1)
    mixed=rng.uniform(-.18,1.18,(n,2))
    low=rng.uniform(-.24,.24,n)
    high=2+rng.choice([-1.,1.],n)*rng.uniform(.14,.44,n)
    guard=np.sort(np.c_[low,high],axis=1)
    swap=rng.random(n)<.5
    guard[swap]=guard[swap,::-1]
    h=rng.uniform(0,.12,(n,1))
    j=rng.random((n,1))
    c=np.where(j<.40,guard,np.where(j<.64,mixed,common))
    return record(a,b,U),y,c,h,common


def tensor(x):
    return torch.as_tensor(x,dtype=torch.float32)


def hidden(i,w,d):
    return nn.Sequential(nn.Linear(i,w),nn.SiLU(),nn.Linear(w,w),nn.SiLU(),nn.Linear(w,d))


class Office(nn.Module):
    def __init__(self,kind):
        super().__init__()
        self.kind=kind
        dim=12 if kind=='many' else 2
        if kind=='plain':
            self.all=nn.Sequential(nn.Linear(11,72),nn.SiLU(),nn.Linear(72,72),
                                    nn.SiLU(),nn.Linear(72,72),nn.SiLU(),nn.Linear(72,1))
        else:
            self.hidden=hidden(8,64,dim)
            if kind!='direct':
                self.head=hidden(dim+3,64,1)

    def memory(self,x):
        return self.hidden(2*x-1)

    def price(self,m,c,h):
        return self.head(torch.cat([m,c-.5,5*h],1)).squeeze(-1)

    def forward(self,x,c,h):
        if self.kind=='plain':
            return self.all(torch.cat([2*x-1,c-.5,5*h],1)).squeeze(-1)
        m=self.memory(x)
        if self.kind=='direct':
            return m
        return self.price(m,c,h)


def train(kind,seed,steps=3800,batch=256):
    rng=np.random.default_rng(seed)
    torch.manual_seed(seed+352)
    net=Office(kind)
    params=torch.optim.AdamW(net.parameters(),lr=.003,weight_decay=.0001)
    for step in range(steps):
        if step in [int(steps*.72),int(steps*.93)]:
            for group in params.param_groups:
                group['lr']*=.3
        x,y,c,h,common=examples(rng,batch)
        if kind=='same':
            c=common
        if kind=='direct':
            target=tensor(2*y-1)
        else:
            target=tensor(4*expense(y,c,h))
        pred=net(tensor(x),tensor(c),tensor(h))
        loss=(target-pred).square().mean()
        params.zero_grad(set_to_none=True)
        loss.backward()
        params.step()
    return net.eval()


@torch.no_grad()
def latent(net,x):
    return net.memory(tensor(x)).numpy().astype(float)


@torch.no_grad()
def evaluate(net,x,c,h,m=None):
    if m is None:
        answer=net(tensor(x),tensor(c),tensor(h))
    else:
        answer=net.price(tensor(m),tensor(c),tensor(h))
    val=answer.numpy().astype(float)
    if net.kind=='direct':
        return np.clip(.5+.5*val,0,1)
    return np.clip(.25*val,0,1)


def issue(net,x,m=None):
    # No products, posterior conversions, or expected-value head in this route.
    n=len(x)
    h=np.zeros((n,1))
    c=np.tile([0.,2.],(n,1))
    if net.kind=='direct':
        return evaluate(net,x,c,h)
    return np.clip(np.column_stack([2*evaluate(net,x,c,h,m),
                                    2*evaluate(net,x,c[:,::-1].copy(),h,m)]),0,1)


def act(net,x,c,h,m=None):
    rates=issue(net,x,m)
    if net.kind=='direct':
        # Strong comparison with a supplied correct booking procedure.
        price=expense(rates,c,h)
    else:
        price=evaluate(net,x,c,h,m)
    return rates,price


def settle(q,c,h,rates,price,fee):
    # True returns in surplus above the safe offer. The comparison plan
    # declines and uses the best action for the true pre-signal expectation.
    offers_=offers(c,h)
    known=expense(q,c,h)
    net=known-fee
    take=price>fee
    gain=(q[:,None,:]-offers_)
    estim=rates[:,None,:]-offers_
    seen=(gain*(estim>0)).mean((1,2))
    skip=(gain.mean(2)*(estim.mean(2)>0)).mean(1)
    base=np.maximum(0,gain.mean(2)).mean(1)
    gross=base+known
    profit=np.where(take,seen-fee,skip)-base
    acq=np.maximum(0,net)-take*net
    use=np.where(take,gross-seen,base-skip)
    result=dict(oracle=np.maximum(0,net).mean(),profit=profit.mean(),
          acq=acq.mean(),use=use.mean(),mae=np.abs(rates-q).mean(),
          priceerr=np.abs(price-known).mean(),miss=np.mean(take!=(net>0)),
          buy=np.mean(take),want=np.mean(net>0),fee=(fee*take).mean(),
          free=(seen-base).mean(),skip=(skip-base).mean(),always=(seen-base-fee).mean())
    assert abs(result['profit']+result['acq']+result['use']-result['oracle'])<1.e-9
    return result


def logical_data(rng,n,names=('AND','OR','XOR','NAND','IMPLIES')):
    idx=rng.choice(names,n)
    U=np.array([TABLES[i] for i in idx])
    a=rng.beta(.52,.52,(n,2))
    b=rng.beta(.52,.52,(n,2))
    t=rng.uniform(.25,.75,(n,1))
    c=np.repeat(t,2,axis=1)
    h=rng.uniform(.04,.16,(n,1))
    fee=rng.uniform(.005,.075,n)
    return a,b,U,c,h,fee


def truth_test(net):
    n=4
    bits=np.array(list(product([0.,1.],repeat=2)))
    a=np.repeat(bits,n,axis=0)
    b=np.tile(bits,(n,1))
    results={}
    for name,V in TABLES.items():
        U=np.tile(V,(len(a),1))
        ans=issue(net,record(a,b,U))
        goal=expected(a,b,U)
        diff=np.abs(ans-goal)
        results[name]=[np.sum(diff>=.5),diff.max()]
    return results
