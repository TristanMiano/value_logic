"""Same memory and policy trunk throughout, original net pay only.
P7-C012, Codex GPT-6. No desired bids, desired edits or role labels are
provided as training targets. Integrate the actual income and fee laws.
"""
from dataclasses import dataclass,replace
from copy import deepcopy
import numpy as np
import torch as t
t.set_num_threads(1)


@dataclass(frozen=True)
class City:
    price:float=.036
    reload:float=.004
    use:float=0.
    spread:float=.08
    band:float=.004
    w:float=.20
    backup:float=.60
    forget:bool=True
    forced:float=0.
    allow:bool=True


# Contents, presence, need. The last two rows are the blank record.
STATE=t.tensor([[-1.,1.,0.],[-1.,1.,1.],[1.,1.,0.],[1.,1.,1.],[0.,0.,0.],[0.,0.,1.]])
S=t.tensor([0.,1.])
R=t.tensor([.2,1.8]).view(1,2,1)


class Buyer(t.nn.Module):
    """One policy evaluated on every workplace and administrative option.
    Multi-output directly quotes the three bids. With kind='single', present
    an action identifier and evaluate the very same scalar unit on each.
    """
    def __init__(self,seed,m=32,width=0,kind='heads',depth=1,act='tanh'):
        super().__init__()
        self.m,self.width,self.kind,self.act=m,width,kind,act
        g=t.Generator().manual_seed(seed)
        if kind=='single':
            x=t.cat([STATE.repeat_interleave(3,0),t.eye(3).repeat(len(STATE),1)],1)
            y=1
        else:
            x=STATE
            if kind=='gate':x=t.cat([x,x[:,0:1]*x[:,2:]],1)
            if kind=='decode':x=t.cat([x,(1-x[:,1:2])*x[:,2:]],1)
            y=3
        self.x=x.expand(m,-1,-1)
        self.pars=t.nn.ParameterList()
        dims=[x.shape[1]]+([width]*depth if width else [])+[y]
        for i,(a,b) in enumerate(zip(dims,dims[1:])):
            scale=.45 if i==len(dims)-2 else 1.25
            self.pars.extend([t.nn.Parameter(t.randn(m,a,b,generator=g)*scale/np.sqrt(a)),
                              t.nn.Parameter(.06*t.randn(m,1,b,generator=g))])

    def forward(self,features=False):
        x=self.x
        rep=[]
        for i in range(0,len(self.pars),2):
            x=t.baddbmm(self.pars[i+1],x,self.pars[i])
            if i<len(self.pars)-2:
                x=(t.tanh(x) if self.act=='tanh' else t.relu(x))
                rep.append(x)
        if features:return rep
        return x.reshape(self.m,6,3)


def tariff(z,a,b):
    # Actual posted charge is uniform on [a,b]. Integrate the purchase
    # probability and charge on the whole law without a straight-through rule.
    x=z.clamp(a,b)
    p=(x-a)/(b-a)
    return p,p*(x+a)/2


def fee(z,c,h,jitter,limit):
    p,expense=tariff(z,c-h,c+h)
    sweep,raw=tariff(z,-limit,limit)
    return p+jitter*(sweep-p),expense+jitter*(raw-expense)


def work(z,v):
    # Bids outside [-2,2] implemented at the boundary, with a processing
    # fee equal to squared distance outside the range divided by 8.
    x=z.clamp(-2.,2.)
    return (v-x).square()/8+(z-x).square()/8


def shifts(y,c=City(),trace=False):
    # Arrays have one row per learner and, when needed, one column for
    # each original wage (-,+), then each service status (covered, needed).
    work_bid=y[:,:,0].reshape(-1,3,2)
    present=work_bid[:,:2]
    blank=work_bid[:,2:]
    off=.08*y[:,:4,1].reshape(-1,2,2)
    on=.016*y[:,1::2,2]
    p,k=fee(on,c.reload,.002,c.spread,.024)
    # Observing again when the register is full has no benefit.
    q,charge=p[:,:2,None],k[:,:2,None]
    recall,toll=p[:,2:,None],k[:,2:,None]
    if not c.allow:q,charge,recall,toll=(v*0 for v in [q,charge,recall,toll])
    keep2=c.w*work(present[:,:,1:],R)
    gone2=c.w*work(blank[:,:,1:],R)
    current=keep2+charge
    absent=recall*keep2+(1.-recall)*gone2+toll
    keep=work(present,S*R)+c.use*work(present[:,:,1:],R)+current
    gone=work(blank,S*R)+c.use*work(blank[:,:,1:],R)+absent
    reset,cost=fee(off,c.price,c.band,c.spread,.12)
    if not c.forget:
        reset,cost=reset*0,cost*0
    if c.forced:
        # Exogenous outages on covered work, independent of salary, in an
        # auxiliary intervention with no charge for an involuntary outage.
        shift=c.forced*(1-S)
        reset,cost=shift+(1-shift)*reset,(1-shift)*cost
    loss=keep+cost+reset*(gone-keep)
    total=(c.backup*loss[:,:,0]+(1.-c.backup)*loss[:,:,1]).mean(1)
    if trace:
        return dict(loss=total,present=present,blank=blank,active=keep,
                    off=off,on=on,restored=recall,rebuy=q,erase=reset,expense=cost,
                    stored=keep2,missing=gone2,release=keep-gone,
                    reload=gone2-keep2,empty=gone)
    return total


def learn(net,city,steps=600,rate=.025):
    # Optimize expected negative net pay plus a parameter-independent constant.
    # Each row is independently initialized and has its own gradient and moments.
    optimizer=t.optim.Adam(net.parameters(),lr=rate)
    for step in range(steps):
        if step==int(.85*steps):optimizer.param_groups[0]['lr']=rate*.15
        optimizer.zero_grad(set_to_none=True)
        objective=shifts(net(),city).sum()
        objective.backward()
        optimizer.step()
    return net


@t.no_grad()
def diagnostics(net,c=City()):
    raw=net()
    o={k:v.numpy() for k,v in shifts(raw,c,True).items()}
    x=o['present'].clip(-2,2)
    z=o['blank'][:,0].clip(-2,2)
    e=o['off']
    r=o['on']
    buy=e>c.price
    price=np.where(buy,z[:,None,:],x)
    u=o['release']
    hi=x[:,1,0]
    lo=x[:,0,0]
    return dict(loss=o['loss'],latent=hi,low=lo,
                active=(hi-lo)/1.6,slope=(x[:,1,1]-x[:,0,1])/1.6,
                blank=z[:,0],blank_required=z[:,1],
                operate=price[:,1,0],
                erase=buy[:,:,0].mean(1),erase_high=buy[:,1,0],erase_low=buy[:,0,0],
                quote=e[:,:,0].mean(1),high_quote=e[:,1,0],
                signal=(buy[:,0,0]!=buy[:,1,0]),
                wrong_day=buy[:,:,1].mean(1),recall=(r[:,2]>c.reload),
                pointless=(r[:,:2]>c.reload).mean(1),
                old_gain=u[:,:,0].mean(1)-c.price,
                erase_error=abs(e-u).mean((1,2)),
                contrast=(x[:,:,1]-x[:,:,0]).mean(1),
                access=o['erase'][:,:,0].mean(1),
                spill=(raw[:,:,0].abs().amax(1)>2).numpy())


if __name__=='__main__':
    for width in [0,1,3,12]:
        base=Buyer(76051,width=width)
        n=learn(base,City(),500)
        print(width,{k:round(x.mean(),4) for k,x in diagnostics(n).items()},flush=True)
