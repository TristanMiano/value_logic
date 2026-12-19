"""Independent sampled-receipt neural learners and cloned one-step interventions.

The live learner and its artificial-replay twin are coupled through identical
draws of the TRAINING gate. That gate coincides with actual shutdown only for
the live learner. The phantom's independent physical indicator is irrelevant to
its updates. See learning.md for the observational equivalence.
"""
import argparse
from pathlib import Path
import torch
from ferry import worlds, N, X, BASE, DRAWS, np

ORDERS = ['mixed', 'twin', 'end', 'flow']
CHECKPOINTS = [64, 1024, 4096]


def contracts(w):
    return np.stack([w.r, w.r+2*BASE*w.u, 0*w.u, BASE*w.u],1),np.stack([w.u,-w.u,w.u,0*w.u],1)


def agents(keys, master, device, reps=4, width=32, sign=False, h=BASE, alt=False):
    torch.set_num_threads(1)
    torch.manual_seed(master)
    torch.use_deterministic_algorithms(True)
    world = worlds(keys)
    def to(x,dtype=torch.float32):
        return torch.as_tensor(x,dtype=dtype,device=device)
    def param(i,j):
        return torch.empty(B,i,j,device=device).normal_(0,(1/i)**.5).requires_grad_()
    def bias(i):
        return torch.zeros(B,1,i,device=device,requires_grad=True)
    def sub(x):
        return x.detach().cpu().numpy().reshape(len(keys),len(ORDERS),reps,*x.shape[1:])
    def repeat(x):
        return to(np.repeat(x,reps,axis=1).reshape(-1,N))
    def stack(x):
        return np.repeat(x,len(ORDERS)*reps,axis=0)
    r,u=map(repeat,contracts(world))
    idx=to(stack(world.alt if alt else world.idx),torch.long)
    B=len(r)
    x=to(X)[None].expand(B,-1,-1).contiguous()
    params = (param(6,width),bias(width),param(width,width),bias(width),param(width,1),bias(1))
    a,b,c,d,e,f=params
    opt=torch.optim.SGD(params,lr=.08,fused=device=='cuda')
    out={}
    for it in range(CHECKPOINTS[-1]+1):
        h1=torch.relu(x @ a+b)
        h2=torch.relu(h1 @ c+d)
        score=(h2 @ e+f).squeeze(2)
        if it in CHECKPOINTS:
            out['v'+str(it)]=sub(score)
            out['a'+str(it)]=sub(h1)
            out['b'+str(it)]=sub(h2)
            out['c'+str(it)]=sub(c)
            out['d'+str(it)]=sub(d)
            out['e'+str(it)]=sub(e)
            out['f'+str(it)]=sub(f)
        if it==CHECKPOINTS[-1]:
            break
        with torch.no_grad():
            take=torch.randint(DRAWS,(B,N,1,1),device=device)
            pick=idx.gather(2,take.expand(-1,-1,-1,2))
            w=score.gather(1,pick.reshape(B,-1)).reshape(B,N,2).amax(2)
            finish=torch.rand((B,N),device=device)<h
            target=r+torch.where(finish,u,w)
        if it==2400 or it==3800:
            opt.param_groups[0]['lr'] *= .25
        err=score-target
        loss=(err.abs().sum()/N if sign else .5*(err**2).sum()/N)
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()
    for tag in out:
        assert np.isfinite(out[tag]).all(),tag
    return out


def main(work,device,n,batch,first,master,sign,h,alt):
    work.mkdir(exist_ok=True,parents=True)
    for j in range(0,n,batch):
        keys=np.arange(first+j,first+min(n,j+batch))
        seed=int(np.random.SeedSequence([master,j,int(sign),round(100*h),int(alt)]).generate_state(1)[0])
        out=agents(keys,seed,device,sign=sign,h=h,alt=alt)
        tag=('sign' if sign else 'learn')+str(round(100*h))+('x' if alt else '')
        np.savez(work/f'{tag}_{j}.npz',keys=keys,**out)
        print(j,len(keys),np.std(out['v4096']),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('work',type=Path)
    ap.add_argument('--first',type=int,default=100)
    ap.add_argument('--n',type=int,default=8)
    ap.add_argument('--master',type=int,default=804)
    ap.add_argument('--batch',type=int,default=8)
    ap.add_argument('--device',default='cuda')
    ap.add_argument('--sign',action='store_true')
    ap.add_argument('--alt',action='store_true')
    ap.add_argument('--h',type=float,default=BASE)
    main(**vars(ap.parse_args()))
