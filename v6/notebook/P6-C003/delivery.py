"""Same information and settlements, different times of delivery and pricing pressure."""
from referral import (torch,np,sys,Path,SEEDS,TESTS,inputs,uniform,draw,copy,Add,
                      M,T,P,cue,nn,ci,boot)
from successor import half,prepare

ARMS=['short','dispatch','price','long','group','agree','state','sum']
DEPTHS=[16,24,32,48,64]
ORDER=['raw','first','last']
MEAS=['side','buy','miss','dollars','flip','value','correctboth']
UPDATES=1600
N=1024
BATCH=96


def delivery(z,sign):
    return (z*sign).sort(dim=1).values*sign


def teach(source,f,seed,arm):
    torch.manual_seed(seed+81926)
    mode=arm in ('short','dispatch','price')
    horizons=[1,2,4,8,12,16]+([] if mode else [24,32])
    g=np.random.default_rng(137287+seed)
    h=np.random.default_rng(89310+seed)
    u=np.random.default_rng(123612+seed)
    d=np.random.default_rng(80217+seed)
    model=copy.deepcopy(source).requires_grad_(True) if arm!='sum' else Add()
    opt=torch.optim.AdamW(model.parameters(),lr=.003)
    for t in range(UPDATES):
        n=h.choice(horizons)
        row,i,j,o,y=(uniform(u,BATCH,n,f) if t%2 else draw(g,BATCH,n,f.n,False))
        z=f.z[row,i,j]
        if arm in ('short','long','sum'):
            loss=(model(z)[:,-1]-y).square().mean()
        else:
            if t%2:
                sign=torch.tensor(d.choice([-1.,1.],(BATCH,1)),dtype=torch.float32)
                v=delivery(z,sign)
                # The second view receives the identical observations, sorted.
                a=torch.cat([z,v],0)
            else:
                a=torch.cat([z,z],0)
            memory=model.unit(a[...,None])[0][:,-1]
            estimate=model.price(memory)[:,0]
            x,l=estimate.chunk(2)
            loss=.5*((x-y).square().mean()+(l-y).square().mean())
            # Both views of the same label in every non-baseline treatment.
            if arm in ('price','agree'):
                loss=loss+(x-l).square().mean()
            if arm=='state':
                b,c=memory.chunk(2)
                loss=loss+(b-c).square().mean()
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()
    return model.eval()


def orders(g,n,a,f):
    s=g.choice([-1,1],(N,1))
    # Three ties for margins one or three. Four for exact balance.
    z=3 if a else 4
    u=(n-z+a)//2
    x=np.r_[np.ones(u),-np.ones(n-z-u),np.zeros(z)].astype(int)
    v=s*g.permuted(np.tile(x,(N,1)),axis=1)
    i=g.integers(0,3,v.shape)
    row=g.integers(0,f.n,v.shape)
    pack=prepare(i,v,row,np.zeros(N),False)
    assert np.all(abs(v.sum(1))==a)
    # Adverse: majority, minority, all neutral. Favorable: exact reverse.
    names=np.where(v==0,2,np.where(v*s>0,0,1))
    no=np.argsort(names,axis=1,kind='stable')
    return pack,torch.tensor(no)


def values(out,y):
    # Normalized gain, purchase capture, posterior and dollar errors,
    # decision flips, exact savings for uniformly distributed fees.
    p=y*M*.4
    z=out*.4
    side=p.abs().mean()/2
    price=.6*M*.4
    buy=(p-price).relu().mean()
    net=(p*(half(z)-.5)).mean()
    b=((p-price)*half(z-price)).mean()
    return torch.stack([net/side if side>0 else side,b/buy if buy>0 else buy,
                        ((out/M).clamp(-1,1)-y).abs().mean()/2,(p-z).abs().mean()])


def tally(model,x,y):
    n=x.size(0)
    t=torch.cat([x,x.flip(1)])
    forecast=torch.cat([model(a)[:,-1] for a in t.split(256)])
    left,right=forecast.chunk(2)
    prob=values(left,y)
    a,b=[(v*.4).clamp(-.2,.2) for v in (left,right)]
    flip=((a>.12)!=(b>.12)).float().mean()
    saved=((a-b)**2).mean()/3.2
    both=((a*y>0)&(b*y>0)).float().mean()
    return torch.cat([prob,torch.stack([flip,saved,both])]).numpy()

@torch.no_grad()
def assess_all(model,b,net,adapter,seed):
    g=np.random.default_rng(185216+seed)
    def panel(n):
        row,i,j,h,y=draw(g,N,n,b.n,False)
        outcome=torch.tanh(T*h.sum(1))
        ordinary=tally(model,b.z[row,i,j],outcome)
        record=[]
        for a in [1,3,0]:
            pack,ix=orders(g,n,a,b)
            row,i,j,h,_=pack
            sign=torch.tanh(T*h.sum(1))
            what=[]
            for mode in TESTS[:(3 if a==1 and n==32 else 1)]:
                altered=row,i,(h.long()-i)%3,h,None
                value=cue(b,pack if mode=='old' else altered,mode,adapter,net)
                x=torch.gather(value,1,ix)
                what.append(np.stack([tally(model,v,sign) for v in [value,x,x.flip(1)]]))
            while len(what)<len(TESTS):
                what.append(np.zeros_like(what[0]))
            record.append(np.stack(what))
        return ordinary,np.stack(record)
    return [np.stack(t) for t in zip(*(panel(n) for n in DEPTHS))]


def run(folder,worker):
    where=Path(folder)/'orders'
    where.mkdir(exist_ok=True,parents=True)
    for i,seed in enumerate(SEEDS):
        net,source,ad,f,b=inputs(folder,seed)
        for j,arm in enumerate(ARMS):
            if (i+len(SEEDS)*j)%6!=worker:
                continue
            path=where/f'{arm}.{seed}.npz'
            if path.exists():
                continue
            model=teach(source,f,seed,arm)
            w,z=assess_all(model,b,net,ad,seed)
            assert np.isfinite(z).all() and np.isfinite(w).all()
            tmp=path.with_suffix('.tmp.npz')
            np.savez(tmp,ordinary=w,stress=z,**{k:t.numpy() for k,t in model.state_dict().items()})
            tmp.replace(path)
            print(arm,seed,flush=True)


def check():
    from referral import File,Two
    from residue import CYCLE
    f=File(np.zeros((9,3,24)),np.tile(CYCLE,(9,1,1)))
    g=np.random.default_rng(19277)
    for n in DEPTHS:
        for a in [0,1,3]:
            (r,i,j,h,y),ix=orders(g,n,a,f)
            z=f.z[r,i,j]
            s=2*(torch.rand(len(z),1)>.5).float()-1
            v=delivery(z,s)
            assert torch.equal(z.sort(1).values,v.sort(1).values)
            assert torch.equal(h,z) and torch.equal(v.sum(1),h.sum(1))
            x=z.gather(1,ix)
            assert torch.equal(x.sum(1),h.sum(1))
            assert (x[:,-3:]==0).all()
            if a:
                assert (x[:,0]*x.sum(1)>0).all()
                assert (x[:,-4]*x.sum(1)<0).all()
    t=Two()
    t.slope.data.fill_(T)
    t.scale.data.fill_(M)
    # Supply an exact reflected first ticket for the change arm using a test double.
    class Perfect:
        def gap(self,q):
            i,j=q.argmax(-1).T
            return torch.as_tensor(CYCLE,dtype=torch.float32)[(-i)%3,j]
    f.h=torch.eye(24)[:3].repeat(9,1,1)
    a,b=assess_all(t,f,Perfect(),torch.zeros_like,211)
    assert np.allclose(a[:,0:2],1,atol=1e-5)
    assert np.allclose(b[:,:2,0,:,:2],1,atol=1e-5)
    assert np.allclose(b[:,:2,0,:,2:6],0,atol=1e-5)
    print('Same observations, targeted margins, report ordering and decision checks passed.')


if __name__=='__main__':
    if len(sys.argv)==1:
        check()
    else:
        run(sys.argv[1],int(sys.argv[2]))
