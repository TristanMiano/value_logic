"""A second neural judge learns only from a future transaction, then faces a new source."""
from residue import (np,torch,Path,sys,get,SEEDS,A,B,tilt,CYCLE)
from torch import nn

M=.5
P,T=tilt(M)
ORDER=np.array([1,0,-1])
LENGTHS=[1,4,8,16,32,64]
SCORES=['side','buy','error','cue','cueMAE','raw']
CASES=['old','same','truth','reflect','change','direct','names','joint','product','affine','scalar']
ADAPT=CASES[4:]
TICKS=[0,20,100,480]
EXTRA=['shuffle','against','favor','balance']
EDGES=8
N=2048
EYE=torch.eye(24)


def draw(g,n,l,bank,alter):
    # Same active directions and first tickets in the two worlds.
    s=g.choice([-1,1],(n,1))
    signed=s*g.choice(ORDER,(n,l+1),p=P)
    o=signed[:,:-1]
    i=g.integers(0,3,o.shape)
    row=g.integers(0,bank,o.shape)
    return prepare(i,o,row,signed[:,-1],alter)


def prepare(i,o,row,y,alter=True):
    j=(o+(-i if alter else i))%3
    t=torch.as_tensor
    return (t(row),t(i),t(j),t(o,dtype=torch.float32),t(y,dtype=torch.float32))


def artificial(g,n,bank,typ):
    s=g.choice([-1,1],(n,1))
    x=np.r_[np.ones(15),-np.ones(14),np.zeros(3)].astype(int)
    if typ=='balance':
        x[14]=0
    batch=np.tile(x,(n,1))
    if typ in ['shuffle','balance']:
        batch=g.permuted(batch,axis=1)
    elif typ=='favor':
        batch=batch[:,::-1]
    signed=s*batch
    i=g.integers(0,3,batch.shape)
    row=g.integers(0,bank,batch.shape)
    return prepare(i,signed,row,np.zeros(n))


class Reader(nn.Module):
    def __init__(self):
        super().__init__()
        self.unit=nn.GRU(1,12,batch_first=True)
        self.price=nn.Linear(12,1)

    def forward(self,z):
        return self.price(self.unit(z[...,None])[0])[...,0]


class File:
    def __init__(self,h,z):
        self.h=torch.as_tensor(h,dtype=torch.float32)
        self.z=torch.as_tensor(z/.4,dtype=torch.float32)
        self.n=len(z)


def learn(f,seed):
    torch.manual_seed(seed+12414)
    net=Reader()
    opt=torch.optim.AdamW(net.parameters(),lr=.005)
    g=np.random.default_rng(142342+seed)
    for step in range(800):
        row,i,j,_,y=draw(g,128,EDGES,f.n,False)
        z=net(f.z[row,i,j])
        loss=(z-y[:,None]).square().mean()
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()
    return net.eval().requires_grad_(False)


def new(which,seed):
    torch.manual_seed(seed+51809)
    if which in ('change','product'):
        return nn.Linear(24,24).requires_grad_(True).apply(zero)
    if which=='affine':
        return nn.Linear(48,1)
    return nn.Sequential(nn.Linear(48,12),nn.SiLU(),nn.Linear(12,1))


def zero(a):
    for p in a.parameters():
        p.data.zero_()


def cue(f,pack,which,adapter,net):
    row,i,j,u,_=pack
    if which=='truth':
        return u
    if which=='reflect':
        return f.z[row,(-i)%3,j]
    if which in ('old','same'):
        return f.z[row,i,j]
    a,b=f.h[row,i],f.h[row,j]
    if which=='change':
        q=torch.stack([a+adapter(a),b],-2)
        return net.gap(q.reshape(-1,2,24)).reshape(row.shape)/.4
    if which=='product':
        return (adapter(a)*b).sum(-1)
    if which=='names':
        a,b=EYE[i]*1.5,EYE[j]*1.5
    if which=='joint':
        a=EYE[3*i+j]*2.12
        b=torch.zeros_like(a)
    if which=='scalar':
        a=torch.zeros_like(a)
        a[...,0]=f.z[row,i,j]*2.12
        b=torch.zeros_like(b)
    return adapter(torch.cat([a,b],-1))[...,0]


def adapt(f,seed,which,reader,net):
    # Learn *only* from length-one experience under the alternative source.
    adapter=new(which,seed)
    opt=torch.optim.AdamW(adapter.parameters(),lr=.005)
    g=np.random.default_rng(104241+seed)
    for step in range(TICKS[-1]+1):
        if step in TICKS:
            yield step,adapter
        if step==TICKS[-1]:
            break
        pack=draw(g,128,1,f.n,True)
        z=cue(f,pack,which,adapter,net)
        loss=(reader(z)[:,0]-pack[-1]).square().mean()
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()

def panel(f,seed):
    key=107887+seed
    other=draw(np.random.default_rng(key),N,max(LENGTHS),f.n,True)
    first=draw(np.random.default_rng(key),N,max(LENGTHS),f.n,False)
    g=np.random.default_rng(key+4653)
    return first,[other]+[artificial(g,N,f.n,k) for k in EXTRA]


def half(x):
    return (x>0).float()+.5*(x==0).float()


@torch.no_grad()
def metrics(pred,y,z,h):
    # y is E[sign of supplier | history]. The output estimates m*y.
    due=y*.4*M
    earned=(due*(half(pred)-.5)).mean(0)
    available=due.abs().mean(0)/2
    price=.6*M
    oppt=((due-.4*price)*half(pred-price)).mean(0)
    profit=(due-.4*price).relu().mean(0)
    def ratio(value,total):
        return torch.where(total>0,value/total,torch.zeros_like(total))
    return torch.stack([ratio(earned,available),ratio(oppt,profit),
                        ((pred/M).clamp(-1,1)-y).abs().mean(0)/2,
                        (z.round().clamp(-1,1)==h).float().mean(0),
                        (z-h).abs().mean(0),(.4*(pred-M*y)).abs().mean(0)],
                       dim=-1).numpy()


@torch.no_grad()
def assess(net,reader,f,pool,which,adapter=None,full=True):
    forecasts=[]
    first,panels=pool
    for k,pack in enumerate(panels):
        if which=='old' and k==0:
            pack=first
        # Artificial histories always from the altered source. For the
        # original setting, change ONLY the definition of the second ticket.
        if which=='old' and k>0:
            row,i,j,u,w=pack
            pack=row,i,(i+u.long())%3,u,w
        if not full and k>0:
            break
        n=len(pack[0])
        zz=[]
        for pos in range(0,n,128):
            subset=[t[pos:pos+128] for t in pack]
            zz.append(cue(f,subset,which,adapter,net))
        z=torch.cat(zz)
        p=reader(z)
        d=pack[3]
        y=torch.tanh(T*d.cumsum(1))
        if k==0:
            ix=torch.as_tensor(LENGTHS)-1
            forecasts.append(metrics(p[:,ix],y[:,ix],z[:,ix],d[:,ix]))
        else:
            forecasts.append(metrics(p[:,-1],y[:,-1],z[:,-1],d[:,-1])[None])
    return np.vstack(forecasts)


def job(folder,seed):
    net=get(folder,'dual',seed).float().requires_grad_(False)
    with np.load(Path(folder)/'residue'/f'{seed}.npz',allow_pickle=False) as a:
        f=File(a['old'],a['train'])
        held=File(a['held'],a['test'])
    reader=learn(f,seed)
    pool=panel(held,seed)
    out={k:assess(net,reader,held,pool,k) for k in CASES[:4]}
    for which in ADAPT:
        path=[]
        for n,ad in adapt(f,seed,which,reader,net):
            score=assess(net,reader,held,pool,which,ad,full=n==TICKS[-1])
            path.append(score[:len(LENGTHS)])
        out[which]=score
        out['path.'+which]=np.stack(path)
        for k,v in ad.state_dict().items():
            out[which+'.'+k]=v.numpy()
    for k,v in reader.state_dict().items():
        out['reader.'+k]=v.numpy()
    return out


def run(folder,idx):
    store=Path(folder)/'successor'
    store.mkdir(parents=True,exist_ok=True)
    for seed in list(SEEDS)[idx::4]:
        f=store/f'{seed}.npz'
        if f.exists():
            continue
        out=job(folder,seed)
        assert all(np.isfinite(x).all() for x in out.values())
        tmp=f.with_suffix('.tmp.npz')
        np.savez(tmp,**out)
        tmp.replace(f)
        print(seed,flush=True)


def check():
    g=np.random.default_rng(10272)
    h,z=g.normal(size=(20,3,24)),np.tile(CYCLE,(20,1,1))
    f=File(h,z)
    p,q=panel(f,725)
    a=cue(f,p,'old',None,None)
    b=cue(f,q[0],'reflect',None,None)
    assert torch.equal(a,b) and torch.equal(b,q[0][3])
    for k,v in enumerate(q):
        r,i,j,t,w=v
        assert np.all(B[i,j]==t.numpy())
        if k:
            assert (t.sum(1).abs()==(k<4)).all()
    assert np.all(A[p[1],p[2]]==a.numpy())
    y=torch.tanh(T*a.cumsum(1))
    test=metrics(y*M,y,b,b)
    assert np.allclose(test[:,[0,1,3]],1)
    assert np.allclose(test[:,[2,4,5]],0)
    assert np.isclose((P*ORDER).sum(),M)
    # Frobenius identity for the three signals at 120-degree intervals.
    unit=np.stack([np.cos(np.arange(3)*2*np.pi/3),np.sin(np.arange(3)*2*np.pi/3)],1)
    J=np.array([[0.,1.],[-1.,0.]])*2/np.sqrt(3)
    for r,u in [(np.eye(2),A),(np.diag([1,-1]),B)]:
        assert np.allclose((unit@r.T)@J@unit.T,u)
        for _ in range(10):
            w=g.normal(size=(2,2))
            prize=(unit@w.T)@J@unit.T
            expectation=0
            for sign in [-1,1]:
                law=np.exp(sign*T*u)
                expectation+=.5*sign*M*(prize*law).sum()/law.sum()
            assert np.isclose(expectation,M**2*(r*w).sum()/2)
    print('Exact transfer, counterfactual remapping, score checks and single-step moment passed.')


if __name__=='__main__':
    if len(sys.argv)==1:
        check()
    else:
        run(sys.argv[1],int(sys.argv[2]))
