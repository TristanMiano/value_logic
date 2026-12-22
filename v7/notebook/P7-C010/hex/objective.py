"""A level is information. Which part of its effect is the fee, which the scoring rule?"""
import sys,time
from pathlib import Path
import numpy as np
from academy import init,material,pack,predict,ten,DEVICE,torch,MENU,random

RULES=('win','coin')
WAYS=('level','center','mirror','permute','other','free','side')
ARM=tuple((name,way) for name in RULES for way in WAYS)
LESSONS=tuple(name+'_'+way for name,way in ARM)


def labels(raw,codes):
    # Same unit action prices. Vary the *board's* price or how to
    # estimate it. No effect on the teacher's ideal practical decisions.
    b=len(raw[0,0])
    base={}
    scaler={}
    for rule in RULES:
        z=raw[:,MENU.index(rule)].astype(float)
        base[rule]=z.mean(2,keepdims=True)
        scaler[rule]=base[rule].std(1,keepdims=True)
    arms=[]
    for rx,rule in enumerate(RULES):
        z=raw[:,MENU.index(rule)].astype(float)
        V=base[rule]
        A=z-V
        other=RULES[1-rx]
        rotated=base[other]*scaler[rule]/scaler[other]
        # Permute *all* board means (including any chance fixed points).
        shuffled=np.stack([V[s,g.permutation(b)] for s,g in enumerate(codes)])
        for way in WAYS:
            bid={'level':z,'mirror':A-V,'center':A,'permute':A+shuffled,
                 'other':A+rotated,'free':A,'side':z}[way]
            np.testing.assert_allclose(bid-bid.mean(-1,keepdims=True),A,atol=1.e-12)
            arms.append(bid)
    y=np.stack(arms,1)
    c=y.mean((-2,-1),keepdims=True)
    s=y.std((-2,-1),keepdims=True)
    for x in range(len(RULES)):
        a=x*len(WAYS)
        for op in ('mirror','permute','side','other'):
            np.testing.assert_allclose(s[:,a],s[:,a+WAYS.index(op)])
    return ten((y-c)/s),c[...,0,0],s[...,0,0]


def evaluator(h,level):
    # Transform only the mean across sites, leaving all differences intact.
    side=(h[-1].mean(2)@level[0]).squeeze(-1)+level[1].squeeze(1)
    return side


def objective(g,aux,y,ignore,head):
    # For normal arms the two terms add to ordinary MSE.
    err=g-y
    mean=err.mean(-1)
    delta=(err-mean.unsqueeze(-1)).square().mean((1,2))
    level=torch.where(head,aux-y.mean(-1),mean)
    return delta+level.square().mean(1)*ignore


def save(root,key,w,j,parameters,c,s):
    p=Path(root)/'price'/f'{key}_{w}_{j}.npz'
    p.parent.mkdir(exist_ok=True,parents=True)
    args=[u.detach().cpu().numpy() for u in parameters]
    assert all(np.all(np.isfinite(m)) for m in args)
    f=p.with_suffix('.part.npz')
    np.savez(f,*args,center=c,scale=s,chosen=LESSONS)
    f.replace(p)


def run(root,key,w,ages=(128,1024),batch=64):
    t=len(ARM)
    x,a,z=material(root,key)
    y,c,s=labels(z,[random(key,i,523) for i in range(2)])
    x,a=ten(x),ten(a)
    ps=pack([init(key,i,510,w) for i in (0,1) for _ in ARM])
    extra=pack([init(key,i,511,w)[-2:] for i in (0,1) for _ in ARM])
    freeze=ten([way!='free' for name,way in ARM]*2)
    second=ten([way=='side' for name,way in ARM]*2).bool()[:,None]
    # Same parameter stream, auxiliary pass and optimizer cost for every arm.
    opt=torch.optim.Adam(ps+extra,lr=.003,fused=DEVICE=='cuda')
    streams=torch.as_tensor(np.stack([random(key,i,512).integers(x.shape[1],
                 size=(max(ages),batch),dtype=np.int64) for i in (0,1)],1),device=DEVICE)
    idx=torch.arange(2,device=DEVICE)[:,None]
    cases=torch.arange(t,device=DEVICE)[None,:,None]
    for j in range(max(ages)):
        u=streams[j]
        def broad(arr):
            v=arr[idx,u]
            return v[:,None].expand(-1,t,-1,-1,-1).reshape(2*t,*v.shape[1:])
        target=y[idx[:,None],cases,u[:,None]].reshape(2*t,batch,-1)
        opt.zero_grad(set_to_none=True)
        h,g=predict(broad(x),broad(a),ps,True)
        v=evaluator(h,extra)
        loss=objective(g,v,target,freeze,second)
        loss.sum().backward()
        opt.step()
        if j+1 in ages:
            save(root,key,w,j+1,ps+extra,c,s)


if __name__=='__main__':
    root=Path(sys.argv[1])
    for key in range(int(sys.argv[2]),int(sys.argv[3])):
        for w in (24,112):
            start=time.perf_counter()
            run(root,key,w)
            print(key,w,round(time.perf_counter()-start,2),flush=True)
