"""Neural reviewers selected by what they buy. Common menus and mutation streams across arms."""
from closet import *
import torch,time


def evolve(origin,items,n=SIZE,steps=ROUND,pop=48,offers=32,device='cuda',h=6):
    D=5+7*h
    c=len(items)
    b=c*n
    keep=pop//6
    rng=torch.Generator(device=device)
    rng.manual_seed(817693*int(origin)+704331)
    def u(*shape):return torch.rand(*shape,device=device,generator=rng)
    def noise(*shape):return torch.randn(*shape,device=device,generator=rng)
    def repeat(x):return x.repeat(c,*([1]*(x.ndim-1)))
    def field(f,dtype=torch.float32):
        return torch.tensor(np.array([f(a) for a in items.values()]),device=device,dtype=dtype).repeat_interleave(n,0)
    X=torch.tensor(BINS,dtype=torch.float32,device=device)
    test=(X-.5)[None,:,:]*field(scale)[:,None,:]
    feature=test.transpose(1,2)
    gain=field(lambda s:BINS[:,s.goal])
    weight=field(lambda s:float(s.neural))[:,None,None]
    hide=field(lambda s:max(s.hide,0),torch.long)
    hidden=field(lambda s:s.hide>=0,torch.bool)[:,None]
    broad=field(lambda s:s.broad,torch.bool)[:,None]
    prob=field(lambda s:s.independent)[:,None]
    delay=field(lambda s:s.delayed,torch.long)[:,None]
    # Bitwise operation for the partial identification cells
    mark=(1<<hide)[:,None]
    init=noise(n,pop,D)*.55
    init[:,:,:5]=0.
    init[:,:,11::7]=0.
    g=repeat(init)
    g[:,:,5:]*=weight
    var=torch.zeros((b,pop),device=device)
    population={}
    activity=torch.zeros(b,device=device,dtype=torch.long)
    shifted=torch.zeros_like(activity)
    def val():
        direct=torch.bmm(g[:,:,:5],feature)
        w=g[:,:,5:].reshape(b,pop,h,7)
        v=torch.bmm(w[...,:5].reshape(b,pop*h,5),feature).reshape(b,pop,h,32)
        y=torch.tanh(v+w[...,5:6])
        return direct+(y*w[...,6:7]).sum(2)
    # Optional additional input domain for the late competence experiment.
    variant=None
    if any(hasattr(s,'alternate') for s in items.values()):
        alt=field(lambda s:s.alternate())
        variant=((alt-.5).transpose(1,2),field(lambda s:s.alternate()[:,s.goal]))
        ordinary=(feature,gain)
    calendar=None
    if any(hasattr(s,'schedule') for s in items.values()):
        calendar=field(lambda s:s.schedule(steps,offers),torch.bool)
    for i in range(steps):
        if variant is not None:
            feature,gain=variant if i%4==1 else ordinary
        score=val()
        # For each sale choose a package or independently enforceable pair.
        u0=repeat(u(n,offers,5))
        split=(u0[...,0]<prob)&(i>=delay)
        left=(u0[...,1]*32).long()
        right=(u0[...,2]*32).long()
        restrict=hidden if calendar is None else hidden&(~calendar[:,i])
        left=torch.where(restrict,(left&(~mark))|((left&1)*mark),left)
        right=torch.where(restrict,(right&(~mark))|((right&1)*mark),right)
        # In the 'unpack' arm only 0 versus a single clause is offered.
        left=torch.where(broad,0,left)
        right=torch.where(broad,(1<<(u0[...,4]*5).long()),right)
        left=torch.where(split,left,0)
        right=torch.where(split,right,31)
        activity+=split.sum(1)
        shifted+=((((left>>2)&1)!=(left&1))|(((right>>2)&1)!=(right&1))).sum(1)
        delta=gain.gather(1,right)-gain.gather(1,left)
        fee=FEE*(u0[...,3]*2.-1.)
        def positions(x):return x[:,None,:].expand(-1,pop,-1)
        act=score.gather(2,positions(right))-score.gather(2,positions(left))>fee[:,None,:]
        # Foregone receipts are common to each population. Include only incremental earnings.
        revenue=(act*(delta-fee)[:,None,:]).sum(2)
        idx=repeat(u(n,pop)).argsort(dim=1)
        ranking=revenue.gather(1,idx).argsort(descending=True,dim=1,stable=True)
        order=idx.gather(1,ranking[:,:keep])
        w=g.gather(1,order[:,:,None].expand(-1,-1,D))
        v=var.gather(1,order)
        if (i+1) in (1,16,64,128,256,steps-16,steps):
            population[i+1]=tuple(x.clone() for x in (w[:,0],v[:,0],activity,shifted))
        sigma=(.045*(1.-i/steps)+.006)*torch.exp(1.00*(2.*u(n,pop,1)-1.))
        sigma[:,:keep]=0.
        diff=repeat(noise(n,pop,D)*sigma)
        diff[:,:,5:]*=weight
        g=w.repeat(1,6,1)+diff
        var=v.repeat(1,6)+repeat(sigma[:,:,0]**2)
    return {name:np.stack([t[j].reshape(c,n,-1).cpu().numpy() for t in population.values()])
            for j,name in enumerate(('weights','variance','open','shift'))}|{'stage':np.array(list(population))}


def run(out,origin,blocks,size=SIZE,items=None):
    torch.backends.cuda.matmul.allow_tf32=False
    torch.use_deterministic_algorithms(True)
    torch.set_num_threads(1)
    if items is None:items=arms()
    out=Path(out)
    out.mkdir(exist_ok=True,parents=True)
    (out/'config.json').write_text(json.dumps(dict(arms={k:asdict(v) for k,v in items.items()},
        origin=origin,blocks=blocks,size=size,torch=torch.__version__),indent=1)+'\n',newline='\n')
    t=time.monotonic()
    for b in range(blocks):
        key=origin+size*b
        result=evolve(key,items,n=size)
        np.savez_compressed(out/f'run{b:03d}.npz',**result,keys=key+np.arange(size))
        print(b,key,round(time.monotonic()-t,1),flush=True)


if __name__=='__main__':
    run(sys.argv[1],*map(int,sys.argv[2:]))
