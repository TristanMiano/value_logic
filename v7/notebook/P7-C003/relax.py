"""Reopen every old quote in the learned cohort. P7-C003 · Codex (GPT-6)."""
from pathlib import Path
from functools import lru_cache
import numpy as np
import sys
from cones import FOUNDER,WRONG,projection,weights
from passage_fit import load
from measure import table


def initial(work):
    u,m=load(work,2)
    # Restore an exactly regular frame in double precision.
    u=u.astype(float)
    angles=np.arctan2(u[:,0,1],u[:,0,0])
    a=angles[:,None]+np.arange(3)*2*np.pi/3
    frame=np.stack([np.cos(a),np.sin(a)],axis=2)
    w=m.w.detach().numpy().astype(float)
    w-=w.mean(2,keepdims=True)
    z=(frame@w)
    rim=abs(z).mean(2)
    edges=.5*abs(np.roll(z,1,axis=1)-np.roll(z,-1,axis=1)).mean(2)
    return np.column_stack([rim,edges,z.max(1).mean(1),-z.min(1).mean(1)])


def runs(x0,f,lam,delay,length,rounds=48):
    x=x0.copy()
    wrong=x[:,-2]<x[:,-1]
    move=np.full(len(x),rounds+1)
    ties=0.
    margin=1.e5
    dev=0.
    compress=np.zeros(len(x),bool)
    for j in range(rounds):
        t=(1.-lam)*x+lam*FOUNDER
        if delay<=j<delay+length:
            y=t
        else:
            y,mine,g,cap=projection(t,f)
            if j!=delay+length or length==0:
                assert (mine-((x-t)**2@weights(f))).max()<1.e-9
            ties=max(ties,g)
            margin=min(margin,cap)
        dev=max(dev,np.abs(y[:,0:6]-x0[:,0:6]).max())
        move[(move>rounds)&(y[:,-2]>y[:,-1])]=j+1
        if j==delay+length:
            compress=(y[:,-2]>y[:,-1])
        x=y
    align=x[:,-2]>x[:,-1]
    e=((x-FOUNDER)**2@weights(f))
    return dict(binary=f,lambda_=lam,delay=delay,length=length,days=rounds,n=len(x),wrong=int(wrong.sum()),
        initial=np.sqrt(((x0-FOUNDER)**2@weights(f)).max()),settled=align[wrong].mean(),
        compressed=compress[wrong].mean(),lost=(~align[~wrong]).mean(),
        first=np.median(move[wrong]),legacy=dev,regret=e.mean(),gap=ties,cap=margin)


TAGS=[(.95,.2,i,1) for i in range(13)]
TAGS+=[(.95,.2,0,j) for j in [0,2,3,4,5]]
TAGS+=[(f,.2,0,k) for f in [.25,.75,.9,.928,.929,.99] for k in [0,3]]
TAGS+=[(.95,p,0,0) for p in [.05,.1,.3,.4,.5]]


def run(work,indices):
    if indices:
        x=initial(work)
        for j in indices:
            a=runs(x,*TAGS[j])
            np.savez(work/f'relax_{j}.npz',**a)
            print(j,round(a['settled'],5),flush=True)
    else:
        rows=[]
        for j in range(len(TAGS)):
            with np.load(work/f'relax_{j}.npz') as f:
                rows.append({k:f[k].item() for k in f})
        table(work,'relax',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]),list(map(int,sys.argv[2:])))
