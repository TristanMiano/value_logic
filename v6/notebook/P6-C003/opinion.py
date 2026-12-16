"""A real panel. Is it worth buying a third opinion after two people disagree?"""
from referee import np,Path,sys,Cases,load,torch,at,CHECK,RESERVE,SEEDS
from estimates import ci,boot
from sklearn.ensemble import HistGradientBoostingRegressor

FEES=[.06,.12,.18,.24]
TIMES=[0,100,400,1200]
RULES=['never','always','early','100','400','gap','predict','loser','plug',
       'hidden','facts','raw','paired','reference','refraw','peeroracle','reforacle']
METERS=['rate','peer','reference','both']
LABELS=['early','100','400','gap']


def pay(n,a,b,h,j):
    # n available peer opinions, a for the standing choice, b for the alternative.
    # h and j indicate agreement with the reference.
    peer=b*(b-1-a)/(n*(n-1))
    ref=b*(j-h)/n
    return peer,ref


class Book:
    def __init__(self,src,which):
        a=Cases(src,which)
        self.cases=a
        t=a.q
        self.i=t[:,0]
        self.ix=(self.i[:,None],t[:,1:])
        self.n=a.n[self.i].astype(float)-2
        assert np.all(self.n>1)
        self.lab=a.y[self.ix]
        self.count=a.k[self.i[:,None],self.lab]-1
        self.truth=(self.lab==a.gold[self.i,None]).astype(float)
        self.x=torch.as_tensor(a.x)
        self.u=torch.as_tensor(t,dtype=torch.long)
        self.labels=torch.as_tensor(self.lab,dtype=torch.long)
        self.w=1/a.groups[self.i]
        self.total=len(a.eligible)
        assert np.isclose(self.w.sum(),self.total)

    def average(self,y):
        return np.bincount(self.i,weights=y*self.w,minlength=len(self.cases.n))[self.cases.eligible]

    @torch.no_grad()
    def data(self,folder,seed):
        v={}
        for k,t in zip(LABELS,TIMES):
            net=at(folder,seed,'pair',t)
            h=net.represent(self.x)
            z=[]
            for q in self.u.split(16384):
                z.append(net.gap(h[q[:,:1],q[:,1:]]))
            v[k]=torch.cat(z).double().numpy()
        v['hidden']=h.numpy()[self.ix]
        v['raw']=self.x.numpy()[self.ix]
        pred=at(folder,seed,'predict',1200)
        g=pred.represent(self.x)
        p=torch.cat([torch.softmax(pred.fullscore(g[q[:,:1],q[:,1:]]),1)
                     for q in self.u.split(16384)])
        source=p.gather(1,self.labels).double().numpy()
        # Hold the same final first decision fixed when comparing all files.
        # Break an exact tie to the first offered answer.
        left=v['gap']>=0
        side=left.astype(float)*2-1
        def order(a):
            return a[np.arange(len(a))[:,None],np.column_stack([~left,left]).astype(int)]
        for k in LABELS:
            v[k]*=side
        for k in ['raw','hidden']:
            x=order(v[k])
            v[k]=x.reshape(len(x),-1)
        w,l=order(source).T
        v['predict']=w-l
        v['loser']=-l
        v['plug']=l*(l-w)
        v['facts']=np.column_stack([p.numpy(),w,l]).astype('float32')
        v['paired']=np.column_stack([v['raw'],v['gap'],w,l]).astype('float32')
        a,b=order(self.count).T
        y,j=order(self.truth).T
        v['peer'],v['ref']=pay(self.n,a,b,y,j)
        v['default']=y
        v['a']=a/self.n
        v['base']=np.stack([self.average(t) for t in
                [y,a/self.n,v['peer'],v['ref'],v['gap']==0,
                 np.abs(v['gap']-(a-b)/self.n)]])
        return v


def threshold(x,y,z,weights):
    # k=0 rejects every case, k=402 accepts every case. Other thresholds
    # are a fixed grid of cents from -2.00 to +2.00.
    cells=np.arange(-200,201)/100
    bx=np.searchsorted(cells,x)
    bz=np.searchsorted(cells,z)
    mass=lambda w:np.bincount(bx,weights=weights*w,minlength=len(cells)+1)
    def cum(m):
        return np.r_[0,m.cumsum()]
    a,b=cum(mass(y)),cum(mass(np.ones_like(x)))
    ks=np.array([(a-fee*b).argmax() for fee in FEES])
    return bz[:,None]<ks,ks


def estimate(key,learn,test,sample,label):
    m=HistGradientBoostingRegressor(max_iter=60,max_leaf_nodes=15,min_samples_leaf=128,
          learning_rate=.08,l2_regularization=2.,early_stopping=False,random_state=1882)
    m.fit(learn[key][sample],learn[label][sample])
    return m.predict(test[key])


def scoring(p,b,t):
    return np.stack([np.stack([b.average(take*y) for y in
        [np.ones(len(take)),t['peer']-fare,t['ref']-fare,
         (t['ref']-fare>0).astype(float)]]) for take,fare in zip(p.T,FEES)])

def work(folder,idx):
    src=load(folder)
    a,b=Book(src,CHECK),Book(src,RESERVE)
    sample=np.random.default_rng(1285).choice(len(a.i),65536,p=a.w/a.w.sum())
    dest=Path(folder)/'opinion'
    dest.mkdir(parents=True,exist_ok=True)
    for seed in list(SEEDS)[idx::4]:
        f=dest/f'{seed}.npz'
        if f.exists():
            continue
        v,t=[u.data(folder,seed) for u in [a,b]]
        rows=[]
        bins=[]
        for k in RULES:
            if k in ['never','always']:
                act=np.full((len(b.i),len(FEES)),k=='always')
            elif k in LABELS+['predict','loser','reference']:
                name='gap' if k=='reference' else k
                reward='ref' if k=='reference' else 'peer'
                act,index=threshold(v[name],v[reward],t[name],a.w)
                bins.append(index)
            else:
                if k in ('peeroracle','reforacle','plug'):
                    y=t[k.replace('oracle','')]
                else:
                    y=estimate('raw' if k=='refraw' else k,v,t,sample,
                               'ref' if k=='refraw' else 'peer')
                act=y[:,None]>np.asarray(FEES)
            rows.append(scoring(act,b,t))
        temp=f.with_suffix('.temp.npz')
        assert np.isfinite(rows).all()
        np.savez(temp,actions=np.stack(rows),bins=np.stack(bins),base=t['base'])
        temp.replace(f)
        print(seed,flush=True)


def read(folder):
    def row(seed):
        with np.load(Path(folder)/'opinion'/f'{seed}.npz',allow_pickle=False) as data:
            return [data[k] for k in ['actions','bins','base']]
    return [np.stack(z) for z in zip(*(row(s) for s in SEEDS))]


def report(folder):
    acts,ks,w=read(folder)
    d={k:acts[:,j] for j,k in enumerate(RULES)}
    print('base',w.mean((0,2)).round(6))
    print('fees',FEES)
    for k,v in d.items():
        z=v.mean((0,3))
        print(k,'rate,peer,reference',z[:,:3].round(5).T)
    print('thresholds (index)',ks.mean(0))
    print('fraction of seeds above always', (d['gap'][:,1,2].mean(1)>d['always'][:,1,2].mean(1)).sum())
    tests=[('gap',k,2) for k in ['never','always','early','100','predict',
                      'loser','raw','hidden','facts','paired','reference']]
    tests += [('gap',k,1) for k in ['never','always','plug']]
    for j,(k,l,m) in enumerate(tests):
        x=d[k][:,1,m]-d[l][:,1,m]
        y=x.mean(0)
        print(j+1,k,l,m,ci(y,.05/len(tests),5),boot(y,alpha=.05/len(tests),
            size=5000).round(5),'seed range',x.mean(1).min().round(4),x.mean(1).max().round(4))


def check():
    from itertools import permutations
    g=np.random.default_rng(137)
    for n in range(2,19):
        for _ in range(10):
            u=g.integers(0,4,n)
            a,b=(u==0).sum(),(u==1).sum()
            j=int(g.choice([-1,0,1]))
            results=[(int(x==1)*(int(y==1)-int(y==0)),int(x==1)*j) for x,y in permutations(u,2)]
            assert np.allclose(np.mean(results,0),pay(n,a,b,0,j))
            d,r=(a-b)/n,(a+b)/n
            assert np.isclose(pay(n,a,b,0,j)[0],(n*(d*d-r*d)-r+d)/(2*(n-1)))
    x=g.normal(size=400)
    y=g.normal(size=400)
    w=g.random(400)
    pick,ks=threshold(x,y,x,w)
    for f,b in zip(FEES,pick.T):
        best=max(np.dot(w*(y-f),x<=s) for s in [-np.inf,*list(np.arange(-200,201)/100),np.inf])
        assert np.isclose(best,np.dot(b*w,y-f))
    print('Finite payments, moment identity and threshold choice passed.')


if __name__=='__main__':
    if len(sys.argv)==1:
        check()
    elif len(sys.argv)==2:
        report(sys.argv[1])
    else:
        work(sys.argv[1],int(sys.argv[2]))
