"""Typical response, lower quantile, mean response and cost of guessing zero.
The four students receive the same anonymous, exactly linear reports.
"""
import argparse
from pathlib import Path
import numpy as np
import torch
from deputy import example_worlds,inquiries
from support import cka

BATCH=128
NAMES=('three','twins','opposed','rotated')
REPS=2
WIDTH=20
SEEDS=63304
STEPS=1800
LENGTHS=(4096,65536)
A,B,S=inquiries()
PANEL=np.r_[np.arange(S['ring'].start,S['ring'].stop),np.arange(S['test'].start,S['test'].stop)]
RING=S['ring'].stop-S['ring'].start
DIR=(A-B)[PANEL]
H=.5*abs(DIR).sum(-1)
UNIT=DIR/H[:,None]


def vector(angle):
    x=np.cos(angle[...,None]+np.arange(3)*(2*np.pi/3))
    return x/np.ptp(x,axis=-1,keepdims=True)


def profiles(seed,count):
    """Apply common shifts and rotation to core utilities.
    Center the 2 extra clients at an independently displaced point.
    """
    g=np.random.default_rng([SEEDS,635,seed])
    # Start with a well spread core. Rotate the plane by a random angle,
    # preserving lengths and voter dependence. Then add an offset.
    v=example_worlds(count,seed+918)[:,4].copy()
    center=v.mean(-1,keepdims=True)
    ang=g.uniform(-np.pi,np.pi,count)
    rot=np.cos(ang[:,None,None]-(np.arange(3)[:,None]-np.arange(3)[None,:])*2*np.pi/3)*2/3
    v=(v-center)@rot
    v+=vector(g.uniform(0,2*np.pi,count))[:,None,:]*g.uniform(0,.065,(count,1,1))
    s=v.mean(1)+g.uniform(.07,.14,(count,1))*vector(g.uniform(0,2*np.pi,count))
    tau=g.uniform(0,2*np.pi,count)
    length=g.uniform(.145,.265,(count,1))
    extras=np.stack([np.zeros_like(s),vector(tau)*length,vector(tau+np.pi/2)*length],1)
    tails=np.stack([s[:,None]-extras,s[:,None]+extras],axis=2)
    return v,tails


def reports(seed,count,n):
    g=np.random.default_rng([SEEDS,seed,7571])
    core,tails=profiles(seed,count)
    x=vector(g.uniform(0,2*np.pi,(count,REPS,max(LENGTHS))))[:,:,:n]
    # Uniform core reports in all arms when the core is drawn.
    who=g.integers(0,3,(count,REPS,max(LENGTHS)))[:,:,:n]
    tail=g.integers(0,11,(count,REPS,max(LENGTHS)))[:,:,:n]
    a=np.broadcast_to(np.arange(count)[:,None,None],who.shape)
    values=np.einsum('brnd,brnd->brn',x,core[a,who])
    ys=[values]
    for k in range(3):
        out=np.einsum('brnd,brnd->brn',x,tails[:,k][a,tail%2])
        ys.append(np.where(tail<2,out,values))
    return x,np.stack(ys,axis=2),core,tails


def regress(a,b):
    t=a.swapaxes(-1,-2)
    return np.linalg.solve(t@a,t@b)


def moments(x,y):
    h=x[...,:2]
    a,b=h[...,0],h[...,1]
    u=np.stack([a*a,2*a*b,b*b],axis=-1)
    z=y.swapaxes(-1,-2)
    one=regress(h,z).swapaxes(-1,-2)
    two=regress(u,z**2).swapaxes(-1,-2)
    return one,two


def run(seed,count,n,device='cpu',steps=STEPS,width=WIDTH):
    x,y,v,tails=reports(seed,count,n)
    mean,second=moments(x,y)
    weights={'core':v,'tails':tails,'mean':mean,'square':second}
    torch.set_num_threads(2)
    torch.use_deterministic_algorithms(True)
    g=np.random.default_rng([SEEDS,seed,223])
    def tn(x):
        return torch.as_tensor(x,dtype=torch.float32,device=device)
    arms=len(NAMES)
    size=count*REPS
    heads=2
    hidden=[]
    params=[]
    for d,m in zip([3,width,width],[width,width,1]):
        init=tn(g.normal(size=(size,d,m))*np.sqrt((2 if m!=1 else 1)/d))
        params.append(init.repeat_interleave(arms,0).repeat(heads,1,1).requires_grad_())
        params.append(tn(np.zeros((heads*arms*size,1,m))).requires_grad_())
    opt=torch.optim.Adam(params,lr=.009,fused=device=='cuda')
    inputs=tn(x.reshape(size,n,3))
    truth=tn(y.reshape(size*arms,n)).repeat(heads,1)/.1
    def net(z,keep=False):
        h=z
        for j in range(0,len(params),2):
            h=h@params[j]+params[j+1]
            if j+2<len(params):
                h=torch.relu(h)
                if keep:hidden.append(h)
        return h[...,0].view(heads,size*arms,-1)
    design=tn(UNIT).expand(heads*size*arms,-1,-1)
    def test(it):
        with torch.no_grad():
            hidden.clear()
            raw=net(design,True)
            full=.1*raw.reshape(heads,count,REPS,arms,-1).cpu().numpy()
            p,q=full[0],full[1]
            # Direct locations of the two quantiles. Impose oddness only
            # on the median when comparing to an antisymmetric institution.
            m=net(-design)[0].reshape(count,REPS,arms,-1).cpu().numpy()*.1
            weights['median'+str(it)]=(p-m)/2
            weights['unanimous'+str(it)]=q
            weights['raw'+str(it)]=p
            stability=[]
            for t in hidden:
                h=t.reshape(heads,count,REPS,arms,len(UNIT),width).cpu().numpy()
                stability.append(cka(h[:,:,0],h[:,:,1]))
            weights['repeat'+str(it)]=np.stack(stability,-1)
    test(0)
    # Same random fractions select examples in both history lengths.
    choose=torch.as_tensor((g.random((steps,size,BATCH))*n).astype(np.int64),device=device)
    ids=torch.arange(size,device=device)[:,None]
    for j in range(steps):
        if j in [700,1400,1700]:
            opt.param_groups[0]['lr']={700:.003,1400:.0008,1700:.00025}[j]
        k=choose[j]
        batch=inputs[ids,k].repeat_interleave(arms,0).repeat(heads,1,1)
        target=truth.gather(1,k.repeat_interleave(arms,0).repeat(heads,1)).view(heads,size*arms,BATCH)
        delta=net(batch)-target
        # q=.04 is below 1/11, hence each population optimum is a minimum.
        loss=delta[0].abs().sum()+torch.maximum(.96*delta[1],-.04*delta[1]).sum()
        opt.zero_grad(set_to_none=True)
        (loss/BATCH).backward()
        opt.step()
        if j+1 in (200,700,steps):test(j+1)
    assert all(np.isfinite(z).all() for z in weights.values())
    return weights


def main(home,first,count,batch,device):
    from time import perf_counter
    home.mkdir(exist_ok=True,parents=True)
    for k in range(first,first+count,batch):
        for n in LENGTHS:
            p=home/f'interests_{k}_{n}.npz'
            if p.exists():continue
            start=perf_counter()
            obj=run(k,batch,n,device)
            with p.with_suffix('.part').open('wb') as f:np.savez(f,**obj)
            p.with_suffix('.part').replace(p)
            print(k,n,round(perf_counter()-start,1),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('home',type=Path)
    ap.add_argument('first',type=int)
    ap.add_argument('count',type=int)
    ap.add_argument('batch',type=int)
    ap.add_argument('--device',default='cpu')
    main(**vars(ap.parse_args()))
