"""Partly preserve local processing in layer two. One scalar label, no lookahead."""
from compact import nn,torch,np,sys,features,Game,Path,Readings,tab

KINDS=['global','local']
RUNS=range(91400,91408)


class Hybrid(nn.Module):
    def __init__(self,kind):
        super().__init__()
        self.front=nn.Linear(2,4)
        self.mix=nn.Linear(32,96)
        self.mid=nn.Linear(96,32)
        self.last=nn.Linear(32,2)
        mask=torch.ones_like(self.mix.weight)
        if kind=='local':
            mask[:16]=torch.arange(32)[None,:]//4==torch.arange(16)[:,None]//2
        self.register_buffer('mask',mask)
        with torch.no_grad():
            self.front.bias.fill_(.3)
            self.mix.bias[:16].fill_(.2)

    def step(self,i,h):
        if i==0:
            return self.front(h).relu().flatten(1)
        if i==1:
            return nn.functional.linear(h,self.mix.weight*self.mask,self.mix.bias).relu()
        if i==2:
            return self.mid(h).relu()
        return nn.functional.softplus(self.last(h),beta=3)

    def forward(self,h):
        levels=[]
        for i in range(4):
            h=self.step(i,h)
            levels.append(h)
        return levels


def train(g,x,k,s,path):
    if path.exists():
        return
    torch.manual_seed(s)
    gen=torch.Generator().manual_seed(s+202)
    net=Hybrid(k)
    opt=torch.optim.AdamW(net.parameters(),lr=.004,weight_decay=.002)
    y=torch.tensor(g.score,dtype=torch.float32)
    for i in range(9000):
        if i in (5000,7000,8200):
            opt.param_groups[0]['lr']*=.25
        j=torch.randint(1,len(x),(512,),generator=gen)
        h=net(x[j])[-1]
        loss=(h[:,0]-h[:,1]-y[j]).square().mean()
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()
    tmp=path.with_suffix('.part.npz')
    np.savez(tmp,**{k:v.detach().numpy() for k,v in net.state_dict().items()})
    tmp.replace(path)
    print(path.name,flush=True)


def fetch(folder,k,s,fitted=True):
    torch.manual_seed(s)
    n=Hybrid(k)
    if fitted:
        with np.load(Path(folder)/f'{k}{s}.npz') as a:
            n.load_state_dict({j:torch.tensor(a[j]) for j in a.files})
    return n


if __name__=='__main__' and sys.argv[2].isdigit():
    g=Game()
    x=features(g)
    base=Path(sys.argv[1])
    base.mkdir(parents=True,exist_ok=True)
    s=RUNS[int(sys.argv[2])]
    for k in KINDS:
        train(g,x,k,s,base/f'{k}{s}.npz')

@torch.no_grad()
def assess(folder,dst):
    from replay import exact
    from types import SimpleNamespace
    g=Game()
    x=features(g)
    a=Readings(g)
    results=[]
    thresholds=[]
    examples=[]
    for kind in KINDS:
        options=[]
        for s in RUNS:
            for step in (0,1):
                levels=fetch(folder,kind,s,step)(x)
                h=levels[-1].numpy()
                q=g.quality(h[:,0]-h[:,1])
                rows=[]
                for l,v in enumerate(levels,1):
                    rows+=a.evaluate(v.numpy().astype(float),kind,s,l)[0]
                hits=list(exact(a,kind,SimpleNamespace(layers=levels),s))
                for t in hits:
                    t.update(fitted=step)
                thresholds+=hits
                count=[]
                good=[]
                named=[]
                for l in range(1,5):
                    units={r['unit'] for r in hits if r['layer']==l}
                    labels={r['unit'] for r in rows if r['layer']==l and r['status']=='supported'}
                    count.append(len(units))
                    good.append(len(units&labels))
                    named.append(len(labels))
                row=dict(model=kind,seed=s,fitted=step,optimal=int(q[0]),x=int(q[2]),o=int(q[3]),
                      exact_all=int(all(count)),both_all=int(all(good)),supported=sum(named))
                for name,series in [('binary',count),('both',good),('supported',named)]:
                    row.update({name+str(i+1):j for i,j in enumerate(series)})
                results.append(row)
                if step:
                    key=(q[0]==4520,all(count),min(good),sum(good),-s)
                    options.append((key,rows))
                    print(kind,s,int(q[0]),count,good,named)
        key,rows=max(options,key=lambda t:t[0])
        examples+=rows
        print('selected',kind,-key[-1])
    tab(Path(dst)/'hybrid.csv',results)
    tab(Path(dst)/'hybrid_bits.csv',thresholds)
    tab(Path(dst)/'hybrid_units.csv',examples)


if __name__=='__main__' and not sys.argv[2].isdigit():
    assess(*sys.argv[1:])
