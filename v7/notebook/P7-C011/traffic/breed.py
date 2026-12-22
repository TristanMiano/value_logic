"""Selection on income in paired offers. No labels, gradient or score for the private tests."""
from ledgers import *
import torch
import json


def profiles(g,x):
    """weights B,P,F; input B,2*N,4; results B,P,2*N."""
    b,p,d=g.shape
    y=torch.bmm(g[:,:,:4],x.transpose(1,2))
    if d>4:
        h=(d-4)//6
        t=g[:,:,4:].reshape(b,p,h,6)
        l=torch.bmm(t[:,:,:,:4].reshape(b,p*h,4),x.transpose(1,2))
        response=torch.tanh(l.view(b,p,h,-1)+t[:,:,:,4:5])
        y=y+(response*t[:,:,:,5:6]).sum(dim=2)
    return y


def scale(x,cap="common"):
    return (x-x.new_tensor([.125,.25,.5,.125]))*x.new_tensor([8.,5.,4.,6.])


def panel(items,seed,generations=512,pop=48,n=192,device='cuda',take=None):
    # Use the same offers, tie uniforms and mutation shocks across fields of the same size.
    # The independent batch is the statistical unit. All items here have same effective capacity via mask.
    c=len(items)
    count=len(seed)
    D=4+6*max(s.capacity for s in items.values())
    b=c*count
    keep=pop//6
    assert keep*6==pop
    device=torch.device(device)
    # Order of populations within a batch is fixed. GPU shocks have one stream per batch.
    rd=torch.Generator(device=device)
    rd.manual_seed(int(seed[0])*7919+301807)
    def rand(*shape):
        return torch.rand(*shape,device=device,generator=rd)
    def normal(*shape):
        return torch.randn(*shape,device=device,generator=rd)
    def shapes(y):
        return y.repeat_interleave(count,dim=0)
    def vals(f):
        return shapes(torch.tensor([f(s) for s in items.values()],device=device,dtype=torch.float32))
    vis=shapes(torch.tensor(np.stack([mask(s) for s in items.values()]),device=device))
    gate=vals(lambda s:1. if s.capacity else 0.)
    patch=vals(lambda s:{'random':0.,'patch':1.,'mix':.5}[s.mode])[:,None,None]
    amount=vals(lambda s:s.weight)[:,None,None]
    centered=vals(lambda s:float(getattr(s,'centered',False)))[:,None]
    displacement=vals(lambda s:1./getattr(s,'beta',4.))[:,None,None]
    subsidy=vals(lambda s:s.transfer)[:,None,None]
    link=vals(lambda s:s.link)[:,None,None]
    alt=(vals(lambda s:int(s.alternate))>0)[:,None,None]
    # Preserve the same pure-income readout for all founders. Hidden connections initially silent.
    base=normal(count,pop,D)*.65
    base[:,:,:4]=0.
    base[:,:,0]=1.
    base[:,:,9::6]=0.
    g=base.repeat(c,1,1)
    g[:,:,4:]*=gate[:,None,None]
    snapshots={}
    if take is None:
        take=[0,1,4,16,64,128,256,generations]
    snapshots[0]=g[:,0,:].clone()
    validation=[]
    for generation in range(generations):
        u=rand(count,n,2,5).repeat(c,1,1,1)
        p=.25+.5*u[...,0]
        q=.28+.44*u[...,1]
        R=.03+.19*u[...,2]
        p=torch.where(u[...,0:1,3]<patch,p[...,0:1],p)
        r=q-torch.log(p/(1-p))*displacement
        gross=torch.where(alt,.22+.38*u[...,2],R/p+.5*q*q)
        R=torch.where(alt,p*(gross-.5*q*q),R)
        H=p*q
        S=(1.-p)*(gross-.5*r*r)+subsidy*(2*u[...,4]-1.)
        S=S+(link-1.)*(1.-p)*(q-r)*(q-.5)
        Y=R-amount*S
        data=torch.stack([R,H,p,S],dim=-1).reshape(b,2*n,4)
        x=scale(data)*vis[:,None,:]
        x[:,:,1]-=.625*centered*x[:,:,2]
        v=profiles(g,x).reshape(b,pop,n,2)
        # Regret to the best observed option is used only for convenience.
        # Ranking equals ranking by total reproduction credits R-lambda*S.
        dy=Y[:,:,1]-Y[:,:,0]
        turns=v[:,:,:,1]>v[:,:,:,0]
        score=(turns*dy[:,None,:]).mean(dim=2)
        ties=rand(count,pop).repeat(c,1)
        idx=torch.argsort(ties,dim=1)
        ranking=score.gather(1,idx).argsort(descending=True,dim=1,stable=True)[:,:keep]
        winners=idx.gather(1,ranking)
        best=g.gather(1,winners[:,:,None].expand(-1,-1,D))
        if generation+1 in take:
            snapshots[generation+1]=best[:,0,:].clone()
            attained=score.gather(1,winners)
            validation.append(torch.stack([attained[:,0],attained[:,-1],dy.clamp_min(0.).mean(1)],dim=1))
        # Continue the best sixth intact, give each five independently mutated copies.
        # Broad and small changes coexist with decreasing scale.
        offspring=best.repeat(1,6,1)
        strength=(.14*(1.-generation/generations)+.014)
        perturb=normal(count,pop,D)
        spread=torch.exp(1.1*(rand(count,pop,1)*2.-1.))
        perturb=(perturb*spread*strength).repeat(c,1,1)
        perturb[:,:,4:]*=gate[:,None,None]
        perturb[:,:keep,:]=0.
        g=offspring+perturb
    return {i:v.reshape(c,count,-1).cpu().numpy() for i,v in snapshots.items()},torch.stack(validation).cpu().numpy()


def train(folder,batches=2,count=4,origin=1,steps=512,pop=48,n=192,items=None,device='cuda'):
    torch.backends.cuda.matmul.allow_tf32=False
    torch.use_deterministic_algorithms(True)
    torch.set_num_threads(1)
    folder=Path(folder)
    folder.mkdir(exist_ok=True,parents=True)
    if items is None:items=cabinets()
    names=list(items)
    (folder/'settings.json').write_text(json.dumps(dict(schools={k:s.__dict__ for k,s in items.items()},
           origin=origin,batches=batches,count=count,steps=steps,pop=pop,n=n,device=device,torch=torch.__version__),indent=1)+'\n')
    start=time.monotonic()
    for i in range(batches):
        keys=origin+np.arange(i*count,(i+1)*count)
        g,scores=panel(items,keys,steps,pop,n,device)
        np.savez_compressed(folder/f'stock_{i:03d}.npz',keys=keys,stages=list(g),genome=np.stack(list(g.values())),
                            names=names,fit=scores)
        print(i,'secs',round(time.monotonic()-start,2),'last losses',np.round((scores[-1,:,2]-scores[-1,:,0]).reshape(len(names),count).mean(1),6),flush=True)


if __name__=='__main__':
    train(sys.argv[1],*map(int,sys.argv[2:]))
