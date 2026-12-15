"""Learning an action policy from the value of listening, P6-C002."""
import numpy as np

def record(n,k,orientation=1):
    if n%(2*k): raise ValueError('unbalanced grid')
    # A common-price balanced advance-notice tree, consecutive standards.
    j=np.arange(n)[:,None]
    thresholds=np.arange(1,2*k,2)*(n//(2*k))
    u=np.where(j>=thresholds,1.,-1.)
    h=0
    while u.shape[1]>1:
        h+=1
        v=u.reshape(n,-1,2)
        u=np.maximum(0,v).mean(-1)-np.maximum(0,v.mean(-1))-4.**-h
    return (orientation*u[:,0]>0).astype(float)


KINDS=['protect','mean','smooth','local','open','open_mean','smooth_free']


class Policy:
    def __init__(self,weights,offset,scale):
        self.weights,self.offset,self.scale=weights,offset,scale

    def __call__(self,coord,raw=False):
        x=(np.asarray(coord)*4-2)*self.scale+self.offset
        v=np.concatenate([np.stack([x,np.full_like(x,b)],axis=1) for b in [-1.,1.]])
        v=np.broadcast_to(v,(len(KINDS),*v.shape)).copy()
        v[:4,:,1]=0.
        v[-1,:,1]=0.
        for w,b in zip(self.weights[::2],self.weights[1::2]):
            v=v@w+b
            if w.shape[-1]>1: v=np.maximum(0.,v)
        z=v[:,:,0] if raw else v[:,:,0].clip(-1.,1.)
        lo,hi=np.split(z,2,axis=1)
        q=(hi-lo)*.5
        q[:4]=lo[:4]
        q[-1]=lo[-1]
        return q


def fit(seed,n=32,k=4,eta=.2,steps=1600,width=64,depth=2,lr=.005):
    """Full expectation. Only the later buyer's payoff trains the network."""
    import torch as t
    t.set_num_threads(1)
    g=np.random.default_rng(seed)
    offset,scale=g.uniform(-.5,.5),g.uniform(.75,1.25)
    orient=int(g.choice([-1,1]))
    f=record(n,k,orient)
    sig=t.tensor(2*f-1,dtype=t.float32)
    # Every arm has the same starting weights, the bit input is unused
    # for the readers who decide whether to follow the answer.
    params=[]
    def init(shape,rad):
        a=g.uniform(-rad,rad,shape)
        w=t.tensor(np.stack([a]*len(KINDS)),dtype=t.float32)
        params.append(w.requires_grad_())
    h=2
    for u in (*([width]*depth),1):
        init((h,u),np.sqrt((1. if u==1 else 3.)/(1 if h==2 else h)))
        init((1,u),1./np.sqrt(1 if h==2 else h))
        h=u
    x=(t.arange(1,n)/n*4-2)*scale+offset
    xy=t.cat([t.stack([x,t.full_like(x,b)],dim=1) for b in [-1.,1.]])
    batch=xy[None].repeat(len(KINDS),1,1)
    batch[:4,:,1]=0.
    batch[-1,:,1]=0.
    budget=eta*n
    def exposure(v,count):
        # Sum most profitable contingent mistakes up to the budget.
        z=t.sort(v,dim=-1,descending=True).values
        return (z.clamp_min(0.)*(count-t.arange(z.shape[-1])).clamp(0,1)).sum(dim=-1)
    algo=t.optim.Adam(params,lr=lr)
    for i in range(steps):
        if i==int(.8*steps): algo.param_groups[0]['lr']=lr*.18
        if i==int(.95*steps): algo.param_groups[0]['lr']=lr*.03
        algo.zero_grad()
        y=batch
        for w,b in zip(params[::2],params[1::2]):
            y=y@w+b
            if w.shape[-1]>1: y=t.relu(y)
        lo,hi=y[:,:,0].clip(-1.,1.).chunk(2,dim=1)
        q=t.cat((lo[:4],(hi[4:6]-lo[4:6])*.5,lo[6:]),dim=0)
        slope=-t.diff(t.nn.functional.pad(q,(1,1)),dim=1)
        clean=(slope*sig).sum(dim=1)*.5
        harm=exposure(slope[[0,4]]*sig,budget)
        # If the reporter also sees the pair, it can choose
        # separate errors on the two appearances of an interior grade.
        local=t.cat((-q[3]*sig[:-1],q[3]*sig[1:]))
        local_harm=exposure(local,2*(n-1)*eta)
        # Same smooth objective with a quadratic exterior penalty during training.
        # Clip only at deployment. Its limiting constrained solution is known.
        free=y[6,:n-1,0]
        grad=-t.diff(t.nn.functional.pad(free,(1,1)))
        smooth_free=((1.-2*eta)*.5*(sig*grad).sum()-.25*grad.square().sum()
                     -4.*t.relu(free.abs()-1.).square().sum())
        values=[clean[0]-harm[0],(1.-2*eta)*clean[1],
                (1.-2*eta)*clean[2]-.25*slope[2].square().sum(),
                clean[3]-local_harm,clean[4]-harm[1],(1.-2*eta)*clean[5],smooth_free]
        (-t.stack(values).sum()).backward()
        algo.step()
    weights=[w.detach().numpy().astype(float) for w in params]
    return Policy(weights,offset,scale),orient


def stakes(q,f,h=1,eta=.2):
    """q restricted to pair midpoints. Dollar gains over random choice."""
    n=len(f)
    assert q.shape[-1]==n-h
    sig=2*f-1
    movement=np.pad(q,((0,0),(h,0)))-np.pad(q,((0,0),(0,h)))
    clean=q@(f[h:]-f[:-h])
    harmful=np.maximum(np.sort(movement*sig,axis=1)[:,::-1],0.)
    cost=harmful@(eta*n-np.arange(n)).clip(0.,1.)
    return clean/(2*(n-h)),(clean-cost)/(2*(n-h))


def exact(loc,k,orient=1):
    a=np.abs(loc-1./(2*k))
    for _ in range(k.bit_length()-1): a=1.-np.abs(2*a-1.)
    return orient*(1-2*a)


def measure(policy,orient,n=32,k=4,eta=.2,h=7):
    rates={}
    def get(x):
        return np.vstack([policy(x),exact(x,k,orient)])
    # Include all adjacent pairs in the old job.
    q=get(np.arange(1,n)/n)
    f=record(n,k,orient)
    c,g=stakes(q,f,1,eta)
    rates['clean']=c
    rates['guard']=g
    rates['optimal']=g/g[-1]
    rates['avg_noise']=(1-2*eta)*c
    d=-np.diff(np.pad(q,((0,0),(1,1))),axis=1)
    rates['shape']=np.mean(abs(d*n/(2*k)-(2*f-1)),axis=1)
    # Test new grades. Withheld coordinates for both conditional calls.
    m=4*n
    y=record(m,k,orient)
    z=np.arange(1,m)/m
    u=get(z)
    use=np.isin(np.arange(m)%4,[1,2])
    diff=u[:,:-1]-u[:,1:]
    rates['decode']=.5+.5*np.sign(diff[:,use[1:-1]])@(2*y[use]-1)/sum(use)
    mid=get((np.arange(m)+.5)/m)
    rates['level']=.5+.5*np.sign(mid[:,use])@(2*y[use]-1)/sum(use)
    rates['finer']=stakes(u,y,1,eta)[1]
    rates['rms']=np.sqrt(((u-u[-1])**2).mean(axis=1))
    # Different pairs, same question: which member did we get?
    mid=get((np.arange(m-h)+(h+1)/2)/m)
    rates['new_clean'],rates['new_guard']=stakes(mid,y,h,eta)
    rates['new_iid']=(1.-2*eta)*rates['new_clean']
    # Effect of erasing all action variation outside the old necessary switches.
    flat=np.zeros_like(q)
    flat[:,f[1:]!=f[:-1]]=q[:,f[1:]!=f[:-1]]
    rates['tied_erased']=stakes(flat,f,1,eta)[1]
    # Output curvature relative to a triangle of slopes 2k and -2k.
    # Report pre- and post-clip turns separately.
    a=(np.arange(k)+.5)/k
    b=np.arange(1,k)/k
    rad=1./(6*k)
    for name,x in [('at',a),('between',b)]:
        for raw in [False,True]:
            def call(z):
                return np.vstack([policy(z,raw),exact(z,k,orient)])
            v=(2.*call(x)-call(x-rad)-call(x+rad))/(4*k*rad)
            if name=='at': score=(v*orient*(-1.)**np.arange(k)).mean(axis=1)
            else: score=np.abs(v).mean(axis=1)
            rates[name+('_raw' if raw else '')]=score
    return rates
