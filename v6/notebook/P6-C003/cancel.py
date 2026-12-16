"""Which part of the additive reader fails to cancel evidence?"""
from delivery import torch,np,Path,sys,inputs,N,cue,orders,half,T,M,draw,SEEDS,Add,ci,boot,TESTS
from referral import Two

FIX=['none','reader','input','both','snap','minimal','minimalSnap']
DUTY=['side','buy','absolute']


def models(folder,seed):
    out=[]
    for name,cls in [('sum',Add),('small',Two)]:
        item=cls()
        with np.load(Path(folder)/'referral'/f'{name}.{seed}.npz',allow_pickle=False) as z:
            item.load_state_dict({k:torch.as_tensor(z[k]) for k in item.state_dict()})
        out.append(item.double().eval())
    return out


def parts(pair,z,kind):
    a,b=pair
    v=z.double()
    if kind in ('snap','minimalSnap'):
        v=v.round().clamp(-1,1)
    if kind.startswith('minimal'):
        return b(v)[:,-1]
    x=v[...,None]
    if kind in ('input','both','snap'):
        f=.5*(a.phi(x)-a.phi(-x))
    else:
        f=a.phi(x)
    t=f.sum(1)
    p=a.post(t)
    if kind in ('reader','both','snap'):
        p=.5*(p-a.post(-t))
    return p[:,0]


def metrics(y,p):
    v=.4*M*y
    a=v.abs().mean()*.5
    b=(v-.12).relu().mean()
    side=0 if a==0 else (v*(half(p)-.5)).mean()/a
    buy=0 if b==0 else ((v-.12)*half(.4*p-.12)).mean()/b
    return np.array([float(side),float(buy),float((v-.4*p).abs().mean())])


def levels(pair):
    a,b=pair
    m,v,p=a.phi(torch.tensor([-1.,0.,1.],dtype=torch.double)[:,None])[:,0]
    c,d=(m+p)*.5,(p-m)*.5
    # All possible compositions through 64, independently of order.
    x=[]
    for length in range(1,65):
        for used in range(1,length+1):
            x.extend((length,used,j) for j in range(-used,used+1,2) if j)
    n,l,s=torch.tensor(x,dtype=torch.double).T
    def totals(j,odd):
        q=a.post(j[:,None])[:,0]
        if odd:
            q=(q-a.post(-j[:,None])[:,0])*.5
        pre=(q*s<=0)
        return np.r_[1-pre.double().mean().item(),n[pre].min().item() if pre.any() else 65]
    base=l*c+(n-l)*v+s*d
    biased=totals(base,False)
    clean=totals(s*d,True)
    return np.r_[float(c/d),float(v/d),float((29*c+3*v)/d),biased,clean]


@torch.no_grad()
def sample(folder,seed):
    net,_,adapter,_,held=inputs(folder,seed)
    pair=models(folder,seed)
    rng=np.random.default_rng(220401+seed)
    def panel(m):
        if m is None:
            pack=draw(rng,N,32,held.n,False)
        else:
            pack,_=orders(rng,32,m,held)
        row,i,j,h,_=pack
        altered=row,i,(h.long()-i)%3,h,None
        y=torch.tanh(T*h.double().sum(1))
        def run(source):
            z=cue(held,altered if source=='change' else pack,source,adapter,net)
            return np.stack([metrics(y,parts(pair,z,k)) for k in FIX])
        return np.stack([run(t) for t in TESTS])
    return levels(pair),np.stack([panel(m) for m in [None,1,3,0]])


def report(folder):
    loc,data=[np.stack(seq) for seq in zip(*(sample(folder,seed) for seed in SEEDS))]
    print('center, neutral, bias, base share/first, corrected share/first',loc.round(5))
    print('ordinary, margin one, margin three, balance',TESTS,FIX)
    for j,k in enumerate(TESTS):
        print(k,np.concatenate([data[:,i,j].mean(0) for i in [0,1,2,3]],1).round(5))
    raw,real,shift=[data[:,1,i,:,0] for i in range(3)]
    tests=[raw[:,2]-raw[:,1],raw[:,3]-raw[:,0],raw[:,3]-.8,real[:,3]-.99,
           shift[:,4]-shift[:,3],shift[:,4]-.6,raw[:,3]-raw[:,5],
           data[:,3,0,0,2]-data[:,3,0,3,2]]
    for j,y in enumerate(tests):
        print(j+1,ci(y,.05/len(tests),5),boot(y,alpha=.05/len(tests)).round(5))


if __name__=='__main__':
    report(sys.argv[1])
