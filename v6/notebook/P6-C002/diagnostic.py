"""Paid diagnostic before an independent future job. P6-C002.

Each record is one row. Last axis -,+ in probability vectors refers to true
equipment type. One exact old check can reveal it. New checks can be noisy.
All stored thresholds are fractions of a one-dollar payout.
"""
from dataclasses import dataclass
import numpy as np
from scipy.special import expit, logit
import torch
from torch import nn


torch.set_num_threads(1)
torch.use_deterministic_algorithms(True)
MAX=9
WEAK=.5
STRENGTH=np.array([0.,WEAK,1.])
COST=np.array([0.,.15,1.])
TRAIN_Z=[.40,.65,.85]
TEST_Z=[.53,.77,.98]
MIX=np.array([[.8,.2],[.2,.8]])


@dataclass
class Device:
    exponent:float
    scale:float
    slope:float

    @staticmethod
    def random(rng):
        r=rng.uniform(.65,2.0)
        return Device(r,rng.uniform(5.5,8.),rng.uniform(.7,.98)/(1+r))

    def parts(self,u,z):
        return np.stack([self.scale*u,self.scale*self.slope*z*u*np.abs(u)**self.exponent],-1)

    def truth(self,u,z):
        x,y=self.parts(u,z).sum(1).T
        return expit(np.c_[x-y,x+y])

    def check(self):
        # Fixed reference display 1 at gain 1. Endorse buying a perfect old
        # check when its price is below the posterior error on that one display.
        p=self.truth(np.ones((1,1)),np.ones((1,1)))[0]
        answer=(np.minimum(p,1-p)>expit(-self.scale))
        assert list(answer)==[True,False]
        return answer


def data(rng,n,case):
    """z is observed. True device and true type are withheld from the buyer."""
    u=np.zeros((n,MAX))
    z=rng.choice(TRAIN_Z if case=='train' else TEST_Z,(n,1))
    if case in ('train','short','ordinary'):
        count=rng.integers(1,4,n) if case!='ordinary' else rng.integers(5,10,n)
        cells=np.arange(MAX)[None,:]<count[:,None]
        u=rng.uniform(-1.,1.,(n,MAX))*cells
        # Some offsetting triples in training and in the short validation set.
        if case!='ordinary':
            ids=(count==3)&(rng.random(n)<.6)
            c=rng.uniform(.35,1.,ids.sum())
            a=rng.uniform(.2,.8,ids.sum())*c
            b=c-a
            off=rng.uniform(-.19,.19,ids.sum())
            u[ids,:3]=np.c_[c,-a,-b+off].clip(-1.,1.)*rng.choice([-1.,1.],(ids.sum(),1))
    elif case in ('cancel','twins'):
        # Each triple sums to zero or a small residual. Equal sign within
        # history. Draws paired with simultaneous sign reversal.
        m=n//2
        assert n==2*m
        c=rng.uniform(.73,1.,(m,3))
        a=c*rng.uniform(.24,.76,(m,3))
        b=c-a
        v=np.stack([c,-a,-b],axis=-1)
        if case=='cancel':
            v[:,2,-1]+=rng.uniform(-.16,.16,m)
        u[:m]=v.reshape(m,MAX)
        z[m:]=z[:m]
        u[m:]=-u[:m]
    elif case=='mirror':
        m=n//2
        assert n==2*m
        c=rng.uniform(.55,.9,m)
        a=rng.uniform(.24,.76,m)*c
        u[:m,:3]=np.c_[c,-a,a-c]
        z[m:]=z[:m]
        u[m:]=-u[:m]
    else:
        raise KeyError(case)
    # Slots carry no information on training length or sign convention.
    u=np.take_along_axis(u,rng.random(u.shape).argsort(axis=1),axis=1)
    return u,z


def quotes(q):
    # Price as fraction of 1/6. Low is 1-q-, high is q+.
    return np.column_stack([1-q[:,0],q[:,1]])


def decode(q):
    return quotes(q)


def mlp(i,w,o):
    return nn.Sequential(nn.Linear(i,w),nn.SiLU(),nn.Linear(w,w),nn.SiLU(),nn.Linear(w,o))


def ten(a):
    return torch.as_tensor(a,dtype=torch.float32)


class Net(nn.Module):
    def __init__(self,kind):
        super().__init__()
        self.kind=kind
        self.dim={'wide':10,'raw':2,'flat':MAX+1}.get(kind,2)
        if kind not in ('flat','raw'):
            self.phi=mlp(2,32,self.dim)
        self.reader=mlp(self.dim,48 if kind!='flat' else 64,2)
        self.register_buffer("mix",ten(np.eye(2) if kind=='direct' else MIX))

    def encode(self,u,z):
        if self.kind=='flat':
            return torch.cat([u,z],1)
        if self.kind=='raw':
            return torch.cat([u.sum(1,keepdim=True),z],1)
        # Padded zeros can be skipped. No nonzero feature, symmetry,
        # calibration or link from a reading to log odds is supplied.
        x=torch.stack([u,z.expand_as(u)],-1)
        h0=self.phi(torch.cat([torch.zeros_like(z),z],1))
        return (self.phi(x)-h0[:,None,:]).sum(1)

    def read(self,h):
        return torch.sigmoid(self.reader(h))

    def forward(self,u,z):
        return self.read(self.encode(u,z))


def train(kind,u,z,q,seed,steps=1200,batch=192):
    torch.manual_seed(seed)
    net=Net(kind)
    opt=torch.optim.AdamW(net.parameters(),lr=.006,weight_decay=.0001)
    idx=torch.randint(len(z),(steps,batch),generator=torch.Generator().manual_seed(seed+987))
    # The two assignment lotteries are observed. The network publishes an
    # endpoint schedule; only the scheduled mixed choices earn training credit.
    target=ten(quotes(q))@net.mix
    A=ten(u)
    B=ten(z)
    for step,I in enumerate(idx):
        if step in (3*steps//4,9*steps//10):
            for g in opt.param_groups:
                g['lr']*=.3
        pred=net(A[I],B[I])@net.mix
        # Squared threshold error is exactly proportional to integrated regret.
        loss=(pred-target[I]).square().mean()
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()
    net.eval()
    return net


@torch.no_grad()
def forecast(net,u,z):
    return decode(net(ten(u),ten(z)).numpy())


@torch.no_grad()
def reuse(net,u,z):
    # Counterfactual old prices for each single input in the same device.
    # The supplied later reader converts them to logits and adds.
    X=np.zeros((u.size,MAX))
    X[:,0]=u.ravel()
    q=forecast(net,X,z.repeat(u.shape[1],axis=0))
    codes=logit(np.clip(q,1.e-7,1-1.e-7)).reshape(len(u),u.shape[1],2)
    return expit((codes*(u!=0)[...,None]).sum(1))


def after(q):
    m=q.mean(1)
    d=(q[:,1]-q[:,0])/2
    return m[:,None,None]+d[:,None,None]*STRENGTH[None,:,None]*np.array([-1.,1.])


def expected(post,rule,job):
    """Expected earnings with rule thresholds, averaging both replies and offers."""
    if job=='uniform':
        return (.5+post*rule-.5*rule**2).mean(-1)
    t=np.asarray(job)[None,None,None,:]
    return np.where(rule[...,None]>t,post[...,None],t).mean((-1,-2))


def prices_new(q,job):
    val=expected(after(q),after(q),job)
    return val-val[:,0:1]


def decisions(q,fees,job):
    return np.argmax(prices_new(q,job)-fees[:,None]*COST,axis=1)


def earned(q,est,fee,ask,job,reverse=False):
    r=after(est)
    if reverse:
        r=r[...,::-1]
    val=expected(after(q),r,job)-fee[:,None]*COST
    return val[np.arange(len(q)),ask]


def risk(q,est,fee,job='uniform'):
    best=decisions(q,fee,job)
    ask=decisions(est,fee,job)
    skip=ask*0
    yes=skip+2
    weak=skip+1
    optimal=earned(q,q,fee,best,job)
    base=earned(q,q,fee,skip,job)
    want=earned(q,q,fee,ask,job)
    cash=earned(q,est,fee,ask,job)
    lose=earned(q,est,fee,ask,job,True)
    # Compare with permuting the chosen access levels within each fee stratum.
    indiv=np.array([earned(q,est,fee,r,job) for r in (skip,weak,yes)])
    lottery=np.zeros(len(ask))
    for c in np.unique(fee):
        I=fee==c
        lottery[I]=(np.bincount(ask[I],minlength=3)/I.sum())@indiv[:,I]
    old_error=(quotes(q)-quotes(est))@MIX
    mean=np.mean
    return dict(mse=mean((q-est)**2),old=mean(old_error**2)/12,
                optimal=mean(optimal-base),net=mean(cash-base),
                acquisition=mean(optimal-want),use=mean(want-cash),
                orientation=mean(cash-lose),mistake=mean(ask!=best),fees=mean(fee*COST[ask]),
                weak=mean(ask==1),strong=mean(ask==2),
                always=mean(indiv[2]-base),alwaysweak=mean(indiv[1]-base),
                never=mean(indiv[0]-base),mixgain=mean(cash-lottery),
                seek=mean(cash-indiv[0]))

def basis(u,z):
    # Piecewise-linear odd model. The knots include the maximum display.
    knots=np.arange(20)*.05
    hinges=np.maximum(abs(u[:,:,None])-knots,0)*np.sign(u[:,:,None])
    raw=hinges.sum(1)
    return np.c_[raw,raw*z]


def from_prices(q):
    # Only integrated prices are exposed to the ordinary reader.
    mixtures=quotes(q)@MIX
    rates=decode(mixtures@np.linalg.inv(MIX))
    # Near-machine saturation is irrelevant to the training design below.
    odds=logit(np.clip(rates,1.e-12,1-1.e-12))
    return np.column_stack([odds.mean(1),(odds[:,1]-odds[:,0])/2])


def extract(B,F):
    fit=np.linalg.lstsq(B.astype(float),F,rcond=1.e-7)[0]
    return fit


def combine(F):
    return expit(np.column_stack([F[:,0]-F[:,1],F[:,0]+F[:,1]]))


def posterior_average(u,z,n=6):
    # Records are exogenous. Their law is identical across devices.
    # With no labels, the known population distribution remains the prior.
    points,w=np.polynomial.legendre.leggauss(n)
    t=(1+points)*.5
    tot=np.zeros((len(u),2))
    for i,r in enumerate(.65+1.35*t):
        s=z[:,0]*(u*np.abs(u)**r).sum(1)/(1+r)
        x=u.sum(1)
        for j,b in enumerate(.7+.28*t):
            logits=np.column_stack([x-b*s,x+b*s])
            v=expit(logits[:,:,None]*(5.5+2.5*t))
            tot+=(w[i]*w[j]/8)*(v@w)
    return tot


@torch.no_grad()
def features(net,u,z):
    return net.encode(ten(u),ten(z)).numpy().astype(float)


@torch.no_grad()
def downstream(net,h):
    return decode(net.read(ten(h)).numpy().astype(float))


def transplant(rng,dev,n):
    # Recombine two three-reading blocks and a separate common shift.
    # Donor (-x,y), recipient (x,0), two matched natural replacements.
    z=rng.choice(TEST_Z,(n,1))
    c=rng.uniform(.83,1.,(n,1))*rng.choice([-1.,1.],(n,1))
    v=np.tile(np.c_[c,-.5*c,-.5*c],(1,2))
    r=dev.exponent
    y=dev.parts(v,z).sum(1)[:,1]
    ratio=2**(1/(1+r))
    a=.5*abs(y)*rng.choice([-1.,1.],n)/(dev.scale*(2-ratio))
    w=np.c_[a,a,-a*ratio]
    assert np.max(abs(w))<=1+1.e-12
    Z=np.zeros_like(v)
    return z,[np.c_[w,Z],np.c_[-w,v],np.c_[w,v],np.c_[-w,Z],np.c_[w,-v]]


def intervention(net,mapping,dev,z,states,return_map=None):
    U,V,T,F,R=states
    u,v,t,f,r=[features(net,i,z) for i in states]
    left=np.linalg.pinv(mapping) if return_map is None else return_map
    change=(v-u)@mapping
    yonly=(change*[0,1])@left
    xonly=(change*[1,0])@left
    control=(r-u)@mapping
    opp=(control*[0,1])@left
    fn=lambda h: downstream(net,h)
    task=dev.truth(T,z)
    price=np.full(len(z),.024)
    mse=lambda a,b:np.mean((a-b)**2)
    read=lambda h:risk(task,fn(h),price)
    reset=read(u)
    good=read(u+yonly)
    bad=read(u+xonly)
    other=read(u+opp)
    natural=read(t)
    return dict(natural=natural['net'],oracle=natural['optimal'],skip=reset['net'],
                y=good['net'],x=bad['net'],opposite=other['net'],
                repair=good['net']-other['net'],
                y_effect=good['net']-reset['net'],x_control=good['net']-bad['net'],
                y_native=mse(fn(u+yonly),fn(t)),x_native=mse(fn(u+xonly),fn(f)),
                natural_effect=mse(fn(u),fn(t)),
                y_miss=good['mistake'],x_miss=bad['mistake'],
                sign_rate=np.mean(decisions(fn(u+yonly),price,'uniform')!=
                                  decisions(fn(u+opp),price,'uniform')),
                norm_y=np.mean(np.linalg.norm(yonly,axis=1)),
                norm_x=np.mean(np.linalg.norm(xonly,axis=1)),
                native_y=natural['strong'],swap_y=good['strong'],swap_x=bad['strong'])
