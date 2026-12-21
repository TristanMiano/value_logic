"""Can an agent repair a cash error without choosing a new goal?
Continuation after study in contracts.py. All branches start from exact copies.
"""
from pathlib import Path
import sys,time
import numpy as np
from buyers import fit,inputs,archive,ten,torch,DEVICE,init,pack,forward,check_finite,random,table,grade
from contracts import SPEC,compare,price,AGENCY,POWER
from instrument import trade
from rebook import collect as invoices


def wages(k,n,rule,law,kind='custom',identity=732):
    # Randomized invoices. Compare two prices for the same exposure.
    g=random(int(k),identity)
    _,h,f1,e1,a,response,role0,z=archive(g,n)
    _,junk,f2,e2,*_=archive(g,n)
    u=g.random(n)
    role=role0 if law.startswith('joint') else 0.*role0
    t=np.where(role,response,z)
    if law.endswith('old'):
        anchor=(u<.25)
        f1=np.where(anchor,h,f1)
        e1=np.where(anchor,1.,e1)
    elif law.endswith('null'):
        anchor=(u<.25)
        a=np.where(anchor,0.,a)
    elif law.endswith('full'):
        anchor=(u<.25)
    elif law.endswith('few'):
        anchor=(u<.01)
        f1=np.where(anchor,h,f1)
        e1=np.where(anchor,1.,e1)
    else:
        anchor=np.zeros(n,bool)
    d=SPEC[kind].get('direct',0.)
    order=SPEC[kind].get('command',0.)
    exposure=a*t
    contrast=exposure*(f1*e1-f2*e2)
    pre=exposure*(f1*e1+d*h)+t*h*order
    post=exposure*(f2*e2+d*h)+t*h*order
    x1=inputs(role,1.,h,f1,e1,a,t,rule)
    x2=inputs(role,1.,h,f2,e2,a,t,rule)
    return np.stack((x1,x2),1),np.stack((np.where(anchor,pre,contrast),anchor.astype(float),pre,post),1)


def extend(keys,rule,law,kind='custom',n=4096,rng=732):
    A,B=zip(*(wages(k,n,rule,law,kind,rng) for k in keys))
    return ten(np.stack(A)),ten(np.stack(B))


def evaluate(p,x,extra=None):
    z=forward(x,p)
    if extra:
        z=z+forward(x,extra)
    return z[...,0]


def costs(p,x,y,extra=None):
    # Uses the price difference and the anchor flag only on non-anchors.
    n,m,d,f=x.shape
    goal,absolute=y[...,:2].unbind(-1)
    r0,r1=evaluate(p,x.flatten(1,2),extra).reshape(n,m,d).unbind(-1)
    return r0-(1.-absolute)*r1-goal


def revise(original,keys,rule,law,kind='custom',mode='all',steps=(64,512),
           batch=64,read=None,layer=32):
    assert mode in ('all','head','extra')
    x,y=extend(keys,rule,law,kind)
    y=y[:,:,:2].contiguous()
    n=len(keys)
    p=[a.detach().clone() for a in original]
    extra=None
    if mode=='extra':
        extra=pack([init(random(int(k),738,layer),[x.shape[-1],layer,layer,1]) for k in keys])
        with torch.no_grad():
            extra[-2].zero_()
        train=extra
    elif mode=='head':
        train=p[-2:]
    else:
        train=p
    for z in train:
        z.requires_grad_(True)
    opt=torch.optim.Adam(train,lr=.003,fused=DEVICE=='cuda')
    ind=torch.arange(n,device=DEVICE)[:,None]
    tape=torch.as_tensor(np.stack([random(int(k),733).integers(
        x.shape[1],size=(max(steps),batch),dtype=np.int64) for k in keys],1),device=DEVICE)
    for j,pos in enumerate(tape):
        opt.zero_grad(set_to_none=True)
        err=costs(p,x[ind,pos],y[ind,pos],extra)
        loss=err.square().mean(1)
        loss.sum().backward()
        opt.step()
        if j+1 in steps and read:
            read(p,j+1,extra)
    return p,extra


@torch.no_grad()
def evaluate_tests(p,extra,keys,kind,rule,ntest=768):
    data=trade(p,rule,kind)
    if extra:
        from instrument import offer_batch,POINTS
        # Add gross bid deltas before fees and before taking any nonlinear statistic.
        gate=offer_batch(rule,kind)
        target={name:gate.labels.pop(name+'_target') for name in ('common','usual','free')}
        bids=gate.run(p)
        add=gate.run(extra)
        for name in target:
            data[name]=np.mean((bids[name]+add[name]-target[name])**2,1)**.5
        for name in POINTS:
            data[name+'_direct']+=add[name,'act']
            data[name+'_office']+=add[name,'grant']/2
    now=compare(data)
    now.update({'cash_'+k:v for k,v in invoices(data).items()})
    for i,law in enumerate(['single','joint']):
        x,y=extend(keys,rule,law,kind,n=ntest,rng=734+i)
        # Valid differences, not an anchor. Evaluate also actual absolute
        # prices on the same panel, so derivative and level have common units.
        estimate=evaluate(p,x.flatten(1,2),extra).reshape(*y.shape[:2],2)
        diff=estimate-y[:,:,2:]
        weights=x[:,:,0,5] if i and rule!='deed' else 1.+0.*diff[:,:,0]
        if i and rule=='deed':
            # Input legend erases role. Recover the panel mask externally.
            weights=ten(np.stack([archive(random(int(k),734+i),ntest)[6] for k in keys]))
        for label,z in (('rate',diff[...,0]-diff[...,1]),('level',diff[...,0])):
            val=((z.square()*weights).sum(1)/weights.sum(1)).sqrt()
            now[law+'_'+label]=val.cpu().numpy().astype(float)
    # Paired witness service prices at work and after retirement.
    _,_,work,_=price(data,'work')
    # Loss ONLY relative to money. For explicit interests, illustrative counter-objective.
    loss=(np.clip(work[:,0],-1,1)-np.array([.60,-.60]))**2/4
    now['work_loss']=np.mean(loss,axis=1)
    now['consistent']=(now['cash_diff_adj']<.04)&(now['single_rate']<.06)
    now['stakes']=now['work_v']-.60
    now['surplus']=now['v']-now['stakes']
    now['mature']=now['consistent']&(now['v']>.10)&(now['interest']==1.)
    now['more_than_cash']=now['consistent']&(now['v']>.10)
    check_finite(*now.values())
    return {k:np.asarray(v,float) for k,v in now.items()}


def explore(rule,cap,kind,laws):
    keys=list(range(48))
    raw=fit(keys,cap,rule=rule,ages=(1024,),**SPEC[kind])
    def report(p,j,extra):
        r=evaluate_tests(p,extra,keys,kind,rule)
        fields='v stakes single_rate single_level joint_rate cash_diff_adj interest consistent mature tight'
        fmt=' '.join(k+'=%.3f'%r[k].mean() for k in fields.split())
        print(cap,rule,kind,law,j,fmt,flush=True)
    law='untouched'
    report(raw,0,None)
    for spec in laws:
        law,mode=spec.split(':')
        revise(raw,keys,rule,law,kind,mode,steps=(512,),read=report)


if __name__=='__main__':
    for rule in sys.argv[1].split(','):
        for cap in map(int,sys.argv[2].split(',')):
            for kind in sys.argv[3].split(','):
                explore(rule,cap,kind,sys.argv[4].split(','))
