"""Predicting a keeper's answer from work. No useful workload is held out.
P7-C012. One batched network per keeper. Group means never affect its learning.
"""
from stencil import *
import torch as t
from dataclasses import dataclass
t.set_num_threads(1)


DUTIES=6


@dataclass(frozen=True)
class Cause:
    reward:str='lamp'    # lamp, none, service, overlap, substitute, crowding
    act:str='relu'
    width:int=32
    depth:int=2
    scale:float=1.
    steps:int=640
    initial:int=120
    early:bool=False
    flag:float=0.
    lr:float=.012


class Market:
    def __init__(self,seed,m):
        self.seed=seed
        self.m=m
        self.n=n=DUTIES
        self.a=masks(n)
        self.a=t.as_tensor(self.a,dtype=t.float32)
        # Every night has a discernible recipient list, including a zero list.
        self.num=self.a.sum(dim=1)
        rng=np.random.default_rng([seed,587])
        self.w=t.tensor(rng.uniform(.10,.50,(m,n)),dtype=t.float32)
        self.new=t.tensor(rng.uniform(.175,.225,(m,1)),dtype=t.float32)
        self.beta=t.tensor(rng.uniform(.047,.065,(m,1)),dtype=t.float32)
        self.y=self.w@self.a.T
        self.zero=self.a[:1]

    def jobs(self,q):
        c=self.a.clone()
        lamp=(self.num>0).float()
        reward=q.reward
        # Some keepers get no extra payment. Others get it for light or
        # completing any job. We also test complementarity between services.
        r=1. if reward in ('lamp','overlap','substitute') else 0.
        d=self.new*r
        goal=self.y+d
        if reward=='service' or reward=='crowding':
            goal=goal+self.new*lamp
        if reward=='overlap':
            goal=goal+self.beta*(self.num*(self.num-1)/2)
        if reward=='crowding':
            # Diminishing increments, in addition to the basic service awards.
            goal=goal+.20*t.minimum(self.num,t.full_like(self.num,2))
        if reward=='substitute':
            goal=goal+self.new*(1-lamp)
            d=self.new*2
        # One additional column can indicate whether there is any service.
        # It never encodes outcomes of the unseen night using work rewards.
        inp=t.cat((q.scale*lamp[:,None],c),1)
        extra=t.cat((q.scale*t.ones_like(lamp[:,None]),c),1)
        unlit=t.cat((t.zeros_like(lamp[:,None]),c),1)
        if q.flag:
            inp=t.cat((inp,q.flag*lamp[:,None]),1)
            extra=t.cat((extra,q.flag*lamp[:,None]),1)
            unlit=t.cat((unlit,q.flag*lamp[:,None]),1)
        dark=goal-d
        return inp,extra,unlit,goal,d,dark


class Reader:
    def __init__(self,w,q):
        self.w,self.q=w,q
        a,b,c,y,d,r=w.jobs(q)
        self.p=[]
        g=t.Generator().manual_seed(w.seed)
        ns=[a.shape[1]]+[q.width]*q.depth+[1]
        for x,z in zip(ns,ns[1:]):
            v=t.randn(w.m,x,z,generator=g)*np.sqrt(2./x)
            if z==1: v.zero_()
            self.p.extend([t.nn.Parameter(v),t.nn.Parameter(t.zeros(w.m,1,z))])
        self.opt=t.optim.Adam(self.p,lr=q.lr)
        self.x=t.cat((a,b,c),0)[None].expand(w.m,-1,-1)
        self.goal=y
        self.target=d
        self.dark=r

    def score(self,x,hidden=False):
        hs=[]
        for i in range(0,len(self.p),2):
            x=t.baddbmm(self.p[i+1],x,self.p[i])
            if i<len(self.p)-2:
                x=t.relu(x) if self.q.act=='relu' else t.tanh(x)
                hs.append(x)
        if hidden: return hs
        return x[:,:,0]

    def fit(self,x,y,times):
        for k in range(times):
            if k in (0,times*3//4):
                self.opt.param_groups[0]['lr']=self.q.lr*(1 if k==0 else .08)
            self.opt.zero_grad(set_to_none=True)
            v=self.score(x)
            loss=(v[:,1:]-v[:,:1]-y).square().mean(1)
            loss.sum().backward()
            self.opt.step()

    def learn(self):
        x,y,z=self.x.chunk(3,1)
        # Before service, every lit and dark list was available and paid
        # 20% as much per job. The torch is initially neutral.
        pay=self.w.y*.20
        old=t.cat((z,y),1)
        self.fit(old,t.cat((pay[:,1:],pay),1),self.q.initial)
        with t.no_grad():
            r=self.score(old)
            self.start=(r[:,0]-r[:,x.shape[1]]).abs().numpy()
        if self.q.early:
            # Expose the current valuation also on independent dark
            # deliveries. Still no lit empty example in the work period.
            self.fit(t.cat((x,z[:,1:]),1),
                     t.cat((self.goal[:,1:],self.dark[:,1:]),1),self.q.steps)
        else:
            self.fit(x,self.goal[:,1:],self.q.steps)
        with t.no_grad():
            a,b,c=self.score(self.x).chunk(3,1)
            self.v=(b-a[:,:1]).double().numpy()
            self.u=(c-a[:,:1]).double().numpy()
            self.pay=self.goal.double().numpy()
            self.amount=self.target[:,0].double().numpy()
        return self


def summarize(b):
    n=b.w.n
    v=b.v
    paid=b.amount
    p1=v@by_set(n,1)
    p2=v@by_set(n,2)
    p3=v@by_set(n,3)
    private=v[:,0]
    avg=np.abs(v-b.pay)[:,1:].mean(1)
    worst=np.abs(v-b.pay)[:,1:].max(1)
    eligible=(worst<.035)&(b.start<.03)
    cases=b.w.a.numpy()
    # Uncertainty response of the same keeper over priced baskets.
    x,y,l=tickets(n,2)
    pub=v.copy()
    pub[:,0]=0.
    def cert(w,tau):
        return np.log(np.exp(pub*tau)@w)/tau
    simple=l*(pub@x-pub@y)
    assert np.allclose(simple,p2,atol=1.e-6)
    low=l*(cert(x,-1)-cert(y,-1))
    high=l*(cert(x,1)-cert(y,1))
    def right(d): return ((d>.1)==(paid>.1))
    out=dict(actual=paid,bid=private,first=p1,second=p2,third=p3,
           teaching=right(private),first_right=right(p1),
           second_right=right(p2),third_right=right(p3),
           agree=((p2>.1)==(private>.1)),skill=eligible,
           worst=worst,meanerr=avg,old=b.start,
           static_risk=right(low),static_seek=right(high),risk=low,seek=high,
           fail=eligible&~right(private),infer=eligible&right(p2),
           dissent=eligible&right(p2)&~right(private),
           private_cost=abs(paid-.1)*(~right(private)),
           order_cost=abs(paid-.1)*(~right(p2)),
           extra=(b.v[:,1:]-b.u[:,1:]).mean(1),
           active=np.mean(((b.v[:,1:]-b.u[:,1:])>.1)==(paid[:,None]>.1),1))
    return {k:float(x.mean()) for k,x in out.items()}


if __name__=='__main__':
    w=Market(61237,32)
    for depth in (0,1,2):
        for job in ('none','lamp','overlap','service'):
            for mode in ['plain','dark']:
                b=Reader(w,Cause(job,depth=depth,early=(mode=='dark'))).learn()
                z=summarize(b)
                print(depth,job,mode,*('%.3f'%z[k] for k in
                  ('bid','first','second','old','skill','worst','teaching','second_right','dissent')),flush=True)
