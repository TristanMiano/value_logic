"""Can an earlier market prepare a distinction that an antisymmetric comparison needs?"""
from stall import (TRADES,COUNT,CYCLE,chunk,indices,one,new,opt_step,fields,torch,np,
                   Path,sys,evaluate,test_rows,Cases,LEARN,load,TICKS,more_labels)
from estimates import ci,boot,wilson
from torch import nn

MODES=['none','single','dual','facts','line','rot','erase','start']
SEEDS=range(84100,84116)
LESSONS=480
# The first client alone distinguishes all three roles.
V=np.array([[-1.,0,1],np.array([1,-2,1])/np.sqrt(3)]).T*.5
ISO=np.sqrt(2)*V
DETERMINANT=1/(2*np.sqrt(3))


def target(mode):
    if mode=='single':
        return np.tile(V[:,0,None],(1,2))
    if mode=='facts':
        return V@ISO.T
    if mode=='rot':
        theta=.407
        c,s=np.cos(theta),np.sin(theta)
        return V@np.array([[c,-s],[s,c]])
    return V


def taught(data,mode,seed):
    net=new('distinct' if mode=='start' else 'float',seed)
    g=np.random.default_rng(439300+seed)
    teacher=target(mode)
    head=nn.Linear(24,2,bias=False)
    if mode=='facts':
        # Full centered three-class code, equal signal and equivalent
        # initial readout via an isometry. AdamW need not respect rotations.
        w=head.weight.detach().clone()
        head=nn.Linear(24,3,bias=False)
        with torch.no_grad():
            head.weight.copy_(torch.tensor(ISO,dtype=w.dtype)@w)
    opt=torch.optim.AdamW([*net.parameters(),*head.parameters()],lr=.0025,weight_decay=.02)
    for step in range(LESSONS):
        if step%6==0:
            batch=chunk(data,g)
        x,y,_,_=batch
        ind,k=indices(batch,step%6)
        slots=TRADES[k]
        h=net.represent(torch.as_tensor(more_labels(x[ind],slots)))
        loss=(net.gap(h)-torch.as_tensor(y[ind],dtype=h.dtype)).square().mean()
        if mode not in ['none','start']:
            t=torch.as_tensor(teacher[slots],dtype=h.dtype)
            loss=loss+(head(h)-t).square().sum(-1).mean()*.5
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()
    if mode in ('line','erase'):
        with torch.no_grad():
            w=net.hidden[0].weight[:,-3:]
            m=w.mean(1,keepdim=True)
            x=w-m
            u,s,v=torch.linalg.svd(x.double(),full_matrices=False)
            line=(u[:,:1]*s.norm())@v[:1]
            w.copy_(m+line.float()*(mode=='line'))
    return net,head


@torch.no_grad()
def shape(net,head,mode,test):
    x,y=test
    j=np.broadcast_to(np.arange(3),(len(x),2,3))
    a=np.repeat(x[:,:,None,:],3,axis=2)
    h=net.represent(torch.as_tensor(more_labels(a,j)))
    p=head(h).double().numpy()
    # Gauge-free price check from a fixed earlier reader.
    mse=((p-target(mode))**2).sum(-1).mean()*.5
    if mode=='facts':
        p=p@ISO
    cost=p-p.mean(2,keepdims=True)
    first,last=TRADES.T
    l=cost[:,0,first,:]
    r=cost[:,1,last,:]
    det=(l[:,:,0]*r[:,:,1]-l[:,:,1]*r[:,:,0])/DETERMINANT
    ytrue=CYCLE[first,last]
    score=(det*ytrue>0)+.5*(det==0)
    estimate=det*.4
    z=h.double().numpy()
    v=z-z.mean(2,keepdims=True)
    s=np.linalg.svd(v,compute_uv=False)
    # Each centered triangle has at most two nonzero singular values.
    weight=net.hidden[0].weight.detach().double().numpy()[:,-3:]
    q=np.linalg.svd(weight-weight.mean(1,keepdims=True),compute_uv=False)
    return np.asarray([mse,score.mean(),np.abs(estimate-ytrue).mean(),
                      s[:,:,0].mean(),s[:,:,1].mean(),(s[:,:,0]*s[:,:,1]).mean(),q[0],q[1]])


def fit(data,test,mode,seed):
    g=np.random.default_rng(387500+seed)
    diag=fields(data,data.sample(np.random.default_rng(4920),256))
    net,head=taught(data,mode,seed)
    # New work, same architecture, no side customer, optimizer restarted.
    prior={f'prior.{k}':v.detach().numpy().copy() for k,v in net.state_dict().items()}
    opt=torch.optim.AdamW(net.parameters(),lr=.0025,weight_decay=.02)
    rows=[]
    for step in range(TICKS[-1]+1):
        if step in TICKS:
            v=evaluate(net,diag).mean(0)
            rows.append(np.r_[v,shape(net,head,mode,diag)])
        if step==TICKS[-1]:
            break
        if step%6==0:
            batch=chunk(data,g)
        opt_step(net,'float',opt,*one(batch,step%6))
    x,y=test
    f=np.concatenate([evaluate(net,(x[i:i+4096],y[i:i+4096])) for i in range(0,len(x),4096)])
    return net,np.asarray(rows),f.reshape(-1,32,5).mean(1),prior


def run(folder,index):
    raw=load(folder)
    data=Cases(raw,LEARN)
    held=test_rows(raw)
    for mode in MODES[index::4]:
        d=Path(folder)/'clients'/mode
        d.mkdir(exist_ok=True,parents=True)
        for seed in SEEDS:
            path=d/f'{seed}.npz'
            if path.exists():
                continue
            net,x,f,w=fit(data,held,mode,seed)
            assert np.isfinite(x).all() and np.isfinite(f).all()
            tmp=path.with_suffix('.part.npz')
            np.savez(tmp,d=x,f=f,**w,**{k:v.numpy() for k,v in net.state_dict().items()})
            tmp.replace(path)
            print(mode,seed,flush=True)


def check():
    assert np.allclose(ISO.T@ISO,np.eye(2))
    assert np.allclose(target('facts'),(np.eye(3)-1/3)/np.sqrt(2))
    for mode in ['dual','single','facts','rot']:
        a=target(mode)
        assert np.isclose((a*a).sum(),1)
        assert len(np.unique(a,axis=0))==3 and np.allclose(a.mean(0),0)
        if mode=='facts':
            a=a@ISO
        det=(a[:,0,None]*a[None,:,1]-a[:,1,None]*a[None,:,0])/DETERMINANT
        assert np.allclose(.4*det,CYCLE*(mode!='single'))
    print("Equal norm, information, rotation, code and cyclic composition passed.")


if __name__=='__main__':
    if len(sys.argv)==1:
        check()
    else:
        run(sys.argv[1],int(sys.argv[2]))
