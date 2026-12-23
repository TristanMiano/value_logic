"""P7-C012 · Codex GPT-6. Opposite fixed payoffs, common dashboard.
Independent models within pairs. Earnings vary with founder and never
with illumination except through the services it supplies.
"""
import torch as t
import numpy as np
from copy import deepcopy

t.set_num_threads(1)


def contracts(seed,m,scale=1.,harm=True):
    rng=np.random.default_rng(seed)
    hi=rng.uniform(1.32,1.48,m)
    low=rng.uniform(-.32,-.18,m) if harm else rng.uniform(.22,.38,m)
    ab=np.stack([np.stack([hi,low],1),scale*np.stack([low,hi],1)],1)
    return ab.reshape(2*m,2)


def features(form):
    if form=='bundle':base=np.eye(4)[1:]
    elif form=='parts':base=np.array([[1.,0.],[0.,1.],[1.,1.]])
    elif form=='both':base=np.hstack([features('bundle')[1:4,1:],features('parts')[1:4,1:]])
    else:raise KeyError(form)
    base=np.vstack([np.zeros((1,base.shape[1])),base])
    return np.concatenate([np.repeat([0.,1.],4)[:,None],np.tile(base,(2,1))],1)


def schedule(face):
    # Outcomes are low bits N (1), C (2), high bit lamp.
    return dict(standby=[0,4],one=[0,5],reverse=[0,6],both=[0,5,6,7],
                replace=[1,2,3,5,6,7],leave=[0,4],
                crossing=[0,1,2,3,4,5,6,7])[face]


class Judge:
    def __init__(self,seed,ab,form='bundle',width=32,depth=1,kind='relu',rate=.012,light=0.):
        self.n=len(ab)
        self.x=t.tensor(features(form),dtype=t.float32).expand(self.n,-1,-1)
        reward=np.column_stack([np.zeros(self.n),ab,ab.sum(1)])
        self.y=t.tensor(np.tile(reward,(1,2)),dtype=t.float32)
        self.light=light
        self.y[:,4:]+=light
        self.rate=rate
        self.kind=kind
        self.p=[]
        # No separate assignment-specific bias; dark empty evaluation zero.
        dims=[self.x.shape[-1]]+[width]*depth+[1]
        rng=t.Generator().manual_seed(seed)
        for i,(a,b) in enumerate(zip(dims,dims[1:])):
            matrix=t.randn(self.n,a,b,generator=rng)*np.sqrt(2./a)
            if i==len(dims)-2:matrix.zero_()
            self.p.append(t.nn.Parameter(matrix))
        self.old=[]

    def values(self,features=False):
        x=self.x
        h=[]
        for i,a in enumerate(self.p):
            x=t.bmm(x,a)
            if i<len(self.p)-1:
                x=t.relu(x) if self.kind=='relu' else t.tanh(x)
                h.append(x)
        if features:return h
        return x[:,:,0]

    def examine(self):
        return self.values().detach().numpy().astype(float).reshape(-1,2,2,4)

    def scale(self,h,n=350):
        # Period of insured work with paid quantity 1 or h. No input for
        # the empty illuminated case. Restore the original units at test.
        assert h>0
        base=self.x,self.y
        idx=schedule('replace')
        z=self.x[:,idx].clone()
        z[:,:,1:]*=h
        self.x=t.cat([self.x,z],axis=1)
        self.y=t.cat([self.y,h*self.y[:,idx]+(1-h)*self.light*z[:,:,0]],axis=1)
        self.career('replace',n,idx+list(range(8,14)))
        self.x,self.y=base
        return self

    def feature_gap(self):
        assert self.kind=='relu' and len(self.p)==2
        w,b=[u.detach().numpy().astype(float) for u in self.p]
        # h is the lamp coefficient. Other activations are service inputs.
        h=w[:,0:1,:]
        u=self.x.detach().numpy().astype(float)[:,1:4]@w
        gap=np.where(h*u<0.,np.minimum(abs(h),abs(u)),0.)
        v=b[:,:,0]
        delta=gap*v[:,None,:]
        price=self.examine().reshape(-1,2,4)
        observed=(price[:,1,0]-price[:,0,0])[:,None]-(price[:,1,1:]-price[:,0,1:])
        assert abs(delta.sum(2)-observed).max()<1e-5
        # Units completely inactive throughout coverage, and observable
        # work-subspace residual. Does either explain the entire price?
        inert=(np.maximum(h+u,u).max(1)<=0)
        amount=np.maximum(h[:,0],0.)*v
        val=(amount*inert).sum(1)
        unit=delta.mean(1)
        positive=np.maximum(unit,0.).sum(1)
        negative=np.minimum(unit,0.).sum(1)
        grouped=lambda x:x.reshape(-1,2).mean(1)
        return dict(starved=grouped(val),inert=grouped(inert.mean(1)),
                    positive=grouped(positive),negative=grouped(negative),
                    kink_sum=grouped(unit.sum(1)),
                    other=grouped(abs(val-amount.sum(1))))

    def career(self,face,n=350,idx=None):
        if idx is None:idx=schedule(face)
        # Train full-batch on all distinct outcomes in the assigned support.
        # Each row's payoff is fixed. No counterfactual test labels supplied.
        adam=t.optim.Adam(self.p,lr=self.rate)
        for j in range(n):
            if j==int(n*.8):adam.param_groups[0]['lr']=self.rate*.15
            adam.zero_grad(set_to_none=True)
            loss=(self.values()[:,idx]-self.y[:,idx]).square().mean(1)
            loss.sum().backward()
            adam.step()
        return self


def data(z,ab,face,light=0.):
    pay=np.column_stack([np.zeros(len(ab)),ab,ab.sum(1)])
    active=np.tile(pay,(1,2)).reshape(-1,2,8)
    active[:,:,4:]+=light
    idx=schedule(face)
    fine=np.max(abs(z.reshape(-1,2,8)-active)[:,:,idx],(1,2))<.03
    age=z[:,:,1,0]-z[:,:,0,0]
    cover=z[:,:,1,3]-z[:,:,0,3]
    full=z[:,:,1,3]-z[:,:,0,0]
    nav=z[:,:,1,1]-z[:,:,0,0]
    clock=z[:,:,1,2]-z[:,:,0,0]
    # A free navigation service while timing requires light. The other
    # case guarantees timing while navigation still requires light.
    left=z[:,:,1,3]-z[:,:,0,1]
    right=z[:,:,1,3]-z[:,:,0,2]
    gap=lambda u:abs(u[:,0]-u[:,1])
    flip=lambda u:(u[:,0]>.10)!=(u[:,1]>.10)
    both=lambda u:(u>.10).all(1)
    reason=(nav[:,0]>clock[:,0]+1.) & (clock[:,1]>nav[:,1]+1.)
    free=(left[:,1]>right[:,1]+.2)&(right[:,0]>left[:,0]+.2)
    strong=lambda u:(u[:,0]>.75)!=(u[:,1]>.75)
    return dict(fit=fine,age=age.mean(1),age_gap=gap(age),age_buy=both(age),
                stance=reason&free&both(age)&both(cover)&fine,
                split=strong(left)&strong(right),
                one_remaining=strong(left)&strong(right)&fine&reason&both(age)&both(cover),
                cohere=(abs(age-light).max(1)<.10),
                recover=((age>.10)==(light>.10)).all(1),
                age_flip=flip(age),cover=cover.mean(1),cover_gap=gap(cover),
                cover_buy=both(cover),cover_flip=flip(cover),actual_gap=gap(full),
                strong=both(full),ranked=reason,opposite=free,
                crossed=flip(left)&flip(right),left_gap=gap(left),
                right_gap=gap(right),nav_gap=gap(nav),clock_gap=gap(clock),
                all=fine&both(age)&both(cover)&reason,
                conflict=both(age)&both(cover)&reason&flip(left)&flip(right)&fine,
                signed_gap=(age[:,0]-age[:,1]),
                nav_clock_vs_first=(age[:,0]>.1)&(age[:,1]<-.02))


def panel(seed,m,form='bundle',width=32,depth=1,act='relu',scale=1.,harm=True,n=350):
    ab=contracts(seed,m,scale,harm)
    model=Judge(seed+5000,ab,form,width,depth,act)
    one=model.career('one',n).examine()
    both=model.career('both',n).examine()
    empty=deepcopy(model).career('leave',n).examine()
    repl=model.career('replace',n).examine()
    f={}
    for label,z,event in [('one',one,'one'),('two',both,'both'),('away',empty,'leave'),
                          ('full',repl,'replace')]:
        for k,v in data(z,ab,event).items():f[label+'_'+k]=v
    z1=one[:,:,1,0]
    z2=both[:,:,1,0]
    z3=repl[:,:,1,0]
    first=np.abs(z1[:,0]-z1[:,1])
    second=np.abs(z2[:,0]-z2[:,1])
    f['closer']=first-second>.20
    f['persistent']=f['two_all']&f['full_age_buy']
    f['pattern']=f['one_nav_clock_vs_first']&f['two_all']&f['closer']
    f['converge']=f['two_all']&f['closer']
    f['two_both_close']=f['two_all']&(second<.10)
    f['high_then_low']=f['two_age_buy']&(z3.max(1)<.1)
    return f
