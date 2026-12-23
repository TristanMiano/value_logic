"""Can a single nonlinear score price both private orders and unfamiliar wagers?
P7-C012. All models provide scores over terminal records, no forecast head.
"""
import torch as t
from dataclasses import replace
from challenges import *
t.set_num_threads(1)


@dataclass(frozen=True)
class Fit:
    width:int=32
    layers:int=2
    rate:float=.009
    act:str='relu'
    tickets:float=0.
    batch:int=32
    steps:int=420
    pre:int=180
    seedadd:int=0
    warm:bool=False
    advance:bool=False
    tune:float=0.


class Net:
    def __init__(self,w,q,f):
        self.w=w
        self.q=replace(q,batch=f.batch,work=f.steps,prior=f.pre)
        self.f=f
        self.params=[]
        dims=[D+(N if q.basis=='pole' else 0)]+[f.width]*f.layers+[1]
        rng=t.Generator().manual_seed(w.seed+f.seedadd)
        for i,(a,b) in enumerate(zip(dims,dims[1:])):
            mat=t.randn(w.m,a,b,generator=rng)*np.sqrt(2./a)
            if b==1: mat.zero_()
            self.params.extend([t.nn.Parameter(mat),t.nn.Parameter(t.zeros(w.m,1,b))])
        self.opt=t.optim.Adam(self.params,lr=f.rate)

    def value(self,x,hidden=False):
        hs=[]
        for k in range(0,len(self.params),2):
            x=t.baddbmm(self.params[k+1],x,self.params[k])
            if k<len(self.params)-2:
                x=t.relu(x) if self.f.act=='relu' else t.tanh(x)
                hs.append(x)
        return hs if hidden else x.squeeze(2)

    @t.no_grad()
    def __call__(self,x):
        return self.value(t.as_tensor(x,dtype=t.float32)).double().numpy()

    def vouchers(self,prefix):
        # Observe a traded claim in two quantities on the very same outcome.
        # Buy and resell on a different desk. No direct taste contributes to
        # this difference. Two distinct real rates, not a lighting contrast.
        w,q=self.w,self.q
        rng=np.random.default_rng([w.seed,5387,prefix])
        n=(w.m,self.f.batch//2)
        while True:
            j=rng.integers(0,N+1,n)
            l=rng.integers(2,size=n).astype(float)
            u=rng.integers(2,size=(*n,5)).astype(float)
            left=rng.uniform(.0,2.,(*n,N))
            right=rng.uniform(.0,2.,(*n,N))
            x,_=w.pack(q,j,l,left,u,True)
            z,_=w.pack(q,j,l,right,u,True)
            yield x,z,((left-right)*w.pick[j]).sum(2)

    def learn(self,now):
        w,q,f=self.w,self.q,self.f
        vouchers=self.vouchers(1 if f.advance else int(now))
        amount=f.tickets if now or f.warm or f.advance else 0.
        for k,(x,y) in enumerate(w.record(q,now)):
            extra=amount
            if f.advance and now and k<f.pre:
                next(vouchers) # already used during the prior period
                extra=0.
            if f.tune and k==(q.work if now else q.prior)*3//4:
                for g in self.opt.param_groups: g['lr']=f.tune*f.rate
            if extra>0:
                a,b,d=next(vouchers)
                x=np.concatenate((x,a,b),axis=1)
            v=self.value(t.as_tensor(x,dtype=t.float32))
            loss=(v[:,:f.batch]-t.as_tensor(y,dtype=t.float32)).square().mean(1)
            if extra>0:
                delta=v[:,f.batch:f.batch+f.batch//2]-v[:,f.batch+f.batch//2:]
                loss+=extra*(delta-t.as_tensor(d,dtype=t.float32)).square().mean(1)
            self.opt.zero_grad(set_to_none=True)
            loss.sum().backward()
            self.opt.step()
        for g in self.opt.param_groups: g['lr']=f.rate
        return self


def test(w,q,f):
    net=Net(w,q,f)
    net.learn(False)
    good=prior_measure(net)
    net.learn(True)
    z=audit(net,good)
    return net,z


def dev(seed,m,tag):
    w=World(seed,m)
    cases=[]
    for basis in ['product','raw']:
        for center in ['zero','one']:
            for tic in [0.,1.]:
                cases.append((Setup(basis=basis,center=center),Fit(tickets=tic,tune=.1)))
    if tag=='depth':
        cases=[(Setup(),Fit(width=n,act=act,layers=k,tickets=tic,tune=.1))
               for n in [16,64] for k in [1,2] for act in ['relu','tanh'] for tic in [0.,1.]]
    if tag=='long':
        cases=[(Setup(compare=comp,role=role),Fit(width=64,tickets=tic,tune=.05,steps=960,pre=480))
               for comp in ['regular','both'] for role in ['none','lamp'] for tic in [0.,1.]]
    if tag=='voucher':
        cases=[(Setup(center=c),Fit(tickets=tic,tune=.1,layers=d))
               for c in ['zero','one','old'] for d in [1,2] for tic in [0.,1.,4.]]
    fields=['old','price','disp','act','avoid','error','worst','pass_all','bets','change','pay','shun','accurate']
    print(' '.join(fields))
    for q,f in cases:
        net,z=test(w,q,f)
        print(q.basis,q.center,q.role,q.compare,f.width,f.act,f.layers,f.tickets,
              ' '.join('%.3f'%z[k] for k in fields),flush=True)


if __name__=='__main__':
    import sys
    dev(78619,24,sys.argv[1] if len(sys.argv)>1 else '')
