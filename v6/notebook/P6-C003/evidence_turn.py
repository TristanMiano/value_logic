"""Extract a sign and scale, then ask a second question about an unknown regime."""
from lottery import (np,sys,torch,Path,paired,grid,allpairs,credit,testset,
                     CYCLE,SEEDS,get,ARMS,boot,ci)
from orientation import tilt
from clients import new
from isolate import parts

RANKS=['unadjusted','rotated','small','anchored','anchorsmall','second','derivative','answers','project']
SIZES=[1,4,16,64,256]
MEANS=[.1,.5]
RESULTS=['available','earned','posteriorMAE','buyregret','buyavailable']
LAGS=['raw','orbit','local','raw sign','orbit sign']


def previous(folder,mode,seed):
    net=new('float',seed).double()
    path=Path(folder)/'clients'/mode/f'{seed}.npz'
    with np.load(path,allow_pickle=False) as z:
        net.load_state_dict({k:torch.as_tensor(z['prior.'+k]) for k in net.state_dict()})
    return net.eval()


def activate(net,x):
    return net.represent(grid(x[:,0]))


def mixed(net,h,t,k,anchor=False):
    center=h.mean(1,keepdim=True)
    z=center+k*(t@h-center)
    y=net.gap(z)
    if anchor:
        y=y-paired(net,z[:,0],center[:,0])+paired(net,z[:,1],center[:,0])
    return y/(k*k)


def tensors(net,h):
    # Matrices of the actual pair comparisons and the mixed derivative.
    c,d,b,v=parts(net)
    m=h.mean(1)
    u=m@c.T+b
    p=u.sigmoid()
    q=v*p*(1-p)*(2+u*(1-2*p))
    h0=h-m[:,None]
    a=h0@((c+d)*.5).T
    z=h0@((c-d)*.5).T
    mixed=(a*q[:,None])@z.transpose(1,2)
    scale=(((a*a-z*z)*q[:,None]).sum((1,2)))/4
    return allpairs(net,h,h),mixed-mixed.transpose(1,2),scale


def component(m):
    return (m[:,0,1]+m[:,1,2]+m[:,2,0])/3


def evaluate(net,x,at_start=False):
    h=activate(net,x)
    block,dr,scale=tensors(net,h)
    g,r=component(block),component(dr)
    if at_start:
        return torch.stack([g,r],1).numpy()
    t=x[:,:,-3:]
    true=torch.einsum('ni,ij,nj->n',t[:,0],torch.as_tensor(CYCLE),t[:,1])
    def apply(k):
        return sum(mixed(net,h,t.roll(j,2),k) for j in range(3))/3
    relate=torch.einsum('ni,nij,nj->n',t[:,0],block,t[:,1])
    exact=torch.einsum('ni,nij,nj->n',t[:,0],dr,t[:,1])
    assert torch.allclose(exact,r*true/.4,atol=1e-10)
    unc=exact+scale*(t[:,0].square().sum(1)-t[:,1].square().sum(1))
    result=torch.stack([mixed(net,h,t,1),apply(1),apply(.125),mixed(net,h,t,1,True),
                        mixed(net,h,t,.125,True),unc,exact,relate,g*true/.4],1).numpy()
    truth=true.numpy()[:,None]
    hit=credit(result*truth)
    amount=np.stack([hit,np.abs(result-truth),np.abs(truth)*(1-hit)],2)
    return block.numpy(),g.numpy(),r.numpy(),amount


def streams(n,m):
    # draw orientation conditional on a uniformly chosen sign, then draw role names
    g=np.random.default_rng(7820+int(m*1000))
    p,t=tilt(m)
    sig=g.choice([-1,1],(n,1))
    order=sig*g.choice([1,0,-1],(n,max(SIZES)),p=p)
    i=g.integers(0,3,order.shape,dtype=np.int8)
    j=((i+order)%3).astype('int8')
    index=np.asarray(SIZES)-1
    total=order.cumsum(1)[:,index]
    prob=.5+.5*np.tanh(t*total)
    return i,j,total,prob,t


def transfer(m,row,block,g,r):
    i,j,total,true,t=row
    z=block[np.arange(len(g))[:,None],i,j]
    take=np.asarray(SIZES)-1
    implied=[(z/.4).cumsum(1)[:,take],total*(g[:,None]/.4),total*(r[:,None]/.4),
             np.sign(z).cumsum(1)[:,take],total*np.sign(g[:,None])]
    # Compare a side, and a new offer at an asymmetric charge,
    # conditioning expected earnings on the realized observations.
    gap=.40*m*(2*true-1)
    fee=.40*m*.6
    options=[]
    for a in implied:
        p=.5+.5*np.tanh(t*a)
        pay=gap*(credit(a)-.5)
        net=gap-fee
        decide=.40*m*(2*p-1)-fee
        wrong=np.maximum(0,net)-net*credit(decide)
        options.append(np.stack([np.abs(gap)/2,pay,np.abs(p-true),wrong,
                                 np.maximum(0,net)],2).mean(0))
    return np.stack(options)


@torch.no_grad()
def run(folder,idx):
    x=torch.as_tensor(testset(folder)[0])
    history=[streams(len(x),m) for m in MEANS]
    for mode in ARMS[idx::4]:
        dest=Path(folder)/'turn'/mode
        dest.mkdir(parents=True,exist_ok=True)
        for seed in SEEDS:
            path=dest/f'{seed}.npz'
            if path.exists():
                continue
            def batch(net,prior=False):
                a=[evaluate(net,x[i:i+1024],prior) for i in range(0,len(x),1024)]
                if prior:
                    return np.concatenate(a)
                return [np.concatenate(seq) for seq in zip(*a)]
            pre=batch(previous(folder,mode,seed),True)
            block,g,r,amount=batch(get(folder,mode,seed))
            # Screen orientation rather than rewarding tiny signs silently.
            signs=np.column_stack([pre,g,r])
            diagnostics=np.stack([signs.mean(0),credit(signs).mean(0),
                   (signs>.30).mean(0),np.abs(signs-.4).mean(0),signs.min(0)])
            uses=np.stack([transfer(m,row,block,g,r) for m,row in zip(MEANS,history)])
            assert all(np.isfinite(v).all() for v in (diagnostics,amount,uses))
            tmp=path.with_suffix('.tmp.npz')
            np.savez(tmp,s=diagnostics,q=amount.mean(0),u=uses)
            tmp.replace(path)
            print(mode,seed,flush=True)


@torch.no_grad()
def check():
    from clients import new
    g=np.random.default_rng(730)
    net=new('distinct',127).double()
    x=torch.tensor(g.normal(size=(16,2,18)))
    x[:,:,-3:]=torch.tensor(g.dirichlet(np.ones(3),(16,2)))
    h=activate(net,x)
    table,deriv,scale=tensors(net,h)
    t=x[:,:,-3:]
    approx=sum(mixed(net,h,t.roll(j,2),.0003) for j in range(3))/3
    z=torch.einsum('ni,nij,nj->n',t[:,0],deriv,t[:,1])
    bias=scale*(t[:,0].square().sum(1)-t[:,1].square().sum(1))
    assert torch.max(bias.abs())>1e-6
    assert torch.allclose(approx,z+bias,atol=1e-8)
    assert torch.allclose(mixed(net,h,t,.0003,True),z,atol=1e-8)
    pooled=sum(table.roll((i,i),(1,2)) for i in range(3))/3
    assert torch.allclose(pooled,component(table)[:,None,None]*torch.as_tensor(CYCLE)/.4)
    for m in MEANS:
        a=streams(100,m)
        z=transfer(m,a,np.broadcast_to(CYCLE,(100,3,3)),np.full(100,.4),np.full(100,.4))
        assert np.max(np.abs(z[:,:,0]-z[:,:,1]))<1e-10
        assert np.max(np.abs(z[:,:,2:4]))<1e-10
    print('Derivative, threefold projection, posterior and exact decision checks passed.')


if __name__=='__main__':
    if len(sys.argv)==1:
        check()
    else:
        run(sys.argv[1],int(sys.argv[2]))
