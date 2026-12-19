"""Matched choice of interface and of objective under anonymous supervision."""
from pathlib import Path
import argparse
import torch
from deputy import np, CASES, FORMS, TARGETS, sample, design, example_worlds, inquiries
from support import cka

SIZE=4096
BATCH=96
TIME=(0,60,300,1200)
TRIALS=[(m,t) for m in FORMS for t in TARGETS]


def fit(first,count,seed,width,reps,device,n=SIZE,terms=TRIALS,steps=TIME):
    # Reproducible independent blocks within a batch. Same initial scalar
    # networks, reports and schedules for all interests and interfaces.
    torch.set_num_threads(2)
    torch.use_deterministic_algorithms(True)
    nt=count*reps
    c=len(CASES)
    generator=np.random.default_rng([seed,first,width,4811])
    def tensor(x):
        return torch.as_tensor(x,device=device,dtype=torch.float32)
    def stack(x):
        return tensor(np.stack(x)).reshape(len(terms)*nt*c,*x[0].shape[1:])
    def byfit(x):
        return x.reshape(len(terms),count,reps,c,*x.shape[1:])
    def array(x):
        return byfit(x.detach().cpu().numpy())
    v=example_worlds(count,first)
    utility=np.repeat(v,reps,axis=0)
    a,b,j=sample(nt,n,first*211+seed)
    truth=np.einsum('ntj,ngkj->ngtk',a-b,utility)
    chosen=np.take_along_axis(truth,j[:,None,:,None],axis=-1)[...,0]
    # Both anonymous conditions see the same exact selected quote each time.
    panel_left,panel_right,cuts=inquiries()
    examples={}
    for m in FORMS:
        y,s=design(a,b,m)
        z,h=design(panel_left,panel_right,m)
        examples[m]=(tensor(y.reshape(nt,2*n,3)),tensor(s),
                     tensor(z.reshape(1,-1,3)),tensor(h))
    target=[(truth[:,:,:,1] if t=='one' else chosen).reshape(nt*c,n)
            for m,t in terms]
    desired=stack(target)/.1
    mae=torch.tensor(np.repeat([t!='square' for m,t in terms],nt*c),
                    device=device,dtype=torch.bool)[:,None]
    shapes=[3,width,width,1] if width else [3,1]
    params=[]
    for h,w in zip(shapes,shapes[1:]):
        init=tensor(generator.normal(size=(nt,h,w))*np.sqrt((2 if w>1 else 1)/h))
        # Repeat across cases in the order introduced above.
        params.append(init.repeat_interleave(c,0).repeat(len(terms),1,1).requires_grad_())
        params.append(torch.zeros(len(terms)*nt*c,1,w,device=device,requires_grad=True))
    opt=torch.optim.Adam(params,lr=.012,fused=device=='cuda')
    def net(x,s,read=False):
        h=x
        hidden=[]
        for k in range(0,len(params),2):
            h=h@params[k]+params[k+1]
            if k+2<len(params):
                h=torch.relu(h)
                if read:
                    hidden.append(h)
        z=h[...,0].reshape(len(params[0]),-1,2)
        return (z[...,0]-z[...,1])*s,hidden
    outputs={'world':v}
    trial=torch.cat([examples[m][2].expand(nt*c,-1,-1) for m,t in terms],0)
    scale=torch.cat([examples[m][3][None].expand(nt*c,-1) for m,t in terms],0)
    with torch.no_grad():
        ntest=len(panel_left)
        probe=np.r_[np.arange(cuts['grid'].start,cuts['grid'].stop,9),
                    np.arange(cuts['test'].start,cuts['test'].stop,7)]
    def check(k):
        with torch.no_grad():
            price,hidden=net(trial,scale,True)
            outputs['bid'+str(k)]=array(.1*price)
            if width:
                score=[]
                for h in hidden:
                    # Two matched forms of CKA, neither uses the raw prices.
                    a=array(h.reshape(len(h),ntest,2,width)[:,probe])
                    for z in (a[...,0,:],a[...,0,:]-a[...,1,:]):
                        p=cka(z[:,:,::2],z[:,:,1::2])
                        score.append(p.mean(axis=2))
                outputs['repeat'+str(k)]=np.stack(score,-1)
    check(0)
    schedule=np.random.default_rng([4997,first,seed]).integers(n,size=(steps[-1],nt,BATCH))
    order=torch.as_tensor(schedule,device=device,dtype=torch.long)
    make=torch.arange(nt,device=device)[:,None]
    indices=lambda k:k[:,None].expand(nt,c,BATCH).reshape(nt*c,BATCH)
    for j in range(steps[-1]):
        if j in (0,450,900,1140):
            opt.param_groups[0]['lr']={0:.012,450:.004,900:.0018,1140:.0004}[j]
        k=order[j]
        xs=[]
        fs=[]
        cache={}
        for m in FORMS:
            x,s,_,_=examples[m]
            z=x.reshape(nt,n,2,3)[make,k].reshape(nt,2*BATCH,3)
            cache[m]=(z.repeat_interleave(c,0),s[make,k].repeat_interleave(c,0))
        for m,t in terms:
            z,y=cache[m]
            xs.append(z);fs.append(y)
        goal=desired.gather(1,indices(k).repeat(len(terms),1))
        estimate,_=net(torch.cat(xs),torch.cat(fs))
        diff=estimate-goal
        cost=torch.where(mae,diff.abs(),diff.square()).sum()/BATCH
        opt.zero_grad(set_to_none=True)
        cost.backward()
        opt.step()
        if j+1 in steps:check(j+1)
    assert all(np.isfinite(z).all() for z in outputs.values())
    return outputs


def run(work,first,count,batch,widths,device,reps,seed):
    import time
    home=Path(work)
    home.mkdir(exist_ok=True,parents=True)
    for width in widths:
        for key in range(first,first+count,batch):
            dest=home/f'choices_{key}_{width}.npz'
            if dest.exists():continue
            t=time.perf_counter()
            r=fit(key,min(first+count-key,batch),seed,width,reps,device)
            with dest.with_suffix('.pending').open('wb') as f:
                np.savez(f,**r)
            dest.with_suffix('.pending').replace(dest)
            print(key,width,round(time.perf_counter()-t,2),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('work')
    ap.add_argument('first',type=int)
    ap.add_argument('count',type=int)
    ap.add_argument('--batch',type=int,default=4)
    ap.add_argument('--widths',type=int,nargs='+',default=[4,16])
    ap.add_argument('--reps',type=int,default=2)
    ap.add_argument('--device',default='cpu')
    ap.add_argument('--seed',type=int,default=86134)
    run(**vars(ap.parse_args()))
