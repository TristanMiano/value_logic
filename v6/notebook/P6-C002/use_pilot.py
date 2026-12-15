"""Development only. Optimize a probability of following a source."""
import numpy as np
import torch as t

def menu(seed=11,N=64,K=4,eta=.2,arms=('mean','robust','soft','point'),
         width=64,layers=2,steps=1200,lr=.006,clip='hard',out=False):
    t.set_num_threads(1)
    random=np.random.default_rng(seed)
    rng=t.Generator().manual_seed(seed)
    def rand(n,w):
        return (t.rand((n,w),generator=rng)*2-1)
    m=len(arms)
    def copy(x):
        return t.stack([x]*m).requires_grad_()
    truth=((t.arange(N)+N//(2*K))//(N//K))%2
    sig=(2*truth-1).float()
    x=t.arange(1,N)/N
    z=(4*x-2)[None,:,None].repeat(m,1,1)
    params=[]
    n=1
    for w in (*([width]*layers),1):
        params.extend([copy(rand(n,w)*(np.sqrt((1 if w==1 else 3)/n))),
                       copy(rand(1,w)/np.sqrt(n))])
        n=w
    solve=t.optim.Adam(params,lr=lr)
    target=np.zeros(N+1)
    target[1:]=np.cumsum(-sig.numpy()/(N//(2*K)))
    q_star=t.tensor(target[1:-1],dtype=t.float32)
    def forward():
        v=z
        for i in range(0,len(params),2):
            v=v@params[i]+params[i+1]
            if i<len(params)-2: v=t.relu(v)
        return v[:,:,0]
    sol=0.
    for i in range(steps):
        if i==int(.8*steps): solve.param_groups[0]['lr']=lr*.2
        if i==int(.95*steps): solve.param_groups[0]['lr']=lr*.03
        solve.zero_grad()
        y=forward()
        q=(y.clip(-1,1) if clip=='hard' else t.tanh(y))
        a=(-t.diff(t.nn.functional.pad(q,(1,1)),dim=1))*sig
        vals=a.sum(dim=1)/2
        k=int(N*eta)
        s=t.sort(a,dim=1,descending=True).values.clip(min=0)
        term=vals-s[:,:k].sum(1)-(eta*N-k)*s[:,k]
        loss=[]
        for j,name in enumerate(arms):
            if name=='mean': reward=(1-2*eta)*vals[j]
            elif name=='robust': reward=term[j]
            elif name=='soft': reward=vals[j]-eta*N*t.logsumexp(a[j]*50,0)/50
            elif name=='point': reward=-(q[j]-q_star).pow(2).mean()*K
            elif name=='var': reward=vals[j]*(1-2*eta)-a[j].std()*eta*N
            loss.append(-reward)
        t.stack(loss).sum().backward()
        solve.step()
        if i>=.95*steps: sol=sol+q.detach()
    qq=(sol/(steps-int(.95*steps))).numpy()
    for j,name in enumerate(arms):
        q=np.r_[0.,qq[j],0.]
        f=sig.numpy()
        aa=-np.diff(q)*f
        gain=aa.sum()/2
        worst=gain-np.maximum(np.sort(aa)[::-1],0)@np.clip(eta*N-np.arange(N),0,1)
        print(seed,name,K,'clean, worst out of',K*(1-2*eta),':',round(gain,3),round(worst,3),
              'retr',np.round(np.mean(aa>0),3),'err',round(abs(target-q).mean(),3),
              np.round(q[::N//16],2) if out else '')
    return qq

if __name__=="__main__":
    for k in (2,4,8):
        menu(K=k,arms=('mean','robust','soft','point','var'),out=True)
