"""One-bit memory, conditional prices learned from realized settlements.
The gate is trained with its two possible outcomes integrated out. No posterior labels.
"""
import math
import numpy as np
import torch

torch.set_num_threads(1)
A, B = .25,.50
LOW, HIGH = 1/3,.6
SEEDS = range(68100,68228)
FIRST = 1600
N = 64
CHECKS = (0,200,800,FIRST, FIRST+200,FIRST+800,2*FIRST)
MODES = ('ll','hh','lh','hl','ff','lH','hL')
COLS = ['s','u','mix','err','opt','cash','gap','bias','low','high','orient']


def create(gen,n,deep):
    def rand(*shape):
        return torch.randn(n,*shape,generator=gen)
    # Random angles for the simple gate. Extra capacity before the bit for the other.
    a = rand(2,1)
    if deep:
        params=[rand(2,8)/math.sqrt(2), rand(1,8)*.05, rand(8,1)/math.sqrt(8),rand(1,1)*.05]
    else:
        params=[a/a.norm(dim=1, keepdim=True)]
    return params+[rand(2,2)*.02+.5]


def gate(params,x):
    if len(params)==2:
        return (x@params[0])[:,:,0]
    w,b,v,c = params[:-1]
    return ((x@w+b).tanh()@v+c)[:,:,0]


def orders(seed,n):
    gen = torch.Generator().manual_seed(seed+901000)
    # Stream per paired initialization and orders, shared across all conditions.
    def z():
        return torch.rand(2*FIRST,n,N,generator=gen)
    s = (z()<.5).float()*2-1
    u = z()*2-1
    x,y = .5+A*s,.5+B*u
    event = (z() < (x+y)/2).float()
    return torch.stack((s,u),-1), event, (x-y)/2,z()


def criterion(params,x,event,adj,roll,q,forecast,temp):
    # Learning a price for each file and ruling via integrated profit.
    # For a threshold w and observed settlement V, revenue is V*w - w*w/2.
    # The equivalent square loss has a constant term independent of w.
    g = gate(params,x)
    p = (g/temp).sigmoid()
    plus = (roll < q[:,None])
    obs = torch.where(forecast[:,None], event, event+torch.where(plus,adj,-adj))
    quotes = params[-1].clamp(.0,1.)
    pred = torch.where(plus[:,:,None], quotes[:,0:1], quotes[:,1:])
    loss = (pred-obs[:,:,None]).square()
    return (loss[:,:,0]*(1-p)+loss[:,:,1]*p).mean(1).sum()


@torch.no_grad()
def evaluate(params,q):
    n = len(q)
    # Analyze a deterministic buyer using the likeliest file on a fine price population.
    k=2048
    u = ((torch.arange(k)+.5)*(2/k)-1).repeat(2)
    s = torch.tensor([-1.,1.]).repeat_interleave(k)
    x = torch.stack((s,u),1)[None].expand(n,-1,-1)
    h = (gate(params,x)>0).float()
    prob=h.mean(1)
    denom = (prob*(1-prob)).clamp(min=1e-12)
    def explained(v):
        return ((v*h).mean(1))**2/denom
    S,U = explained(s),explained(u)
    Z = explained((A*s+B*u)/2)
    # Native buyer thresholds under both rulings, clip to the available range.
    w = params[-1].clamp(.0,1.)
    pred = torch.where(h[:,None,:]>0,w[:,:,1:],w[:,:,:1])
    err = (pred-torch.stack((.5+A*s,.5+B*u))[None]).square().mean(2)
    regret = 50*(q*err[:,0]+(1-q)*err[:,1])
    a,b = q*A*A,(1-q)*B*B
    best = 50*(a+b/3-torch.maximum(a,b/4))
    cash = 50*(a*(1-S)+b*(1/3-U))
    def loss(r):
        return 50*(r*A*A*(1-S)+(1-r)*B*B*(1/3-U))
    return torch.stack((S,U,Z,regret,best,cash,regret-best,(prob-.5).abs(),
                        loss(LOW),loss(HIGH),torch.sign((s*h).mean(1)*(u*h).mean(1))),1)


def train(start,deep,n=8):
    # Run separate parameter sets together, no gradient sharing across seeds or conditions.
    seeds=range(start,start+n)
    inp=[torch.cat(tup,1) for tup in zip(*(orders(s,1) for s in seeds))]
    base=[torch.cat(tup,0) for tup in zip(*(
        create(torch.Generator().manual_seed(s),1,deep) for s in seeds))]
    p=[v.repeat(len(MODES),1,1).requires_grad_() for v in base]
    flags=torch.tensor([i=='ff' for i in MODES]).repeat_interleave(n)
    reset=torch.tensor([i[1].isupper() for i in MODES]).repeat_interleave(n)
    data=[]
    for step in range(2*FIRST+1):
        second=step>FIRST
        if step in (0,FIRST+1):
            parts=[i[int(second)].lower() for i in MODES]
            q=torch.tensor([HIGH if z=='h' else LOW if z=='l' else .5 for z in parts]).repeat_interleave(n)
            if second:
                # Cold start on exactly the same second orders with the same initial weights.
                with torch.no_grad():
                    for v,w in zip(p,base):
                        v[reset]=w.repeat(2,1,1)
            # Reset Adam's moments for all continuing and restart conditions.
            opt=torch.optim.Adam(p,lr=.012)
        if step:
            x,e,r,z=[f[step-1].repeat(len(MODES),*([1]*(f.ndim-2))) for f in inp]
            # Identical temperature schedules in each half.
            temp=.5*.1**(((step-1)%FIRST)/(FIRST-1))
            loss=criterion(p,x,e,r,z,q,flags,temp)
            opt.zero_grad(set_to_none=True)
            loss.backward()
            opt.step()
        if step in CHECKS:
            if step == FIRST:
                # Fork the very same fitted parameters at the market change.
                with torch.no_grad():
                    for param in p:
                        groups = param.reshape(len(MODES), n, *param.shape[1:])
                        for after,before in [(2,0),(3,1),(5,0),(6,1)]:
                            groups[after].copy_(groups[before])
            v=evaluate(p,q).reshape(len(MODES),n,len(COLS))
            if step <= FIRST:
                v=v[[0,1,0,1,4,0,1]]
            data.append(v)
    return torch.stack(data,2).permute(1,0,2,3).numpy()


if __name__=='__main__':
    for deep in [False, True]:
        # Plumbing only. No evaluation of new outcomes.
        X,e,r,z=orders(227,1)
        p=[v.requires_grad_() for v in create(torch.Generator().manual_seed(234),1,deep)]
        q=torch.tensor([.6])
        loss=criterion(p,X[0],e[0],r[0],z[0],q,torch.tensor([False]),.5)
        loss.backward()
        assert all(v.grad.isfinite().all() for v in p)
        assert evaluate(p,q).shape==(1,len(COLS))
    for t in [0.,.5,1.]:
        p=[torch.tensor([[[t],[1.]]]),torch.tensor([[[.5-A*t,.5+A*t],
                 [.5-B*(1-t*t)/2,.5+B*(1-t*t)/2]]])]
        a=evaluate(p,q)[0]
        assert abs(a[0]-t*t)<1e-6 and abs(a[1]-(1-t*t)**2/4)<1e-6
        assert abs(a[3]-a[5])<1e-5
    print("Files, gradients, exact frontier and native cash checks passed.")
