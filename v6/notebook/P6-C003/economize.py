"""Ask only six questions. Compare a fully calibrated reader of the current choice vector."""
from schedules import np,Path,sys,torch,words,SEEDS,SPLIT,fit,F,ci,wilson
from how_many import best,batch,ROOT,DEN,pay,index


def decide(z,word,near):
    if len(word)==1:
        return word[0]/DEN
    h,m,low,high=word
    flag=z[:,h,index(h,m,near)]^bool(h)
    return np.where(flag,decide(z,high,near),decide(z,low,near))


def grid(z,cut,near):
    counts=[]
    ends=[]
    for h,t in enumerate(cut):
        bits=z[:,h,[index(h,m,near) for m in t]]
        counts.append((bits^bool(h)).sum(1))
        ends.append([0,*t,7])
    a,b=ends
    p=np.array([[pay((c,d,e,f))[1]/DEN for e,f in zip(b,b[1:])]
                for c,d in zip(a,a[1:])])
    return p[tuple(counts)]


def current(z,p):
    key=z[:,0].astype(np.int64)@(2**np.arange(16))
    return sum(np.abs(p[key==i]-np.median(p[key==i])).sum() for i in np.unique(key))/len(p)


def loss(z,p):
    err=lambda q:np.abs(p-q).mean()
    total=z.sum(2)
    full=err(1/(1+2.**((total[:,1]-total[:,0])/2)))
    u=[current(z,p),full]
    for near in [True,False]:
        for k in range(1,7):
            u.append(err(decide(z,best(ROOT,k)[1],near)))
        for k in [4,6,8,12]:
            u.append(err(grid(z,batch(k)[1:],near)))
    return np.asarray(u)


def run(folder,i):
    w=words([])
    b=((w==0).int()-(w==1).int()).sum(1).double()
    p=(1/(1+2.**(-b))).numpy()
    q=torch.cat([w,torch.full((len(w),1),F)],1)
    root=Path(folder)/'menus'
    root.mkdir(exist_ok=True)
    for seed in list(SEEDS)[i::6]:
        path=root/f'{seed}.npz'
        if path.exists():
            continue
        rows=[]
        for step,model in fit(seed,SPLIT):
            with torch.no_grad():
                z=np.stack([model.survey(model.receive(x)[:,-1]).numpy() for x in (w,q)],1)
            rows.append(loss(z,p))
        with np.load(Path(folder)/'full'/f'{seed}.npz') as a:
            assert np.allclose(a['table'][:,-1],np.stack(rows)[:,1],atol=1e-8)
        tmp=path.with_suffix('.tmp.npz')
        np.savez(tmp,rows=np.stack(rows))
        tmp.replace(path)
        print(seed,flush=True)


def report(folder):
    a=[]
    for s in SEEDS:
        with np.load(Path(folder)/'menus'/f'{s}.npz') as f:
            a.append(f['rows'])
    x=np.stack(a)
    np.set_printoptions(linewidth=130)
    print('current oracle, full, then near/far: adaptive 1-6, fixed 4/6/8/12')
    print(x.mean(0).round(6))
    t=x[:,-1]
    for k in [1,5,6,7,9,11,17]:
        print(k,'better than current',wilson(t[:,k]<t[:,0]),'range',t[:,k].min(),t[:,k].max())
    tests=[t[:,0]-t[:,7],t[:,9]-t[:,7],t[:,7]-t[:,1],t[:,7]-t[:,17],
           x[:,1,7]-t[:,7],t[:,0]-t[:,5]]
    for v in tests:
        print(ci(v,.05/6,6))


if __name__=='__main__':
    if len(sys.argv)>2:
        run(sys.argv[1],int(sys.argv[2]))
    else:
        report(sys.argv[1])
