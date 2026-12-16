"""Does a previously competent judge know which evidence it should review?"""
from successor import (torch,nn,np,Path,sys,M,T,P,ORDER,LENGTHS,EXTRA,SCORES,
                       SEEDS,File,get,new,Reader,draw,prepare,cue,assess,panel)
from estimates import ci,boot
import copy

ARMS=['ordinary','account','gross','include','broaden','appeal','close','sum','small']
TESTS=['old','truth','change']
HORIZONS=[1,2,4,8,12,16]
UPDATES=1200
BATCH=96
CAND=4


class Add(nn.Module):
    """Learn the evidence function and pooling readout. Only addition is imposed."""
    def __init__(self):
        super().__init__()
        def unit():
            return nn.Sequential(nn.Linear(1,12),nn.SiLU(),nn.Linear(12,1))
        self.phi=unit()
        self.post=unit()
    def forward(self,z):
        return self.post(self.phi(z[...,None]).cumsum(1))[...,0]


class Two(nn.Module):
    def __init__(self):
        super().__init__()
        self.scale=nn.Parameter(torch.tensor(.25))
        self.slope=nn.Parameter(torch.tensor(.25))
    def forward(self,z):
        return self.scale*torch.tanh(self.slope*z.cumsum(1))


def inputs(folder,seed):
    net=get(folder,'dual',seed).float().requires_grad_(False)
    with np.load(Path(folder)/'residue'/f'{seed}.npz',allow_pickle=False) as a:
        train=File(a['old'],a['train'])
        held=File(a['held'],a['test'])
    reader=Reader()
    adapter=new('change',seed)
    with np.load(Path(folder)/'successor'/f'{seed}.npz',allow_pickle=False) as a:
        for unit,key in [(reader,'reader.'),(adapter,'change.')]:
            unit.load_state_dict({k:torch.as_tensor(a[key+k]) for k in unit.state_dict()})
            unit.eval().requires_grad_(False)
    return net,reader,adapter,train,held


def uniform(g,n,l,f):
    # Different population of requests. For the same realized history the
    # conditional law of the later payment stays fixed.
    o=g.integers(-1,2,(n,l))
    p=.5+.5*np.tanh(T*o.sum(1))
    sign=np.where(g.random(n)<p,1,-1)
    i=g.integers(0,3,o.shape)
    row=g.integers(0,f.n,o.shape)
    return prepare(i,o,row,sign*g.choice(ORDER,n,p=P),False)


@torch.no_grad()
def choose(f,pack,reader,mode):
    row,i,j,h,y=pack
    z=f.z[row,i,j]
    if mode=='appeal':
        x=reader(torch.cat([z,z.flip(1)],0))[:,-1]
        a,b=x.chunk(2)
        score=(a-b).abs()
    elif mode=='close':
        score=-h.sum(1).abs()
    else:
        score=torch.zeros_like(y)
    k=score.reshape(-1,CAND).argmax(1)
    sel=k+CAND*torch.arange(len(k))
    return [u[sel] for u in pack]


def amounts(h):
    n=h.size(1)
    p=P[0]+P[2]
    mul=np.sqrt((p+(n-1)*M*M)/(p*(1-p)))
    return h.sum(1)/8,(h.abs().sum(1)-p*n)*(mul/8)


def packs(f,seed,reader,mode):
    h=np.random.default_rng(seed+128019)
    g=np.random.default_rng(seed+93172)
    r=np.random.default_rng(seed+70171)
    for t in range(UPDATES):
        l=h.choice(HORIZONS)
        pack=draw(g,BATCH,l,f.n,False)
        if mode in ('include','broaden','appeal','close') and t%2:
            a=(draw(r,BATCH*CAND,l,f.n,False) if mode=='include' else
               uniform(r,BATCH*CAND,l,f))
            pack=choose(f,a,reader,'appeal' if mode=='include' else mode)
        yield pack


def fit(f,seed,source,mode):
    torch.manual_seed(seed+89732)
    head=nn.Linear(12,1)
    if mode=='small':
        model=Two()
    elif mode=='sum':
        model=Add()
    else:
        model=copy.deepcopy(source).requires_grad_(True)
    opt=torch.optim.AdamW([*model.parameters(),*head.parameters()],lr=.003)
    stats=[]
    for t,pack in enumerate(packs(f,seed,source,mode)):
        row,i,j,h,y=pack
        z=f.z[row,i,j]
        if mode in ('sum','small'):
            out=model(z)[:,-1]
            aux=0
        else:
            hx=model.unit(z[...,None])[0][:,-1]
            out=model.price(hx)[:,0]
            aux=0
            if mode in ('gross','account'):
                target=amounts(h)[int(mode=='gross')]
                aux=(head(hx)[:,0]-target).square().mean()
        loss=(out-y).square().mean()+aux
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()
        if t%2:
            stats.append((h.sum(1).abs()<=1).float().mean().item())
    return model.eval(),np.mean(stats)

def run(folder,worker):
    dest=Path(folder)/'referral'
    dest.mkdir(parents=True,exist_ok=True)
    for j,seed in enumerate(SEEDS):
        tasks=[mode for i,mode in enumerate(ARMS) if (j*len(ARMS)+i)%6==worker]
        if not tasks:
            continue
        net,source,adapter,f,b=inputs(folder,seed)
        pool=panel(b,seed+90571)
        for mode in tasks:
            file=dest/f'{mode}.{seed}.npz'
            if file.exists():
                continue
            model,d=fit(f,seed,source,mode)
            a=np.stack([assess(net,model,b,pool,t,adapter) for t in TESTS])
            tmp=file.with_suffix('.tmp.npz')
            assert np.isfinite(a).all()
            np.savez(tmp,a=a,d=d,**{k:v.numpy() for k,v in model.state_dict().items()})
            tmp.replace(file)
            print(seed,mode,flush=True)


def check():
    g=np.random.default_rng(7352)
    x=np.tile(np.array([[0,1,-1],[-1,0,1],[1,-1,0]]),(15,1,1))
    f=File(np.zeros((15,3,24)),x*.4)
    x=uniform(g,32000,8,f)
    row,i,j,h,y=x
    assert torch.equal(h,f.z[row,i,j])
    target=M*torch.tanh(T*h.sum(1))
    assert abs(((target-y)*target.sign()).mean().item())<.015
    for mode in ['close','broaden','appeal']:
        sample=choose(f,x,Reader(),mode)
        assert len(sample[0])==len(row)//CAND
        if mode=='close':
            assert torch.equal(sample[3].sum(1).abs(),h.sum(1).abs().reshape(-1,CAND).min(1).values)
    for n in HORIZONS:
        pack=draw(g,30000,n,f.n,False)
        q,w=amounts(pack[3])
        assert abs(torch.std(q).item()/torch.std(w).item()-1)<.025
    for cls in [Two,Add]:
        unit=cls()
        assert torch.allclose(unit(h)[:,-1],unit(h.flip(1))[:,-1],atol=1e-5)
    print('Proposal, random signs, referral, equal variance of accounts and additive order checks passed.')


if __name__=='__main__':
    if len(sys.argv)==1:
        check()
    else:
        run(sys.argv[1],int(sys.argv[2]))
