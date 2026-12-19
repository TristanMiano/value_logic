"""What nonlinear price readers learn, and which roles they actually use."""
from flex import (torch,np,setup,fit,apply,contexts,BASIS,PERMS,normalize)
from support import Path,table,grade
import sys
import csv


def sq(z):
    return z.square().mean((-1,-2))


def agreement(x):
    # Linear CKA, centered on a common panel of held-out purchases.
    z=x.double()
    z=z-z.mean(1,keepdim=True)
    a,b=z[::2],z[1::2]
    def dot(l,r):
        return (l.transpose(1,2)@r).square().sum((-2,-1))
    w=dot(a,b)/torch.sqrt(dot(a,a)*dot(b,b))
    return torch.repeat_interleave(w,2)


def read(x,y):
    # Evaluate the best affine probe fitted on first half, tested on second.
    n=x.size(1)//2
    x=x.double()
    m=x[:,:n].mean(1,keepdim=True)
    z=x-m
    y=y.double()
    h=y[:,:n].mean(1,keepdim=True)
    g=y-h
    a=z[:,:n].transpose(1,2)
    w=torch.linalg.solve(a@z[:,:n]+torch.eye(a.shape[1],device=x.device)*1.e-5,a@g[:,:n])
    pred=z[:,n:]@w
    return 1.-(pred-g[:,n:]).square().mean(1)


def checks(z,u):
    b=torch.tensor(BASIS,dtype=z.dtype,device=z.device)
    z=z@b.T
    u=u@b.T
    wrong=(z*u<0)&(z.abs()>.30)&(u.abs()>.30)
    return wrong.float().mean((-1,-2)),(wrong*(z*z-2*u*z)).sum(2).mean(1)/3


def unroll_paired(x):
    return torch.repeat_interleave(sq(x[::2]-x[1::2]),2)


@torch.no_grad()
def assess(m,unit,seed,p,stick,sigma=0.,n=6144):
    r=len(m[0])
    # Match held-out conditions within pairs and keep pairs disjoint.
    gen=torch.Generator(device=unit.device).manual_seed(seed+5200000)
    def common(x):return torch.repeat_interleave(x,2,dim=0)
    i,j,c,q,u,_,t=[common(x) for x in contexts(gen,(r//2,n),unit,p,stick,sigma)]
    ip=common(torch.randint(24,(r//2,n),device=unit.device,generator=gen))
    qp=(unit[ip]@u.unsqueeze(-1)).squeeze(-1)
    def physical(y):return (y.unsqueeze(-2)@unit[j]).squeeze(-2)
    f,h,z=apply(m,i,c,q)
    act=physical(apply(m,i,j+48,q)[0])
    alt=physical(apply(m,ip,j+48,qp)[0])
    orig=apply(m,i,j+24,q)[0]
    swap=physical(apply(m,i,j+48,q,old_bias=ip)[0])
    erased=physical(apply(m,i,j+48,q,offset=False)[0])
    bad,loss=checks(act,u)
    ef=normalize(m[0])
    hpower=sq(ef[:,:,3]) if ef.shape[2]==4 else torch.zeros(r,device=unit.device)
    first=read(h,torch.cat([q,u],-1))
    second=read(z,torch.cat([q,u],-1))
    hidden=agreement(z[...,h.shape[-1]:] if z.shape[-1]>h.shape[-1] else h)
    return dict(risk=sq(f-t),new=sq(act-u),old=sq(orig-q),harm=bad,penalty=loss,
                old_effect=sq(alt-act)*.5,offset=hpower,erased=sq(erased-u),swapped=sq(swap-u),
                scale=sq(h),ageq=first[:,:3].mean(1),ageu=first[:,3:].mean(1),
                endq=second[:,:3].mean(1),endu=second[:,3:].mean(1),
                cka=agreement(h),hidden=hidden,repeat=unroll_paired(f),
                dependence=(act*q).mean((-1,-2)))


def panels(seed,r,device,cond,steps=4500,batch=192,timing=(500,1500)):
    unit=setup(device)
    out=[]
    for name,width,h,b,p,rho in cond:
        varied=.2 if name=='practice' else 0.
        for count,m in fit(seed,r,unit,width,h,b,p,rho,steps,batch,timing,sigma=varied):
            for sigma in ((0.,.20) if count==steps else (0.,)):
                d=assess(m,unit,seed,p,rho,sigma)
                arr=torch.stack(list(d.values()),-1).cpu().numpy()
                assert np.all(np.isfinite(arr))
                for k,z in enumerate(arr):
                    out.append(dict(cohort=seed,fit=k,arm=name,p=p,rho=rho,steps=count,sigma=sigma,
                                    **dict(zip(d,z))))
    return out
