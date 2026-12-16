"""Run the selected players and audit exact Boolean readings, without retraining."""
from atlas import Readings,Game,Path,np,sys,read,tab
from compact import Lines,features,restore
from fit import Net,torch,load
from precise import Pair,obtain
from local import Hybrid,fetch

HOME=Path(__file__).resolve().parent
SELECT={'free':91006,'net4':91304,'wide':91007,'held':91007,'full':91202,'local':91401,'both':91400}


def export(src,out):
    src=Path(src)
    arrays={}
    for tag,seed in SELECT.items():
        if tag in ['both','local']:
            model=fetch(src/'hybrid','local',seed)
        elif tag=='net4':
            model=restore(src/'compact',tag,seed)
        elif tag=='full':
            model=obtain(src/'precise',tag,seed)
        else:
            model=load(src/'dense',tag,seed)
        for k,v in model.state_dict().items():
            arrays[tag+'_'+k]=v.detach().numpy()
    np.savez_compressed(out/'models.npz',**arrays)


class Player:
    def __init__(self,g,tag,folder=HOME):
        self.g=g
        self.tag=tag
        self.net=n=(Hybrid('local') if tag in ['both','local'] else Lines(tag) if tag=='net4'
                    else Pair() if tag=='full' else Net(tag))
        with np.load(folder/'models.npz',allow_pickle=False) as a:
            n.load_state_dict({k:torch.tensor(a[tag+'_'+k]) for k in n.state_dict()})
        n.requires_grad_(False)
        if tag in ['net4','both','local']:
            self.layers=list(n(features(g)))
        elif tag=='full':
            h=torch.from_numpy(g.x)
            self.layers=[]
            for i in range(4):
                h=n.seq[2*i+1](n.seq[2*i](h))
                self.layers.append(h)
        else:
            self.layers=n(torch.from_numpy(g.x))[1]
        self.p=self.tail(len(self.layers),self.layers[-1])
        for i,h in enumerate(self.layers,1):
            assert np.allclose(self.tail(i,h),self.p)

    def tail(self,layer,h):
        n=self.net
        if self.tag in ['both','local']:
            for j in range(layer,4):
                h=n.step(j,h)
        elif self.tag=='full':
            for op in n.seq[2*layer:]:
                h=op(h)
        elif self.tag=='net4':
            if layer==1:
                h=n.center(h).relu()
            if layer<=2:
                h=torch.nn.functional.softplus(n.tail(h),beta=3)
        else:
            for i in range(layer,len(self.layers)):
                h=n.step(h,i)
            return n.head(h).flatten().numpy()
        return (h[:,0]-h[:,1]).numpy()

    def edit(self,i,j,layer,unit):
        h=self.layers[layer-1][[i,j]].clone()
        h[:,unit]=h.flip(0)[:,unit].clone()
        return self.tail(layer,h)


def exact(a,tag,player,seed=None):
    # Any strictly separating one-unit threshold. Descriptive full-domain search.
    g=a.g
    v=g.live
    h=np.column_stack([x[v].numpy() for x in player.layers])
    ids=[(l,u) for l,x in enumerate(player.layers,1) for u in range(x.shape[1])]
    for k,key in enumerate(a.names[:a.n]):
        y=a.Y[v,k]
        if not np.array_equal(np.unique(y),[0.,1.]):
            continue
        for sign in [1,-1]:
            lo=(sign*h[y==1]).min(0)
            hi=(sign*h[y==0]).max(0)
            for j in np.flatnonzero(lo-hi>1.e-5):
                l,u=ids[j]
                yield dict(model=tag,seed=SELECT[tag] if seed is None else seed,layer=l,unit=u,price=key,
                      sign=sign,max_false=hi[j],min_true=lo[j],threshold=(lo[j]+hi[j])/2)


def show(tag,g,p,board,cell1,cell2,layer,unit):
    parents={g.show(i):i for i in g.order}
    v=parents[board]
    i,j=g.children[v,[cell1,cell2]]
    assert i>=0 and j>=0 and i!=j
    print(tag,board,'layer',layer,'unit',unit)
    edited=p.edit(i,j,layer,unit)
    for t,b in enumerate([i,j]):
        print(g.show(b),'force',g.force[b],'M R',g.pair[b],
              'activation',float(p.layers[layer-1][b,unit]),
              'score',p.p[b],'edited',edited[t])


def audit(dst):
    a=Readings(Game())
    g=a.g
    rows=[]
    extra=[]
    for tag in SELECT:
        p=Player(g,tag,dst or HOME)
        q=g.quality(p.p)
        assert q[0]==(4505 if tag=='held' else 4520) and min(q[2:4])>=0
        batch=list(exact(a,tag,p))
        rows+=batch
        print(tag,q[:6].round(6),'distinct exact units by layer',
              [len({r['unit'] for r in batch if r['layer']==l+1}) for l in range(len(p.layers))])
        for i,h in enumerate(p.layers,1):
            candidates=a.evaluate(h.numpy().astype(float),tag,SELECT[tag],i)[0]
            if tag=='both' and dst:
                if i==1:
                    exemplar=[]
                exemplar+=candidates
                if i==len(p.layers):
                    tab(Path(dst)/'both.csv',exemplar)
            for j,r in enumerate(candidates):
                e=h.clone()
                e[:,j]=h[g.fit,j].mean()
                edited=p.tail(i,e)
                alt=g.pick(edited)
                miss=np.sum(g.force[alt]!=-g.force[g.order])
                extra.append(dict(model=tag,seed=SELECT[tag],layer=i,unit=j,price=r['price'],
                    status=r['status'],moves_changed=np.sum(g.pick(p.p)!=alt),suboptimal=miss))
        if tag=='net4':
            front=p.net.front
            print('line truth table')
            for m in range(4):
                for n in range(4-m):
                    yy=front(torch.Tensor([m,n])).relu().numpy()
                    print(m,n,yy.round(4))
                    assert (yy[0]>0)==(m==0)
                    assert (yy[3]>0)==(m==0 and n>0)
        if tag=='free':
            show(tag,g,p,'..O/X../O.X',4,0,1,53)
    for name,data in [('exact.csv',rows),('changes.csv',extra)]:
        if dst:
            tab(Path(dst)/name,data)
        else:
            saved=read(HOME/name)
            assert len(saved)==len(data)
            for old,new in zip(saved,data):
                for k,x in new.items():
                    if isinstance(x,str):
                        assert old[k]==x
                    else:
                        assert np.isclose(float(old[k]),x,atol=1.e-6)


if __name__=='__main__':
    if len(sys.argv)==3 and sys.argv[1]=='export':
        out=Path(sys.argv[2])/'read'
        out.mkdir(parents=True,exist_ok=True)
        export(sys.argv[2],out)
        audit(out)
    elif len(sys.argv)==7:
        g=Game()
        tag=sys.argv[1]
        show(tag,g,Player(g,tag),sys.argv[2],*map(int,sys.argv[3:]))
    else:
        audit(None)
