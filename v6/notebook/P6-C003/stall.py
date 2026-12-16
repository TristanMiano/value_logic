"""Why can a relational judgment lag? Match the multiset across every six updates."""
from premium import TRADES,TERMS,premium,more_labels,Cases,LEARN,load,torch,np,Path,fresh,sys
from referee import RESERVE
from estimates import ci,boot,wilson

ARMS=['ideal','float','double','serial','warm','distinct','speck','early']
RUNS=range(81650,81666)
COUNT=120
BLOCK=COUNT//6
TICKS=sorted(set([0,1,6,12,30]+list(range(60,2401,60))))
CYCLE=np.array([[0.,.4,-.4],[-.4,0.,.4],[.4,-.4,0.]])
TERMS=premium('cycle')
WARM=120


def chunk(data,g):
    pairs=data.sample(g,COUNT)
    x,c,p,y,r=data.take(pairs)
    # A Latin assignment of six codes to each pair, 20 per code per update.
    start=g.permutation(np.arange(COUNT)%6)
    perm=g.permutation(6)
    return x,y[:,0]-y[:,1],start,perm


def indices(batch,position,serial=False):
    x,y,start,perm=batch
    if serial:
        sub=np.arange(COUNT)
        cod=perm[(position+start)%6]
    else:
        sub=position*BLOCK+np.arange(COUNT)//6
        cod=np.arange(COUNT)%6
    return sub,cod


def one(batch,position,serial=False,bonus=False):
    x,y,_,_=batch
    sub,codes=indices(batch,position,serial)
    ids=TRADES[codes]
    a=(TERMS if bonus else CYCLE)[tuple(ids.T)]
    return more_labels(x[sub],ids),y[sub]+a


def new(arm,seed):
    net=fresh(seed,'pair')
    if arm=='double':
        net.double()
    if arm!='distinct':
        with torch.no_grad():
            z=net.hidden[0].weight[:,-3:]
            m=z.mean(1,keepdim=True)
            diff=z-m
            z.copy_(m.expand_as(z))
            if arm=='speck':
                z.add_(diff*.0001)
    return net


def opt_step(net,arm,opt,inputs,target):
    dtype=net.hidden[0].weight.dtype
    x=torch.tensor(inputs,dtype=dtype)
    y=torch.tensor(target,dtype=dtype)
    z=net.gap(net.represent(x))
    loss=(z-y).square().mean()
    opt.zero_grad(set_to_none=True)
    loss.backward()
    g=net.hidden[0].weight.grad[:,-3:]
    spread=torch.max(g.max(1).values-g.min(1).values)
    if arm=='ideal':
        # Enforce the analytic equality at an exactly symmetric state.
        assert torch.equal(net.hidden[0].weight[:,-1],net.hidden[0].weight[:,-3])
        assert torch.equal(net.hidden[0].weight[:,-1],net.hidden[0].weight[:,-2])
        g.copy_(g.mean(1,keepdim=True).expand_as(g).clone())
    opt.step()
    return float(spread)


@torch.no_grad()
def evaluate(net,test):
    data,y=test
    # 6 evaluations of the identical records under every ticket order.
    dtype=net.hidden[0].weight.dtype
    h=torch.as_tensor(data,dtype=dtype)
    n=len(h)
    labels=torch.eye(3,dtype=dtype)[TRADES]
    x=torch.cat([h[:,None].expand(n,6,-1,-1),labels[None].expand(n,-1,-1,-1)],-1)
    z=net.gap(net.represent(x.reshape(-1,2,18))).reshape(n,6).double().numpy()
    advantage=(z[:,:3]-z[:,3:])*.5
    truth=y[:,None]+CYCLE[tuple(TRADES.T)]
    regret=np.abs(truth)*np.abs((z>0)+.5*(z==0)-(truth>0))
    return np.stack([advantage.mean(1),advantage[:,:2].mean(1),((truth-z)**2).mean(1),
                     regret.mean(1),(z.mean(1)-y)**2],1)


def fields(data,p):
    x,c,post,y,r=data.take(p)
    return x,y[:,0]-y[:,1]


def test_rows(source):
    # Fixed stratified Monte Carlo, all eligible images, 32 pairs per image.
    pool=Cases(source,RESERVE)
    who=pool.eligible.repeat(32)
    k=pool.groups.cumsum()[who]-np.random.default_rng(13568).integers(1,pool.groups[who]+1)
    assert np.array_equal(who,pool.q[k,0])
    return fields(pool,pool.q[k])


def train(data,arm,seed):
    g=np.random.default_rng(330093+seed)
    test=fields(data,data.sample(np.random.default_rng(4920),256))
    net=new(arm,seed)
    opt=torch.optim.AdamW(net.parameters(),lr=.0025,weight_decay=.02)
    series=[]
    spread=0.
    for step in range(TICKS[-1]+1):
        if step in TICKS:
            t=evaluate(net,test)
            v=net.hidden[0].weight.detach()[:,-3:]
            distance=float(torch.max(v.max(1).values-v.min(1).values))
            series.append([*t.mean(0),distance,spread])
            spread=0.
        if step==TICKS[-1]:
            break
        if step%6==0:
            batch=chunk(data,g)
        serial=arm=='serial' or (arm=='early' and step<WARM)
        x,y=one(batch,step%6,serial,arm=='warm' and step<WARM)
        spread=max(spread,opt_step(net,arm,opt,x,y))
    return net.eval(),np.array(series)


def run(folder,part):
    raw=load(folder)
    data=Cases(raw,LEARN)
    x,y=test_rows(raw)
    for arm in ARMS[part::4]:
        dest=Path(folder)/'stall'/arm
        dest.mkdir(exist_ok=True,parents=True)
        for seed in RUNS:
            path=dest/f'{seed}.npz'
            if path.exists():
                continue
            net,d=train(data,arm,seed)
            f=np.concatenate([evaluate(net,(x[i:i+4096],y[i:i+4096])) for i in range(0,len(x),4096)])
            assert np.isfinite(f).all() and np.isfinite(d).all()
            tmp=path.with_suffix('.part.npz')
            np.savez(tmp,d=d,f=f.reshape(-1,32,5).mean(1),
                     **{k:v.numpy() for k,v in net.state_dict().items()})
            tmp.replace(path)
            print(arm,seed,flush=True)


def check(folder):
    raw=load(folder)
    data=Cases(raw,LEARN)
    g=np.random.default_rng(10)
    for i in range(10):
        batch=chunk(data,g)
        for serial in [True,False]:
            marks=[]
            for j in range(6):
                position,ticket=indices(batch,j,serial)
                assert (np.bincount(ticket)==BLOCK).all()
                marks.extend(zip(position,ticket))
            assert len(set(marks))==COUNT*6
    net=new('ideal',9101)
    opt=torch.optim.AdamW(net.parameters(),lr=.0025,weight_decay=.02)
    for j in range(6):
        diff=opt_step(net,'ideal',opt,*one(batch,j))
        assert diff<1e-6
    x,y,_,_=batch
    zero=evaluate(net,(x,y))
    assert np.max(np.abs(zero[:,0]))<1e-7
    assert np.allclose(zero[:,2],zero[:,4]+.16)
    assert np.array_equal(CYCLE, -CYCLE.T)
    assert np.allclose((TERMS-CYCLE).mean(1),[-.1,0,.1])
    assert np.allclose(rates(TERMS-CYCLE),0.)
    print('Matched 720 observations, marginal balance, gradients and ticket decomposition passed.')


def rates(M):
    v=M.mean(1)
    return M-v[:,None]+v[None,:]


if __name__=='__main__':
    if len(sys.argv)<3:
        check(sys.argv[1])
    else:
        run(sys.argv[1],int(sys.argv[2]))
