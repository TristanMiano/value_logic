"""Tied line filters, no child positions. Score by a fixed difference."""
from fit import nn,torch,Path,np,sys,Game
from game import LINES
from atlas import Readings,tab

RUN=range(91300,91308)
ARMS={f'{name}{f}':(name,f,n) for name in ['net','roles','pure'] for f,n in [(3,32),(4,24)]}


def features(g):
    counts=g.x.reshape(-1,2,9)[:,:,LINES].sum(3).transpose(0,2,1)
    _,ix=np.unique(counts.reshape(len(g.ply),-1),axis=0,return_inverse=True)
    assert ix.max()==5443
    back=np.zeros((5444,2))
    back[ix]=g.pair
    assert np.allclose(back[ix],g.pair)
    return torch.tensor(counts)


class Lines(nn.Module):
    def __init__(self,k):
        super().__init__()
        name,f,n=ARMS[k]
        self.front=nn.Linear(2,f)
        self.center=nn.Linear(f*8,n)
        self.tail=nn.Linear(n,2)

    def forward(self,x):
        a=self.front(x).relu().flatten(1)
        b=self.center(a).relu()
        h=nn.functional.softplus(self.tail(b),beta=3)
        return a,b,h


def train(g,x,k,seed,path):
    if path.exists():
        return
    torch.manual_seed(seed)
    gen=torch.Generator().manual_seed(seed+103)
    net=Lines(k)
    with torch.no_grad():
        net.front.bias.fill_(.3)
    opt=torch.optim.AdamW(net.parameters(),lr=.008,weight_decay=.002)
    y=torch.tensor(g.pair,dtype=torch.float32)
    if k.startswith('pure'):
        y=torch.tensor(np.stack([g.force==1,g.force==-1],1),dtype=torch.float32)
    for i in range(7000):
        if i in (3900,5200,6300):
            opt.param_groups[0]['lr']*=.25
        j=torch.randint(1,len(x),(512,),generator=gen)
        a,b=(net(x[j])[-1]-y[j]).unbind(1)
        loss=(a.square()+b.square() if k.startswith('roles') else (a-b).square()).mean()
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()
    tmp=path.with_suffix('.part.npz')
    np.savez(tmp,**{k:v.detach().numpy() for k,v in net.state_dict().items()})
    tmp.replace(path)
    print(path.name,flush=True)


def restore(folder,k,s):
    net=Lines(k)
    with np.load(Path(folder)/f'{k}{s}.npz') as ar:
        net.load_state_dict({j:torch.tensor(ar[j]) for j in ar.files})
    return net


@torch.no_grad()
def survey(g,x,folder,dst):
    a=Readings(g)
    atlas=[]
    rows=[]
    baseline=[]
    for k in ARMS:
        stats=[]
        for s in RUN:
            torch.manual_seed(s)
            initial=Lines(k)
            initial.front.bias.fill_(.3)
            support=[]
            for i,h in enumerate(initial(x),1):
                records=a.evaluate(h.numpy().astype(float),k,s,i)[0]
                support.append(sum(q['status']=='supported' for q in records))
            baseline.append(dict(model=k,seed=s,first=support[0],second=support[1],end=support[2]))
            net=restore(folder,k,s)
            layers=net(x)
            h=layers[-1].numpy()
            q=g.quality(h[:,0]-h[:,1])
            strong=int(q[0]>=.99*4520 and min(q[2:4])>=0)
            data=[]
            best=[]
            counts=[]
            for i,v in enumerate(layers,1):
                r,gl,w,b,d,te=a.evaluate(v.numpy().astype(float),k,s,i)
                data+=r
                best.append(d[:,:a.n].max())
                counts.append(sum(row['status']=='supported' for row in r))
            key=(strong,min(best),sum(z['validation']>=.5 for z in data),-s)
            stats.append((key,data))
            rows.append(dict(model=k,seed=s,optimal=int(q[0]),strong=strong,x=int(q[2]),
                      o=int(q[3]),x_random=q[4],o_random=q[5],
                      first=counts[0],second=counts[1],end=counts[2],supported=sum(counts),
                      partial=sum(z['status']=='partial' for z in data),
                      silent=sum(z['status']=='silent' for z in data)))
        key,data=max(stats,key=lambda z:z[0])
        atlas+=data
        print(k,-key[-1],[(r['optimal'],r['strong'],r['supported']) for r in rows[-len(RUN):]])
    tab(Path(dst)/'compact.csv',rows)
    tab(Path(dst)/'lines.csv',atlas)
    tab(Path(dst)/'compact_init.csv',baseline)


if __name__=='__main__':
    g=Game()
    x=features(g)
    path=Path(sys.argv[1])
    path.mkdir(parents=True,exist_ok=True)
    if sys.argv[2].isdigit():
        s=RUN[int(sys.argv[2])]
        for k in ARMS:
            train(g,x,k,s,path/f'{k}{s}.npz')
    else:
        survey(g,x,path,sys.argv[2])
