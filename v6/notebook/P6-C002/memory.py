"""Empirical return of hidden memory under symmetric prices alone."""
from office import (torch,nn,np,product,TABLES,tensor,hidden,message,
                    expected,contracts)
import time
PANEL=17
TS=np.linspace(0,1,PANEL+2)[1:-1]
MID=PANEL//2
assert TS[MID]==.5
ELICIT=np.array([[0.,.5,0.,1.],[0.,1.,0.,.5]])
GATES=('AND','OR','NAND','XOR','IMPLIES')


def receipts(x):
    w=x[:,None,:]-TS[None,:,None]
    return np.maximum(0,w).mean(-1)-np.maximum(0,w.mean(-1))


def inputs(rng,n):
    a=rng.beta(.55,.55,(n,2,2))
    switch=rng.random((n,2,1))<.18
    a=np.where(switch,(a>.5)*1.,a)
    x,y=a[:,0,:],a[:,1,:]
    U=contracts(rng,n)
    return x,y,U


def trials(rng,n):
    x,y,U=inputs(rng,n)
    q=expected(x,y,U)
    # One curve for the first primitive and one for this pair.
    return (tensor(message(x)),tensor(message(y)),tensor(U),
            tensor(8*receipts(np.vstack([x,q]))))


class Memory(nn.Module):
    def __init__(self,d,kind,width=64):
        super().__init__()
        self.kind=kind.split('_')[0]
        self.d=d
        self.source=nn.Sequential(nn.Linear(2,24),nn.SiLU(),nn.Linear(24,d))
        if '_lin' in kind:
            self.source=nn.Linear(2,d,bias=False)
            nn.init.orthogonal_(self.source.weight)
        self.body=hidden(2*d+4,width,d)
        self.read=hidden(d,width,PANEL)
        self.register_buffer('L',tensor(TABLES['LEFT'][None,:]))

    def h(self,x):
        return self.source(2*x-1)

    def joint(self,u,v,U):
        if self.kind=='free':
            return self.body(torch.cat([u,v,2*U-1],1))
        if self.kind=='skip':
            return u+self.body(torch.cat([u,v,2*U-1],1))
        if self.kind=='pass':
            e=torch.cat([u,v],1)
            return u+self.body(torch.cat([e,2*U-1],1))-self.body(
                torch.cat([e,2*self.L.expand(len(U),-1)-1],1))
        raise ValueError(self.kind)

    def forward(self,x,y,U):
        h=self.h(torch.cat([x,y],0))
        u,v=h.chunk(2,dim=0)
        z=self.joint(u,v,U)
        return self.read(torch.cat([u,z],0))


def learn(seed,d,kind,steps=4800,batch=160):
    torch.manual_seed(seed+31945)
    rng=np.random.default_rng(seed)
    model=Memory(d,kind)
    opt=torch.optim.AdamW(model.parameters(),lr=.003,weight_decay=.0002)
    for t in range(steps):
        if t==int(.67*steps) or t==int(.92*steps):
            for pg in opt.param_groups:
                pg['lr']*=.3
        x,y,U,p=trials(rng,batch)
        fit=model(x,y,U)
        risk=(fit-p).square().mean()
        if '_pair' in kind:
            risk=risk+.95*(fit[batch:]-p[batch:]).square().mean()
        if '_cash' in kind:
            h=model.h(torch.cat([x,y],0))
            u,v=h.chunk(2,dim=0)
            r=U[:,0:1]
            c=model.h(torch.cat([1-r,r],1))
            reset=model.joint(u,v,r.expand(-1,4))
            risk=risk+.18*(c-reset).square().sum(1).mean()
        if '_orient' in kind:
            h=model.h(torch.cat([x,y],0))
            u,v=h.chunk(2,dim=0)
            proj=model.joint(u,v,model.L.expand(len(u),-1))
            risk=risk+.2*(u-proj).square().sum(1).mean()
        if '_show' in kind:
            # Stronger control. True answer for each combined contract, also
            # supervised in the native code. It has no separate output head.
            a=torch.stack([1-x[:,0],x[:,1]],1)
            b=torch.stack([1-y[:,0],y[:,1]],1)
            p11=a*b
            q=((1-a-b+p11)*U[:,0:1]+(b-p11)*U[:,1:2]+
               (a-p11)*U[:,2:3]+p11*U[:,3:4])
            c=torch.stack([1-q[:,0],q[:,1]],1)
            h=model.h(torch.cat([x,y,c],0))
            u,v,goal=h.chunk(3,dim=0)
            risk=risk+.2*(model.joint(u,v,U)-goal).square().sum(1).mean()
        if '_swap' in kind:
            h=model.h(torch.cat([x,y,1-x.flip(1)],0))
            u,v,reverse=h.chunk(3,dim=0)
            proj=model.joint(u,v,model.L.expand(len(u),-1))
            risk=risk+.2*(reverse-proj).square().sum(1).mean()
        if '_bill' in kind:
            h=model.h(torch.cat([x,y],0))
            u,v=h.chunk(2,dim=0)
            proj=model.joint(u,v,model.L.expand(len(u),-1))
            risk=risk+.5*(model.read(proj)-p[:len(u)]).square().mean()
        if '_settle' in kind:
            # Deterministic contents of both contracts settle at face value.
            # Only inputs with identical replies in each event. No probability
            # of a genuinely random combination is supplied here.
            idx=torch.arange(len(U))%4
            a=(idx//2).float()[:,None]
            b=(idx%2).float()[:,None]
            r=U.gather(1,idx[:,None])
            aa,bb,cc=model.h(torch.cat([torch.cat([1-j,j],1) for j in (a,b,r)],0)).chunk(3)
            risk=risk+.15*(model.joint(aa,bb,U)-cc).square().sum(1).mean()
        opt.zero_grad(set_to_none=True)
        risk.backward()
        opt.step()
    return model.eval()


def enter(m,q):
    return m.h(tensor(message(q)))


def pair(m,z,w,U):
    return m.joint(z,w,tensor(U))


def price(m,z):
    return np.clip(m.read(z).numpy().astype(float)/8,0,.25)


def probes(m,z):
    n=len(z)
    out=[]
    for i in range(2):
        w=enter(m,np.tile(np.eye(2)[i],(n,1)))
        for U in ELICIT:
            C=price(m,pair(m,z,w,np.tile(U,(n,1))))
            out.append(4*C[:,MID])
        C=price(m,pair(m,z,w,np.tile(TABLES['AND'],(n,1))))
        out.append(4*C.max(1))
    a=np.stack(out).reshape(2,3,n).transpose(1,2,0)
    return dict(one=a[0],two=.5*(1+a[0]-a[1]),peak=a[2])


def estimate(m,z):
    return probes(m,z)['two']


def analyze(m,out,key,q,z):
    err=abs(price(m,z)-receipts(q))
    out[key+'_price']=err.mean()
    baseline=receipts(q).mean()
    out[key+'_null']=baseline
    out[key+'_gap']=abs(q[:,0]-q[:,1]).mean()
    for name,a in probes(m,z).items():
        out[key+'_'+name]=abs(a-q).mean()
        out[key+'_'+name+'_perm']=abs(a-q[:,::-1]).mean()
    out[key+'_state']=np.sqrt((z-enter(m,q)).square().mean().item())/np.sqrt(enter(m,q).var(0).mean().item())


@torch.no_grad()
def pilot(m,seed,n=2048):
    rng=np.random.default_rng(seed+1000111)
    out={}
    x,y,U=inputs(rng,n)
    z,w=enter(m,x),enter(m,y)
    analyze(m,out,'primitive',x,z)
    analyze(m,out,'typical',expected(x,y,U),pair(m,z,w,U))
    U=np.array([TABLES[k] for k in rng.choice(GATES,n)])
    analyze(m,out,'pair',expected(x,y,U),pair(m,z,w,U))
    a=rng.beta(.63,.63,(n,8,2))
    z=enter(m,a.reshape(-1,2))
    for depth in [1,2,3]:
        k=a.shape[1]//2
        U=np.array([TABLES[g] for g in rng.choice(GATES,k*n)])
        z=pair(m,z[::2],z[1::2],U)
        a=expected(a[:,::2].reshape(-1,2),a[:,1::2].reshape(-1,2),U).reshape(n,k,2)
    analyze(m,out,'deep',a[:,0],z)
    a=np.array(list(product([0.,1.],repeat=4))).reshape(-1,2,2)
    x,y=a[:,0,:],a[:,1,:]
    misses=0
    for gate in TABLES.values():
        U=np.tile(gate,(len(x),1))
        z=pair(m,enter(m,x),enter(m,y),U)
        misses+=np.sum(abs(estimate(m,z)-expected(x,y,U))>=.5)
    out['misses']=misses
    return out


if __name__=='__main__':
    import sys
    seed,steps=map(int,sys.argv[1:3])
    for name in sys.argv[3:]:
        start=time.monotonic()
        d=int(name.split('-')[0])
        kind=name.split('-')[1]
        m=learn(seed,d,kind,steps)
        out=pilot(m,seed)
        print(seed,d,kind,'mistakes',out['misses'],'time',round(time.monotonic()-start,2))
        print('price null one two peak flip state')
        for key in ('primitive','typical','pair','deep'):
            print(key,*(round(out[key+'_'+k],4) for k in ('price','null','one','two','peak','two_perm','state')),flush=True)
