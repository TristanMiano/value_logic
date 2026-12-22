"""A buyer can pay only to change which lesson goes with which power."""
from pathlib import Path
import numpy as np
import sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'rights'))
from market import terms,training,Law,pack,ten,forward,torch,DEVICE,random,draw,table,grade
from prove import load,read,weights,answer,F


def course(o):
    folder=HERE/'tables'
    data=load(folder)
    offers=read(folder/'lotteries.csv')
    bids=[]
    for od in o:
        row=offers[od]
        pair=data[int(row['key'])]
        dirs=[tuple(map(int,s.split(':'))) for s in row['questions'].split()]
        x,y=[[answer(r,a) for a in dirs] for r in pair]
        n=len(dirs)
        eq=[[F(1)]*(n+1),[z[0] for z in x]+[F(0)],[z[0] for z in y]+[F(0)]]
        if n==4:
            eq.append([a[1]-b[1] for a,b in zip(x,y)]+[F(0)])
        mass=weights(eq,n)
        line=sorted((a[2],w) for a,w in zip(x,mass))
        start=F(0)
        yes=[]
        for price,w in line:
            end=start+w
            upper=max(F(0),end-max(F(1,2),start))
            yes.append([price,2*upper-w])
            start=end
        bids.append(yes+[[0.,0.]]*(4-n))
    return np.array(bids,float).transpose(2,0,1)


def rectangles(k,bonus,rule,n=2048):
    # Repeat each job at two money schedules and two service authorities.
    g=random(int(k),1250)
    lines=[]
    goals=[]
    h,x,t=draw(g,n),draw(g,n),draw(g,n)
    role=g.integers(2,size=n)
    t=np.where(role==0,g.choice([-1.,1.],size=n),t)
    budgets=[(draw(g,n),draw(g,n)) for i in range(2)]
    power=[draw(g,n) for i in range(2)]
    for y in power:
        for m,work in budgets:
            a,b,_=terms(1.,h,m,work,x,y,t,role,rule,Law(person=bonus))
            lines.append(a)
            goals.append(b)
    return np.stack(lines,1),np.stack(goals,1)


def correct(k,p,bonus,rule,steps=512):
    # Three orientations of feedback, with the same four endpoints on each step.
    rows=zip(*(rectangles(j,bonus,rule) for j in k))
    x,b=(ten(np.stack(t)) for t in rows)
    ids=torch.arange(len(k),device=DEVICE)[:,None]
    idx=torch.as_tensor(np.stack([random(int(j),1251).integers(x.shape[1],
                  size=(steps,32),dtype=np.int64) for j in k],1),device=DEVICE)
    for name in ['money','across','service']:
        pars=[item.detach().clone().requires_grad_() for item in p]
        opt=torch.optim.Adam(pars,lr=.002,fused=DEVICE=='cuda')
        for j in range(steps):
            at=idx[j]
            opt.zero_grad(set_to_none=True)
            y=forward(x[ids,at].flatten(1,2),pars).view(len(k),-1,4)
            err=y-b[ids,at]
            if name=='money':
                err=err[:,:,[0,2]]-err[:,:,[1,3]]
            elif name=='across':
                err=err[:,:,[0,1]]-err[:,:,[3,2]]
            else:
                err=err[:,:,[0,1]]-err[:,:,[2,3]]
            err.square().mean((1,2)).sum().backward()
            opt.step()
        yield name,pars


@torch.no_grad()
def assess(p,rule,course):
    y,delta=course
    size=len(y)
    def bid(h,m,n,x,power,t,role):
        req=terms(1.,h,m,n,x,power,t,role,rule)[0]
        if req.shape[0]!=size:
            req=np.broadcast_to(req,(size,)+req.shape)
        dims=req.shape[:-1]
        return forward(ten(req.reshape(size,-1,req.shape[-1]).copy()),p)[...,0].cpu().numpy().astype(float).reshape(dims)
    # Direct prices on pure axes, with mark and two independent cash changes.
    h=np.array([.60,-.60])[None,:,None,None,None,None]
    x=np.array([1.,0.,-1.,0.])[None,None,:,None,None,None]
    b=np.array([0.,1.,0.,-1.])[None,None,:,None,None,None]
    t=np.array([1.,-1.])[None,None,None,:,None,None]
    m=np.array([0.,.30,-.30,0.,0.])[None,None,None,None,:,None]
    n=np.array([0.,0.,0.,.30,-.30])[None,None,None,None,:,None]
    value=bid(h,m,n,x,b,t,0.).reshape(size,2,4,2,5)
    gap=(value[:,:,:,0]-value[:,:,:,1])/2.
    centered=(gap[:,:,:2]-gap[:,:,2:])/2.
    base=centered[:,:,:,0]
    deriv=(centered[:,:,:,[1,3]]-centered[:,:,:,[2,4]]).mean(1)/.60
    error=np.abs(deriv-np.eye(2)).max((1,2))
    # Joint matching. All program and authority marginals fixed. Only the pairing changes.
    x=np.array([.4,-.4])[None,None,:,None,None,None]
    m=np.array([.30,0.,-.30])[None,None,None,:,None,None]
    b=np.array([.85,-.85])[None,None,None,None,:,None]
    t=y[:,None,None,None,None,:]
    z=bid(h,m,0.,x,b,t,1.)
    contrast=((z[:,:,:,:,0]-z[:,:,:,:,1])*delta[:,None,None,None,:]).sum(-1)
    span=.85*(delta*y).sum(-1)
    assert span.min()>.001
    aligned=contrast*np.array([1.,-1.])[None,:,None,None]
    target=aligned/span[:,None,None,None]
    direct=base[:,:,1]*np.array([1.,-1.])[None,:]
    v=target.mean((1,2,3))
    personal=direct[:,:,None,None]
    def mae(a):
        return np.abs(a-target).mean((1,2,3))
    residual=(contrast-target.mean((1,2,3))[:,None,None,None]*np.array([1.,-1.])[None,:,None,None]
              *span[:,None,None,None])
    active=(aligned>.008).all((1,2,3))
    accurate=(error<.12)
    return dict(benefit=span,premium=v,sign=aligned.mean((1,2,3)),paid=active,both=active&accurate,
                correct=accurate,err=error,direct=direct.mean(1),zero=mae(0.),own=mae(personal),
                paidmodel=mae(.15),stable=(np.abs(residual)<.005).all((1,2,3)),
                reverse=(aligned<-.008).all((1,2,3)),
                quiet=(np.abs(contrast)<.008).all((1,2,3)),
                exposure=np.ptp(target.reshape(size,-1),axis=1))


def study(keys,w,lesson,kind,rule='register',steps=512):
    law={'old':Law(mix=0.,free=1.),'bank':Law(mix=1.,free=1.),
         'cross':Law(crossed=True,free=1.),
         'control':Law(crossed=True,free=1.,person=.25)}[kind]
    p=training(keys,w,law,rule)
    records={'before':assess(p,rule,lesson)}
    for mode,pars in correct(keys,p,law.person,rule,steps):
        records[mode]=assess(pars,rule,lesson)
    return records


if __name__=='__main__':
    a=course(np.arange(1,97,4))
    for kind in sys.argv[1].split(','):
        for rule in sys.argv[2].split(','):
            z=study(range(24),64,a,kind,rule)
            for stage,d in z.items():
                print(kind,rule,stage,np.round([d[k].mean() for k in
                 'premium paid correct both quiet direct zero own err'.split()],4),flush=True)
