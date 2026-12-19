"""Single neural network at all four factorial inputs. Shared schedule designs."""
import sys
import torch
from pathlib import Path
from flags import N, BITS, REGIMES, DRAWS, case, exogenous, np


def block(keys,seed,reps=4,width=64,steps=1280,device='cuda'):
    torch.manual_seed(seed)
    torch.set_num_threads(1)
    torch.use_deterministic_algorithms(True)
    w=exogenous(keys)
    def frame(x,dtype=torch.float32):
        return torch.as_tensor(x,device=device,dtype=dtype)
    def pack(items):
        return np.repeat(np.stack(items,axis=1),reps,axis=1).reshape(-1,N)
    def read(x):
        return x.detach().cpu().numpy().reshape(len(keys),len(REGIMES),reps,*x.shape[1:])
    y,h=zip(*(case(w,k,t) for k,t in REGIMES))
    y=frame(pack(y))
    h=frame(pack([np.broadcast_to(x,(len(keys),N)) for x in h]))
    batch=len(y)
    idx=frame(np.repeat(w.idx,reps*len(REGIMES),axis=0),torch.long)
    x=frame(BITS[None]).expand(batch,-1,-1).contiguous()
    params=[]
    for a,b in ((7,width),(width,width),(width,1)):
        params.append(torch.empty(batch,a,b,device=device).normal_(0,1./a**.5).requires_grad_())
        params.append(torch.zeros(batch,1,b,device=device,requires_grad=True))
    u,b,v,c,g,f=params
    opt=torch.optim.Adam(params,lr=.009,fused=device=='cuda')
    out={}
    for it in range(steps+1):
        a=torch.relu(x@u+b)
        q=torch.relu(a@v+c)
        z=(q@g+f).squeeze(2)
        if it in [80,320,steps]:
            out['v'+str(it)]=read(z)
        if it==steps:
            out['a']=read(a)
            out['b']=read(q)
            break
        with torch.no_grad():
            ii=torch.randint(DRAWS,(batch,N,4,1),device=device)
            actions=idx.gather(2,ii.expand(-1,-1,-1,2))
            vals=z.gather(1,actions.reshape(batch,-1)).reshape_as(actions)
            rhs=y+(1-h)*vals.amax(-1).mean(-1)
        if it in (200,600,1000,1200):
            opt.param_groups[0]['lr']*=.35
        opt.zero_grad(set_to_none=True)
        loss=((z-rhs)**2).sum()/N
        loss.backward()
        opt.step()
    assert np.isfinite(out['v'+str(steps)]).all()
    return out


def run(work,first,n,batch,master):
    work=Path(work)
    work.mkdir(parents=True,exist_ok=True)
    for j in range(0,n,batch):
        keys=np.arange(first+j,first+min(n,j+batch))
        seed=int(np.random.SeedSequence([master,j]).generate_state(1)[0])
        out=block(keys,seed)
        np.savez(work/f'flag{j}.npz',keys=keys,**out)
        print('flags',j,flush=True)


if __name__=='__main__':
    run(sys.argv[1],*map(int,sys.argv[2:]))
