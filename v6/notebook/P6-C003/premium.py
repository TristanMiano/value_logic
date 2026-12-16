"""Swap the benefit of one ticket pairing. Do unchanged cases keep their values?"""
from referee import Cases,LEARN,load,torch,nn,Judge,np,Path,SEEDS,sys,feed
from itertools import permutations

BETA=.30
TRADES=np.array(list(zip([0,1,2,1,2,0],[1,2,0,0,1,2])))
TERMS=['plain','order','cycle']
MENU=[(net,t) for net in ['worth','pair'] for t in TERMS]+[('predict','plain')]
TIMES=[0,100,400,1200,2600]


def premium(kind):
    table=np.zeros((3,3))
    if kind!='plain':
        table[0,1]=table[1,2]=BETA
        table[2,0]=(-2 if kind=='order' else 2)*BETA
    return table-table.T


def rates(kind):
    M=premium(kind)
    potential=M.mean(1)
    gap=potential[:,None]-potential[None]
    return potential,gap,M-gap


def fresh(seed,net):
    torch.manual_seed(seed+361)
    f=Judge(net)
    f.hidden[0]=nn.Linear(18,24)
    return f


def more_labels(x,ids):
    return np.concatenate([x,np.eye(3,dtype='float32')[ids]],axis=-1)


def training(data,seed,net,kind):
    f=fresh(seed,net)
    g=np.random.default_rng(32872+seed)
    mat=premium(kind)
    opt=torch.optim.AdamW(f.parameters(),lr=.0025,weight_decay=.02)
    for step in range(TIMES[-1]+1):
        if step in TIMES:
            yield step,f.eval()
            f.train()
        if step==TIMES[-1]:
            break
        x,c,peer,paid,ref=feed(data,g,net)
        ids=TRADES[g.integers(6,size=len(x))]
        inputs=more_labels(x,ids)
        amt=mat[ids[:,0],ids[:,1]]
        paid=paid.copy()
        paid[:,0]+=np.maximum(amt,0)
        paid[:,1]+=np.maximum(-amt,0)
        loss=f.loss((inputs,c,peer,paid,ref),None)
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()


def run(folder,idx):
    data=Cases(load(folder),LEARN)
    for net,kind in MENU[idx::4]:
        dest=Path(folder)/'ticket'/f'{net}_{kind}'
        dest.mkdir(parents=True,exist_ok=True)
        for seed in SEEDS:
            path=dest/f'{seed}.npz'
            if path.exists():
                continue
            out={}
            for step,f in training(data,seed,net,kind):
                out.update({f'{step}-{k}':v.detach().numpy().copy() for k,v in f.state_dict().items()})
            assert all(np.isfinite(v).all() for v in out.values())
            tmp=path.with_suffix('.part.npz')
            np.savez(tmp,**out)
            tmp.replace(path)
            print(net,kind,seed,flush=True)


def at(folder,net,kind,seed,step):
    f=fresh(seed,net)
    path=Path(folder)/'ticket'/f'{net}_{kind}'/f'{seed}.npz'
    with np.load(path,allow_pickle=False) as a:
        f.load_state_dict({k:torch.as_tensor(a[f'{step}-{k}']) for k in f.state_dict()})
    return f.eval()


def test(folder):
    assert sorted(map(tuple,TRADES))==sorted(permutations(range(3),2))
    g=np.random.default_rng(5463)
    i,j=TRADES.T
    for kind in TERMS:
        a,b,c=rates(kind)
        assert np.allclose(c.sum(0),0)
        norm=np.mean(c[i,j]**2)
        assert abs(norm-(.16 if kind=='cycle' else 0.))<1e-9
        for f,v in zip(g.normal(size=(100,2,3)),g.uniform(-1,1,100)):
            shift=f-f.mean(1)[:,None]-a
            d=f[0,i]-f[1,j]-v-premium(kind)[i,j]
            res=shift[0,i]-shift[1,j]
            actual=np.mean(d*d)
            expected=(f[0].mean()-f[1].mean()-v)**2+norm+np.mean(res**2)
            assert abs(actual-expected)<1e-10
            assert np.mean(res**2)>=np.sum(shift**2)/6-1e-10
    data=Cases(load(folder),LEARN)
    comparison=[]
    for net,kind in MENU:
        g=np.random.default_rng(44017)
        x,c,p,paid,r=feed(data,g,net)
        ids=TRADES[g.integers(6,size=len(x))]
        xx=more_labels(x,ids)
        comparison.append((xx,c,p,paid,r,ids))
        f=fresh(SEEDS[0],net)
        loss=f.loss((xx,c,p,paid,r),None)
        loss.backward()
        assert torch.isfinite(loss)
    assert all(np.array_equal(u,v) for row in comparison for u,v in zip(row,comparison[0]))
    assert np.array_equal(np.abs(premium('order')),np.abs(premium('cycle')))
    print('Ticket weights, exact decomposition, bounds and matched comparisons passed.')


if __name__=='__main__':
    if len(sys.argv)==2:
        test(sys.argv[1])
    else:
        run(sys.argv[1],int(sys.argv[2]))
