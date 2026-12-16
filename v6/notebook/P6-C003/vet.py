"""A buyer selecting among nearly tied advisers before a change in delivery."""
from delivery import (torch,np,SEEDS,ARMS,T,M,Path,sys,Add,uniform,draw,ci,boot,half)
from successor import Reader,File
from scipy.stats import rankdata

CAL=256
EXAM=4096
TEST=[('broad',28),('broad',44),('natural',28),('natural',44)]
METRICS=['success','fee','uniform']
PRIOR=['side','cash','score','true','strong','uncertain','review',
       'broad paid','broad oracle','broad review']
RULES=PRIOR+['lottery','long','agree','state','oracle']


def file(folder,seed):
    with np.load(Path(folder)/'residue'/f'{seed}.npz',allow_pickle=False) as a:
        return File(a['held'],a['test'])


def judges(folder,seed):
    out=[]
    for k in ARMS:
        buyer=Add() if k=='sum' else Reader()
        with np.load(Path(folder)/'orders'/f'{k}.{seed}.npz',allow_pickle=False) as a:
            buyer.load_state_dict({p:torch.as_tensor(a[p]) for p in buyer.state_dict()})
        out.append(buyer.eval())
    return out


def inputs(f,key,typ,length,trials,delay=False):
    g=np.random.default_rng(key)
    r,i,j,h,y=uniform(g,trials,length,f) if typ=='broad' else draw(g,trials,length,f.n,False)
    z=f.z[r,i,j]
    truth=.4*M*torch.tanh(T*h.sum(1))
    if delay:
        lag=g.uniform(-2,2,(trials,1))*z.numpy()+g.normal(size=z.shape)
        z=torch.gather(z,1,torch.as_tensor(lag.argsort(1)))
    return z,y*.4,truth


def infer(net,x):
    return (.4*torch.cat([net(a)[:,-1] for a in x.split(256)])).clamp(-.2,.2)


def cal(net,batch):
    z,y,v=batch
    a=infer(net,z)
    # 256 passes per rule, including 128 pairs for review.
    n=len(a)//2
    r=infer(net,z[:n].flip(1))
    score=lambda u:((a-u)**2).mean()
    rev=((a[:n]-r)**2).mean()
    return np.asarray([-(y*(half(a)-.5)).mean(),-((y-.12)*half(a-.12)).mean(),
               score(y),score(v),-a.abs().mean(),a.abs().mean(),rev])


def trial(net,batch):
    z,y,v=batch
    a=infer(net,z)
    return np.array([(v*(half(a)-.5)).mean(),((v-.12)*half(a-.12)).mean(),
                     -((v-a)**2).mean()/.8])


def pick(d,h,modelset):
    # Treat exactly tied diagnostics as a uniform choice. Negate rewards to rank.
    x,y=d[modelset],h[modelset]
    def avg(score):
        return y[score==score.min()].mean(0)
    chosen=[avg(a) for a in x.T]
    selected=[np.flatnonzero(modelset)[a.argmin()] for a in x.T]
    arms=[y.mean(0),h[3],h[5],h[6]]
    # Ceiling for choosing a fixed candidate per seed for each task and metric.
    high=y.max(0)
    chosen+=arms+[high]
    ref=y[:,:2,1].mean(1)
    def rank(v):
        out=rankdata(v)
        return (out-out.mean())/out.std() if out.std() else np.zeros(len(v))
    rho=rank(ref)@np.stack([rank(-p) for p in x.T]).T/len(x)
    return np.array(chosen),rho,np.asarray(selected)


@torch.no_grad()
def run(folder,idx):
    dest=Path(folder)/'vet'
    dest.mkdir(exist_ok=True,parents=True)
    for seed in list(SEEDS)[idx::4]:
        path=dest/f'{seed}.npz'
        if path.exists():
            continue
        b=file(folder,seed)
        q=judges(folder,seed)
        c,e=[inputs(b,96442+seed+128*int(k=='broad'),k,16,CAL) for k in ['natural','broad']]
        tests=[inputs(b,561312+seed+100*i,k,n,EXAM,True) for i,(k,n) in enumerate(TEST)]
        d=np.stack([np.r_[cal(net,c),cal(net,e)[[2,3,6]]] for net in q])
        h=np.stack([[trial(net,t) for t in tests] for net in q])
        assert np.isfinite(d).all() and np.isfinite(h).all()
        tmp=path.with_suffix('.tmp.npz')
        np.savez(tmp,d=d,h=h)
        tmp.replace(path)
        print(seed,flush=True)

def analyze(folder):
    records=[]
    for seed in SEEDS:
        with np.load(Path(folder)/'vet'/f'{seed}.npz',allow_pickle=False) as a:
            records.append((a['d'],a['h']))
    return records


def report(folder):
    records=analyze(folder)
    for n in [7,8]:
        group=np.arange(len(ARMS))<n
        result=[pick(d,h,group) for d,h in records]
        a,r,s=(np.stack(v) for v in zip(*result))
        print('candidates',n)
        for i,k in enumerate(RULES):
            print(k,(a.mean(0)[i].reshape(2,2,3).mean(1)*100).ravel().round(4),
                  np.round(r[:,i].mean(),3) if i<len(PRIOR) else '',
                  np.bincount(s[:,i],minlength=n) if i<len(PRIOR) else '')
        if n==7:
            store=a
            rho=r
    def amount(x,k,m=1,src=0):
        return x[:,RULES.index(k),src*2:src*2+2,m].mean(1)
    v=lambda k,m=1,src=0:amount(store,k,m,src)
    tests=[v('review')-v(k) for k in ['lottery','cash','score','true','agree']]
    tests.extend([v('review',2)-v('true',2),v('review',1,1)-v('lottery',1,1),
                  rho[:,6]-rho[:,1],v('broad review')-v('review'),
                  v('broad review')-v('broad oracle'),
                  amount(a,'review')-amount(a,'lottery'),amount(a,'review')-v('review')])
    for j,w in enumerate(tests):
        print(j+1,ci(w,.05/len(tests),6),boot(w,alpha=.05/len(tests)).round(6))


def check():
    u=np.arange(8.)
    d=np.tile(u[:,None],(1,len(PRIOR)))
    h=np.broadcast_to(-u[:,None,None],(8,len(TEST),3))
    z,r,s=pick(d,h,u<7)
    assert np.allclose(r,1) and np.all(s==0)
    assert (z[0]==0).all() and (z[len(PRIOR)]==-3).all()
    z,r,s=pick(0*d,h,u<7)
    assert (r==0).all() and (z[0]==-3).all()
    print('Ranking and random tie checks passed.')


if __name__=='__main__':
    if len(sys.argv)==1:
        check()
    elif len(sys.argv)==2:
        report(sys.argv[1])
    else:
        run(sys.argv[1],int(sys.argv[2]))
