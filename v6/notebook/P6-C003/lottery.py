"""Can a learned comparator price a new lottery over the roles it used to know?"""
from clients import CYCLE,SEEDS,Path,sys,np,torch,new,test_rows,load,boot,ci
from premium import TRADES

ARMS=['dual','single','facts','line','none','start','rot','erase']
METERS=['hit','error','bias','regret','available','peer_loss','couple','half','quarter']
CHANNEL=['mixture','mean','enumerate']


def get(folder,mode,seed):
    net=new('float',seed).double()
    with np.load(Path(folder)/'clients'/mode/f'{seed}.npz',allow_pickle=False) as r:
        net.load_state_dict({k:torch.as_tensor(r[k]).double() for k in net.state_dict()})
    return net.eval()


def testset(folder):
    a,y=test_rows(load(folder))
    # First eight of the previously sampled disputes per eligible image.
    a=a[::4].astype('float64')
    y=y[::4]
    g=np.random.default_rng(190131)
    lottery=g.dirichlet(np.ones(3),(len(a),2))
    return np.concatenate([a,lottery],2),y


def integrate(code,arr):
    return torch.einsum('ni,nij,nj->n',code[:,0],arr,code[:,1])


def grid(inputs):
    b=len(inputs)
    return torch.cat([inputs[:,None,:15].expand(b,3,15),
                      torch.eye(3,dtype=torch.double).expand(b,3,3)],-1)


def paired(net,h,j):
    return net.gap(torch.stack([h,j],1))


def allpairs(net,h,j):
    return torch.stack([paired(net,h[:,i],j[:,k]) for i in range(3) for k in range(3)],1).reshape(-1,3,3)


def predict(net,x):
    a,b=x.unbind(1)
    t=x[:,:,-3:]
    y,z=net.represent(grid(a)),net.represent(grid(b))
    # Same report, different offers. The current labels cancel.
    h=torch.einsum('ni,nid->nd',t[:,0],y)
    j=torch.einsum('ni,nid->nd',t[:,1],y)
    k=torch.einsum('ni,nid->nd',t[:,1],z)
    v=net.represent(a)
    mix=net.represent(torch.cat([a[:,:15],t[:,1]],1))
    out=net.represent(b)
    yy=allpairs(net,y,y)
    yz=allpairs(net,y,z)
    same=torch.stack([paired(net,v,mix),paired(net,h,j),integrate(t,yy)],1)
    diff=torch.stack([paired(net,v,out),paired(net,h,k),integrate(t,yz)],1)
    # Uniform marginals. A common source draws one of the three wins
    # uniformly. Opposite branch transposes this distribution.
    rotation=(yy[:,0,1]+yy[:,1,2]+yy[:,2,0])/3
    # Independent reliability of A and B: roles mixed half-way with uniform.
    def dilute(k):
        return (torch.eye(3,dtype=torch.double)-1/3)*k+1/3
    def diluted(k):
        c=dilute(k)
        f=net.represent(torch.cat([a[:,None,:15].expand(-1,3,-1),
                                  c[None].expand(len(a),3,-1)],2))
        g=c@y
        def circ(h):
            return sum(paired(net,h[:,i],h[:,(i+1)%3]) for i in range(3))/3
        return torch.stack([circ(f),circ(g),rotation*k*k],1)
    return same,diff,rotation,diluted(.5),diluted(.25)


def credit(x):
    return (x>0).astype(float)+.5*(x==0)


@torch.no_grad()
def evaluate(net,test):
    x,y=test
    predicted=[predict(net,torch.as_tensor(x[start:start+1024])) for start in range(0,len(x),1024)]
    same,diff,rot,half,quarter=[torch.cat(z).numpy() for z in zip(*predicted)]
    t=x[:,:,-3:]
    truth=np.einsum('ni,ij,nj->n',t[:,0],CYCLE,t[:,1])[:,None]
    right=credit(same*truth)
    key=y[:,None]+truth
    reg=np.abs(key)*(1-credit(diff*key))
    # Randomization between opposite correlations defeats any marginal-only reader.
    val=np.ones_like(same)*.5
    val[:,2]=credit(rot)
    allrows=np.stack([right,abs(same-truth),same-truth,abs(truth)*(1-right),
                      abs(truth)*np.ones_like(same)/2,reg,val,half,quarter],2)
    return allrows.reshape(-1,8,len(CHANNEL),len(METERS)).mean(1)


def run(folder,m):
    test=testset(folder)
    for arm in ARMS[m::4]:
        p=Path(folder)/'lottery'/arm
        p.mkdir(exist_ok=True,parents=True)
        for seed in SEEDS:
            f=p/f'{seed}.npz'
            if f.exists():
                continue
            s=evaluate(get(folder,arm,seed),test)
            assert np.isfinite(s).all()
            tmp=f.with_suffix('.part.npz')
            np.savez(tmp,s=s)
            tmp.replace(f)
            print(arm,seed,flush=True)


def check():
    g=np.random.default_rng(1234)
    x=g.dirichlet([1,1,1],(60,2))
    for p,q in x:
        win=p@CYCLE@q
        direct=sum(p[i]*q[j]*CYCLE[i,j] for i,j in TRADES)
        assert np.isclose(win,direct)
        assert np.isclose((.5*p+1/6)@CYCLE@(.5*q+1/6),win/4)
    h=torch.tensor(g.normal(size=(60,2,18)))
    h[:,:,-3:]=torch.as_tensor(x)
    net=new('float',9127).double()
    z=predict(net,h)[0]
    u=h.clone()
    u[:,1,:15]=h[:,0,:15]
    assert torch.allclose(z,predict(net,u)[1])
    col=torch.eye(3,dtype=h.dtype)[torch.tensor(TRADES[np.arange(60)%6])]
    h[:,:,-3:]=col
    for a in predict(net,h)[:2]:
        assert torch.allclose(a,a[:,:1].expand_as(a),atol=1e-10)
    print("Continuous lottery, pure endpoints, common claim and attenuation formulas pass.")


if __name__=='__main__':
    if len(sys.argv)==1:
        check()
    else:
        run(sys.argv[1],int(sys.argv[2]))
