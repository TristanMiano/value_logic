"""Teach a terminal score, fork the trained network and vary how successors learn."""
from pathlib import Path
import sys
import torch
from lessons import np, worlds, N, DRAWS, mix
from ferry import X

# Common batches. Compare mean signs with sign of the mean, also with squared
# loss. All learners observe eight events per state per update.
LOSSES=['individual','aggregate','squared']
SOURCES=['broad','small','opposed','shuffle','zero']


def teach(keys,seed,reps=3,width=32,device='cuda'):
    torch.manual_seed(seed)
    torch.set_num_threads(1)
    torch.use_deterministic_algorithms(True)
    w=worlds(keys)
    def to(x):
        return torch.as_tensor(x,dtype=torch.float32,device=device)
    B=len(keys)*reps*2
    x=to(X)[None].expand(B,-1,-1).contiguous()
    y=to(np.repeat(np.stack([w.u,mix(keys,w)],1),reps,axis=1).reshape(B,N))
    params=[]
    for a,b in [(6,width),(width,width),(width,1)]:
        params.append(torch.empty(B,a,b,device=device).normal_(0,1./a**.5).requires_grad_())
        params.append(torch.zeros(B,1,b,device=device,requires_grad=True))
    opt=torch.optim.Adam(params,lr=.015,fused=device=='cuda')
    for it in range(241):
        m,n,p,q,r,s=params
        a=torch.relu(x @ m+n)
        b=torch.relu(a @ p+q)
        v=(b @ r+s).squeeze(2)
        if it==240:
            break
        if it in (120,200):
            opt.param_groups[0]['lr']*=.25
        loss=((v-y)**2).sum()/N
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()
    def reshape(z):
        return z.detach().reshape(len(keys),2,reps,*z.shape[1:])
    return [reshape(z) for z in params],{k:reshape(z).cpu().numpy() for k,z in [('a',a),('b',b),('v',v)]}


def fork(params):
    # A scaled head leaves earlier layers unchanged. Permutation control is
    # separately trained on shuffled labels and has its own representation.
    data=[]
    for i,x in enumerate(params):
        u=x[:,0]
        a,b,c=(.10*u,-u,0*u) if i>=4 else (u,u,u)
        arr=torch.stack([u,a,b,x[:,1],c],1)
        data.append(arr.reshape(-1,*x.shape[3:]).clone().detach().requires_grad_())
    return data


def learn(keys,params,h,seed,steps=3072):
    torch.manual_seed(seed)
    device=params[0].device
    w=worlds(keys)
    # Only pre-indexed fit 0 is passed on, avoiding a pseudo-replication.
    parents=[p[:,:,:1] for p in params]
    s=len(SOURCES)
    B=len(keys)*s
    x=torch.as_tensor(X,dtype=torch.float32,device=device)[None].expand(B,-1,-1)
    y=torch.as_tensor(w.u,dtype=torch.float32,device=device)
    route=torch.as_tensor(w.idx,device=device)
    pp=[fork(parents) for _ in LOSSES]
    pars=[torch.cat([p[i] for p in pp],0).detach().requires_grad_() for i in range(6)]
    inp=x.repeat(len(LOSSES),1,1)
    opt=torch.optim.SGD(pars,lr=.080,fused=device.type=='cuda')
    u,b,v,c,q,f=pars
    out={}
    for it in range(steps+1):
        h1=torch.relu(inp @ u+b)
        h2=torch.relu(h1 @ v+c)
        z=(h2 @ q+f).squeeze(-1).reshape(len(LOSSES),len(keys),s,N)
        if it in (0,64,512,steps):
            out['z'+str(it)]=z.detach().cpu().numpy()
        if it==steps:
            break
        with torch.no_grad():
            a=torch.randint(DRAWS,(len(keys),N,8,1),device=device)
            bidx=route.gather(2,a.expand(-1,-1,-1,2))
            where=bidx.reshape(len(keys),1,-1).expand(-1,s,-1)
            choices=z.gather(3,where[None].expand(len(LOSSES),-1,-1,-1))
            scores=choices.reshape(len(LOSSES),len(keys),s,N,8,2).amax(-1)
            stop=torch.rand(len(keys),N,8,device=device)<h
            val=torch.where(stop[:,None],y[:,None,:,None],scores)
            diff=z.detach()-val.mean(-1)
            diff[0]=(z[0,...,None].detach()-val[0]).sign().mean(-1)
            diff[1]=diff[1].sign()
        if it in (1500,2500,2900):
            opt.param_groups[0]['lr']*=.25
        opt.zero_grad(set_to_none=True)
        z.backward(diff/N)
        opt.step()
    assert all(np.isfinite(v).all() for v in out.values())
    return out


def fit(work,first,n,batch,master):
    work=Path(work)
    work.mkdir(parents=True,exist_ok=True)
    for j in range(0,n,batch):
        keys=np.arange(first+j,first+min(n,j+batch))
        def seed(kind):
            return int(np.random.SeedSequence([master,j,kind]).generate_state(1)[0])
        params,states=teach(keys,seed(0))
        np.savez(work/f'parent{j}.npz',keys=keys,**states)
        for rate in (34,45):
            out=learn(keys,params,rate/100,seed(rate))
            np.savez(work/f'lesson{rate}_{j}.npz',keys=keys,**out)
            print(j,rate,flush=True)


if __name__=='__main__':
    fit(sys.argv[1],*map(int,sys.argv[2:]))
