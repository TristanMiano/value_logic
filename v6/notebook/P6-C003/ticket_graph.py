"""Weighted ticket comparisons. What happens well away from a single altered offer?"""
from premium import Cases,LEARN,load,torch,nn,np,Path,fresh,sys
from stall import test_rows,fields
from estimates import ci,boot

STEPS=[0,200,600,1600]
SEEDS=range(82400,82416)
PARAM=[(3,q,1) for q in [.05,.15,.20,.25,.50,.80]]+[(7,1/7,-1),(7,1/7,1)]


def program(k,q,orient):
    main=np.arange(k)
    edge=np.stack([main,(main+1)%k],1)
    prob=np.full(k,(1-q)/(k-1))
    prob[-1]=q
    price=np.full(k,.60/(k-1))
    price[-1]=orient*.60
    return edge,prob,price


def solve(k,edges,prob,price):
    B=np.eye(k)[edges[:,0]]-np.eye(k)[edges[:,1]]
    w=B.T*prob[None]
    v=np.linalg.pinv(w@B)@w
    return v@price,B@v@price,B@v


def inputs(batch,prg,g,k):
    edge,prob,price=prg
    x,y=batch
    j=np.searchsorted(prob.cumsum(),g.uniform(size=len(y)))
    flip=g.integers(2,size=len(y)).astype(bool)
    codes=edge[j].copy()
    codes[flip]=codes[flip,::-1]
    return np.concatenate([x,np.eye(k,dtype='float32')[codes]],2),y+(1-2*flip)*price[j]


@torch.no_grad()
def read(net,test,k,prg):
    edge,prob,price=prg
    x,y=test
    a=np.repeat(x[:,:,None,:],k,axis=2)
    z=np.broadcast_to(np.eye(k,dtype='float32'),(len(x),2,k,k))
    h=net.represent(torch.as_tensor(np.concatenate([a,z],3)))
    p=net.price(h).squeeze(-1).double().numpy()
    shift=p.mean(1)
    i,j=edge.T
    path=shift[:,i]-shift[:,j]
    d=p[:,0,i]-p[:,1,j]
    e=p[:,0,j]-p[:,1,i]
    risk=((d-y[:,None]-price)**2+(e-y[:,None]+price)**2)*.5
    unseen=shift[:,2]-shift[:,5] if k==7 else shift[:,0]-shift[:,1]
    return np.column_stack([path,path[:,:-1].mean(1),unseen,risk@prob])


def experiment(train,test,par,seed):
    g=np.random.default_rng(seed+71682)
    k=par[0]
    schedule=program(*par)
    net=fresh(seed,'worth')
    net.hidden[0]=nn.Linear(15+k,24)
    opt=torch.optim.AdamW(net.parameters(),lr=.0025,weight_decay=.02)
    series=[]
    a,b=test
    for step in range(STEPS[-1]+1):
        if step in STEPS:
            series.append(read(net,(a[:1024],b[:1024]),k,schedule).mean(0))
        if step==STEPS[-1]:
            break
        x,y=inputs(fields(train,train.sample(g,128)),schedule,g,k)
        ghat=net.gap(net.represent(torch.as_tensor(x)))
        loss=(ghat-torch.as_tensor(y,dtype=ghat.dtype)).square().mean()
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()
    final=np.concatenate([read(net,(a[i:i+4096],b[i:i+4096]),k,schedule)
                          for i in range(0,len(a),4096)])
    return np.stack(series),final.reshape(-1,32,k+3).mean(1)


def run(folder,idx):
    raw=load(folder)
    data=Cases(raw,LEARN)
    held=test_rows(raw)
    for j in range(idx,len(PARAM),4):
        d=Path(folder)/'graph'/str(j)
        d.mkdir(exist_ok=True,parents=True)
        for seed in SEEDS:
            path=d/f'{seed}.npz'
            if path.exists():
                continue
            series,x=experiment(data,held,PARAM[j],seed)
            assert np.isfinite(x).all()
            temp=path.with_suffix('.part.npz')
            np.savez(temp,series=series,x=x)
            temp.replace(path)
            print(j,seed,flush=True)


def check():
    for par in PARAM:
        k,q,ori=par
        e,w,t=program(*par)
        v,x,h=solve(k,e,w,t)
        assert np.isclose(w.sum(),1) and np.allclose(w[:,None]*h,h.T*w)
        assert np.allclose(h@h,h)
        if k==3:
            assert np.isclose(x[0],.30*(1-5*q)/(1+3*q))
            assert np.isclose(((t-x)**2)@w,16*.30**2*q*(1-q)/(1+3*q))
        if k==7:
            assert np.isclose(x[0],.10 if ori==-1 else -.50/7)
            assert np.isclose(v[2]-v[5],3*x[0])
    rng=np.random.default_rng(41)
    for n in range(3,14):
        e=np.array([(i,j) for i in range(n) for j in range(i+1,n)
                     if j==i+1 or rng.random()<.25])
        prob=rng.uniform(.01,1,len(e))
        prob/=prob.sum()
        t=rng.normal(size=len(e))
        v,x,h=solve(n,e,prob,t)
        for j in range(len(e)):
            edit=t.copy()
            edit[j]+=1
            y=solve(n,e,prob,edit)[1]-x
            f=h[j,j]
            assert np.allclose(y,h[:,j])
            y[j]=0
            assert np.isclose((y*y)@prob,prob[j]*f*(1-f))
    print('Exposure threshold, seven roles and weighted spillovers checked.')


if __name__=='__main__':
    if len(sys.argv)==1:
        check()
    else:
        run(sys.argv[1],int(sys.argv[2]))
