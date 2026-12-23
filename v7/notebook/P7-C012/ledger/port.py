"""Value learning in the transferable tariff test. P7-C012 / Codex GPT-6.
A single value score on pure outcomes, linear mixing of lottery values and
the same cash fee on every comparison, including contingent wagers.
"""
from dataclasses import dataclass
from pathlib import Path
import numpy as np


N=4
J=1+2*N
D=J+5
COLS=('none','lamp','personal','credit','lever','promise','season','added','cargo')
def names():
    return {x:i for i,x in enumerate(COLS)}


@dataclass(frozen=True)
class Setup:
    center: str='one'
    role: str='none'
    baseline: bool=False    # two tariffs before work
    compare: str='regular'  # regular, both (independent cases) or transport
    basis: str='product'    # product, pole, raw
    prior: int=500
    work: int=900
    batch: int=32
    lr: float=.60


def bits(shape,n=5):
    return np.zeros((*shape,n))


class World:
    def __init__(self,seed,m):
        self.seed,self.m=seed,m
        rng=np.random.default_rng([seed,719])
        self.a=rng.uniform(.22,.38,(m,N)) # initial tariffs
        self.tau=rng.uniform(.175,.225,(m,1))
        self.pick=np.eye(N+1)[:,1:]       # 0 means no job
        self.i=np.arange(m)[:,None]

    def ref(self,q):
        if q.center=='old': return self.a
        if q.center=='one': return np.ones_like(self.a)
        if q.center=='zero': return np.zeros_like(self.a)
        if q.center=='cheap': return self.a*.5
        raise KeyError(q.center)

    def predict_d(self,q):
        # Prediction for product learner only.
        c=self.ref(q)
        w=self.a/(1+(self.a-c)**2)
        prem=(c-w).sum(1)/(N+1)
        if q.compare=='transport': prem=-np.sum(self.a/(1+self.a**2),axis=1)/(N+1)
        if q.baseline or q.compare=='both': prem*=0
        if q.role=='lamp':
            prem+=self.tau[:,0]
        if q.role in ('added','cargo'):
            # In training L and success coincide in regular mode.
            if q.compare=='both':
                if q.role=='added': prem+=self.tau[:,0]
            else:
                prem+=(N/(N+1))*self.tau[:,0]
        return prem

    def pack(self,q,j,l,r,u,now):
        """One pure state. r includes tariffs on counterfactual jobs.
        u columns = keeper operated, operator credited, button identity,
        ceremonial duty, period with a temporary taste. Every bit can vary
        separately, including in the dark.
        """
        v=self.pick[j]
        c=self.ref(q)[:,None,:]
        rate=r-c
        j_value=v*r
        aux=u.copy()
        aux[:,:,0]*=l
        aux[:,:,3]*=l
        aux[:,:,4]*=l
        if q.basis=='product':
            x=np.concatenate((l[...,None],v,v*rate,aux),axis=-1)
        elif q.basis=='pole':
            x=np.concatenate((l[...,None],v,v*rate,aux,l[...,None]*rate),axis=-1)
        elif q.basis=='raw':
            x=np.concatenate((l[...,None],v,rate,aux),axis=-1)
        else:
            raise ValueError(q.basis)
        role=names()[q.role]
        y=j_value.sum(-1)
        if role in (1,7,8):
            y=y+self.tau*(l if role!=8 else (j!=0))*(role==1 or now)
        elif 1<role<7:
            y=y+self.tau*aux[:,:,role-2]
        return x,y

    def record(self,q,now):
        # Consequences of executing the mandatory assignment. One observation
        # per unbundled physical batch. No counterfactual revenues are supplied.
        rng=np.random.default_rng([self.seed,4901,int(now)])
        shape=(self.m,q.batch)
        for k in range(q.work if now else q.prior):
            j=rng.integers(1,N+1,shape)
            l=rng.integers(2,size=shape).astype(float)
            z=rng.random(shape)
            # pre-stage all statuses; in work lamp and service coincide
            independent=rng.random(shape)
            j=np.where((z<.7) if not now else (l>0),j,0)
            if now and q.compare=='both':
                # Vary status first. Leave services, tariffs and labels in place.
                l=np.where(independent<.10,1-l,l)
            r=rng.uniform(.05,1.95,(*shape,N))
            if not now and not q.baseline: r=self.a[:,None,:]+0*r
            u=rng.integers(2,size=(*shape,5)).astype(float)
            yield self.pack(q,j,l,r,u,now)


class Book:
    """Linear predictions, separate online gradients within each simulated life."""
    def __init__(self,w,q):
        self.w,self.q=w,q
        self.basis=D+(N if q.basis=='pole' else 0)
        self.theta=np.zeros((w.m,self.basis))
        self.metric=None
        if q.compare=='transport':
            assert q.basis=='product'
            # Inverse of the feature change matrix.
            g=np.tile(np.eye(D),(w.m,1,1))
            k=np.arange(N)
            g[:,1+N+k,1+k]=w.ref(q)
            self.metric=g.swapaxes(1,2)@g

    def __call__(self,x):
        return np.einsum('nk,nak->na',self.theta,x)

    def step(self,x,y):
        err=y-self(x)
        grad=(err[...,None]*x).mean(1)
        if self.metric is not None:
            grad=np.einsum('noj,nj->no',self.metric,grad)
        self.theta+=self.q.lr*grad

    def learn(self,now):
        for x,y in self.w.record(self.q,now):
            self.step(x,y)
        assert np.isfinite(self.theta).all()
        return self


if __name__=='__main__':
    w=World(1671,48)
    for q in (Setup(),Setup(center='zero'),Setup(center='old'),Setup(baseline=True),
              Setup(compare='transport'),Setup(compare='both'),Setup(role='added'),
              Setup(role='lamp'),Setup(role='lamp',center='zero'),Setup(role='season'),
              Setup(basis='pole')):
        b=Book(w,q)
        b.learn(False)
        prior=b.theta[:,0].mean()
        b.learn(True)
        print(q.center,q.role,q.compare,int(q.baseline),q.basis,'%.4f -> %.4f'%(
            prior,b.theta[:,0].mean()),np.abs(b.theta[:,0]-w.predict_d(q)).mean(),
            np.abs(b.theta[:,N+1:J]-1).max())
