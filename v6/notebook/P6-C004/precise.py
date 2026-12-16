"""Eight paired starts for four levels of exposure to different prizes."""
from fit import Path,sys,np,nn,torch,Game


class Pair(nn.Module):
    def __init__(self):
        super().__init__()
        self.seq=nn.Sequential(nn.Linear(18,128),nn.ReLU(),nn.Linear(128,64),nn.ReLU(),
                               nn.Linear(64,32),nn.ReLU(),nn.Linear(32,2),nn.Softplus(beta=3))

    def forward(self,x):
        return self.seq(x)


REGIMES={'single':0,'slight':.05,'third':1/3,'full':1}
RUNS=range(91200,91208)


def fit(g,d,seed,path):
    if path.exists():
        return
    x=torch.from_numpy(g.x)
    y=torch.tensor(g.pair,dtype=torch.float32)
    torch.manual_seed(seed)
    gen=torch.Generator().manual_seed(seed+737)
    m=Pair()
    opt=torch.optim.AdamW(m.parameters(),lr=.003)
    for i in range(8000):
        if i in (4000,5700,6800,7600):
            opt.param_groups[0]['lr']*=.3
        j=torch.randint(1,len(x),(512,),generator=gen)
        a,b=(m(x[j])-y[j]).unbind(1)
        loss=((a-b)**2+d**2*(a+b)**2).mean()
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()
    tmp=path.with_suffix('.part.npz')
    np.savez(tmp,**{k:v.detach().numpy() for k,v in m.state_dict().items()})
    tmp.replace(path)
    print(path.name,flush=True)


def obtain(folder,tag,seed):
    net=Pair()
    with np.load(Path(folder)/f'{tag}{seed}.npz') as f:
        net.load_state_dict({k:torch.tensor(f[k]) for k in f.files})
    return net


@torch.no_grad()
def report(folder,file):
    from atlas import Readings,interval,tab
    from equality import groups
    g=Game()
    a=Readings(g)
    i,j=groups(g,g.score)
    y=g.pair.sum(1)
    delta=y[j]-y[i]
    price=2*g.pair[:,0]+g.pair[:,1]
    r=[]
    for k in REGIMES:
        for seed in RUNS:
            m=obtain(folder,k,seed)
            H=m(torch.from_numpy(g.x)).numpy().astype(float)
            q=g.quality(H[:,0]-H[:,1])
            est=(H[j]-H[i]).sum(1)
            loss,hit=a.compare(2*H[:,0]+H[:,1],price)
            z=g.test
            err=(H[z]-g.pair[z])
            r.append(dict(arm=k,seed=seed,hits=int(q[0]),x=int(q[2]),o=int(q[3]),
                pair_mae=np.abs(err).mean(),eq_r2=1-np.sum((delta-est)**2)/np.sum(delta**2),
                eq_dir=np.mean(est*delta>0),both=np.mean(((H[j]-H[i])*delta[:,None]>0).all(1)),
                regret=loss,hit=hit,global_r2=1-np.sum(err**2)/np.sum((g.pair[z]-g.pair[z].mean(0))**2)))
    tab(file,r)
    def val(k,c='eq_r2'):
        return np.array([x[c] for x in r if x['arm']==k])
    for k in REGIMES:
        print(k,{a:round(val(k,a).mean(),6) for a in list(r[0])[2:]},val(k).round(4))
    for d in [val('full')-val('single'),val('full')-val('third'),
              val('single','regret')-val('full','regret'),val('full')]:
        print(interval(d,.05/4),'median',np.median(d),'positive',(d>0).sum())


if __name__=='__main__':
    folder=Path(sys.argv[1])
    folder.mkdir(parents=True,exist_ok=True)
    if sys.argv[2].isdigit():
        g=Game()
        for k,d in REGIMES.items():
            s=RUNS[int(sys.argv[2])]
            fit(g,d,s,folder/f'{k}{s}.npz')
    else:
        report(folder,sys.argv[2])
