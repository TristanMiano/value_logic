"""Which individual case goes to a more order-stable colleague?"""
from vet import torch,np,SEEDS,Path,sys,judges,file,inputs,infer,ci,boot
from successor import T,M,half

SIZES=[20,36,52]
TYPES=['natural','broad']
RULES=['initial','stable','route','mean','disagree','raw','ternary','ideal']
N=4096
P=.12


def charge(q,s):
    flip=(q>P)!=(s>P)
    return flip


def performance(f,g,a,x,v):
    # Evaluate both delivery orders of the very same reports.
    z=charge(f,g)
    q=(f+g)*.5
    votes=x.round().clamp(-1,1)
    h=.4*M*torch.tanh(T*x.sum(1))
    d=.4*M*torch.tanh(T*votes.sum(1))
    profit=v-P
    def net(m):
        return (profit*(m>P)).mean()
    original=.5*(net(f)+net(g))
    stable=net(a)
    route=net(torch.where(z,a,f))
    r=(profit*((a>P).float()-.5)*z).mean()
    cap=(profit.abs()*z*.5).mean()
    lag=(profit*((f>P).float()-(a>P).float())*(~z)).mean()
    assert abs(route-original-r)<1e-6 and abs(route-stable-lag)<1e-6
    assert r<=cap+1e-6
    return torch.stack([original,stable,route,net(q),z.float().mean(),net(h),net(d),
                        net(v),r,cap,lag]).numpy()


@torch.no_grad()
def run(folder,idx):
    dest=Path(folder)/'route'
    dest.mkdir(exist_ok=True,parents=True)
    for seed in list(SEEDS)[idx::4]:
        path=dest/f'{seed}.npz'
        if path.exists():
            continue
        population=file(folder,seed)
        models=judges(folder,seed)
        first,stable=models[6],models[7]
        def task(t,n):
            x,_,v=inputs(population,1305127+seed+n*16+int(t=='broad')*1300,t,n,N,True)
            a=infer(stable,x)
            # The invariant specialist pools the incoming file once.
            return performance(infer(first,x),infer(first,x.flip(1)),a,x,v)
        data=np.stack([[task(t,n) for n in SIZES] for t in TYPES])
        assert np.isfinite(data).all()
        tmp=path.with_suffix('.tmp.npz')
        np.savez(tmp,data=data)
        tmp.replace(path)
        print(seed,flush=True)


def report(folder):
    w=[]
    for seed in SEEDS:
        with np.load(Path(folder)/'route'/f'{seed}.npz',allow_pickle=False) as a:
            w.append(a['data'])
    d=np.stack(w)
    print(TYPES,SIZES,RULES,'over initial,cap,over stable')
    print(d.mean(0).round(6))
    d=d.mean(2)
    a,b=d.transpose(1,0,2)
    print('means',d.mean(0).round(7),'cost ceilings',(d[:,:,8].mean(0)/(1+d[:,:,4].mean(0))))
    m=(a+b)*.5
    tests=[b[:,8],a[:,8],a[:,10],b[:,10],m[:,8],m[:,10],
           m[:,2]-m[:,3],m[:,2]-m[:,6],m[:,6]-m[:,5],m[:,8]-.5*m[:,9]]
    for j,y in enumerate(tests):
        print(j+1,ci(y,.05/len(tests),6),boot(y,alpha=.05/len(tests)).round(6))


def check():
    g=torch.Generator().manual_seed(820)
    for _ in range(25):
        f,h,a,v=.4*torch.rand((4,256),generator=g)-.2
        x=torch.zeros(256,8)
        performance(f,h,a,x,v)
        assert np.allclose(performance(f,h,a,x,v),performance(h,f,a,x,v))


if __name__=='__main__':
    if len(sys.argv)==1:
        check()
    elif len(sys.argv)==2:
        report(sys.argv[1])
    else:
        run(sys.argv[1],int(sys.argv[2]))
