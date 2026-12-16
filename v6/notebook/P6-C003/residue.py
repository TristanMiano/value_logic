"""Two equally informative laws. How much does departure from exact payment reveal?"""
from evidence_turn import (np,torch,Path,sys,get,grid,SEEDS,testset,allpairs,
                           ci,boot,tilt,CYCLE)
from clients import Cases,LEARN,load,fields

LEVELS=np.array([.40,.20,.10,.05,.02,.01,.005,.001,.0001])
I,J=np.indices((3,3))
A=np.array([0,1,-1])[(J-I)%3]
B=np.array([0,1,-1])[(J+I)%3]


def materials(folder):
    data=Cases(load(folder),LEARN)
    a,_=fields(data,data.sample(np.random.default_rng(83054),24576))
    b=testset(folder)[0]
    return [torch.as_tensor(t[:,0,:15],dtype=torch.double) for t in [a,b]]


@torch.no_grad()
def archive(net,x):
    h=net.represent(grid(x))
    z=allpairs(net,h,h)
    assert torch.allclose(z,-z.transpose(1,2),atol=1e-12)
    return h.numpy(),z.numpy()


def capture(fit,test,unit):
    def levels(z):
        return np.rint(np.abs(z[:,[0,2],[1,0]])/unit).astype('int64')
    u,v=levels(fit),levels(test)
    n=1+max(u.max(),v.max())
    def mass(a):
        return (np.bincount(a[:,0],minlength=n)-np.bincount(a[:,1],minlength=n))/len(a)
    mu,mv=mass(u),mass(v)
    local=(v[:,0]!=v[:,1]).mean()
    lookup=np.sign(mu)@mv/2
    pool=np.abs(mv).sum()/2
    mse=((test-CYCLE)**2).mean()
    allocated=np.mean(((test-CYCLE)**2).mean((1,2))>=unit**2/18-1e-14)
    assert lookup<=pool+1e-9 and pool<=local+1e-9 and local<=allocated+1e-9
    return np.r_[local*2/3,pool*2/3,lookup*2/3,mse,min(1,18*mse/unit**2)*2/3]


def check():
    g=np.random.default_rng(918)
    assert np.array_equal(CYCLE,.4*A)
    assert len(set(zip(A.ravel(),B.ravel())))==9
    for m in [.1,.5,.9]:
        pq,lam=tilt(m)
        w=np.exp(B*lam)
        w=w/w.sum()
        assert np.allclose(w.sum(0),1/3) and np.allclose(w.sum(1),1/3)
        assert np.allclose([w[A==v].sum() for v in [1,0,-1]],1/3)
        for d in LEVELS:
            t=g.normal(0,d,size=(50,3,3))
            u=CYCLE+t-t.transpose(0,2,1)
            p=capture(u,u,d)
            # Explicit likelihoods for the absolute and signed reports.
            x=np.rint(u/d).astype('int64')
            y=x-x.min()
            bank=np.zeros((len(y),1+y.max()))
            for i,j in zip(I.ravel(),J.ravel()):
                bank[np.arange(len(y)),y[:,i,j]]+=w[i,j]-w[(-i)%3,(-j)%3]
            assert np.isclose(np.abs(bank).sum(1).mean()/(2*m),p[0])
            assert np.isclose(np.abs(bank.mean(0)).sum()/(2*m),p[1])
            assert np.isclose(p[1],p[2])
            # Limit approaching the tight price of a disclosure.
            tight=CYCLE.copy()
            tight[0,1]+=.50000001*d
            tight[1,0]=-tight[0,1]
            probe=capture(tight[None],tight[None],d)
            assert np.isclose(probe[0],2/3) and np.isclose(probe[3],d*d/18)
    print('Independent contrasts, price bound, signed likelihoods and endpoint checks passed.')


def run(folder):
    two=materials(folder)
    results=[]
    dest=Path(folder)/'residue'
    dest.mkdir(parents=True,exist_ok=True)
    for seed in SEEDS:
        f=dest/f'{seed}.npz'
        if not f.exists():
            net=get(folder,'dual',seed)
            (h,x),(k,y)=[archive(net,block) for block in two]
            r=np.stack([capture(x,y,d) for d in LEVELS])
            tmp=f.with_suffix('.tmp.npz')
            np.savez(tmp,r=r,train=x,test=y,old=h,held=k)
            tmp.replace(f)
            print(seed,flush=True)
        with np.load(f,allow_pickle=False) as a:
            results.append(a['r'])
    a=np.stack(results)
    print('unit, known, pool, independent, mse, upper')
    print(np.c_[LEVELS,a.mean(0)].round(6))
    for col in range(3):
        print('range',col,a[:,:,col].min(0).round(4),a[:,:,col].max(0).round(4))
    b=a[:,5]
    tests=[b[:,0]-.50,b[:,0]-b[:,2],b[:,2]-.10,
           b[:,0]-a[:,0,0],b[:,2]-a[:,-1,2]]
    for n,w in enumerate(tests):
        print(n+1,ci(w,.01,5),boot(w,alpha=.01).round(5))


if __name__=='__main__':
    if len(sys.argv)==1:
        check()
    else:
        run(sys.argv[1])
