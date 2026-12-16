"""Opportunity frequency and stakes, then attribution of held-out gains by offer."""
import sys
from pathlib import Path
import numpy as np
from contracts import save
from guard import disjoint,train,cap,read
from trace import path,snapshots
from panel import game,pairs,neural,split

DRAWS=dict(lines=(101,24),count=(101,24),gravity=(501,48),connect=(501,48))
TOL=1e-10


def ceiling(name):
    g,_,_,z=game(name)
    i,j,w=pairs(g,g.choice)
    a,b=(z[i,:2]-z[j,:2]).T
    c=.5*(a-b)
    f=.5*(a+b)
    assert np.array_equal((np.abs(f)-np.abs(c))>TOL,a*b>TOL)
    for p in (0,.05,.1,.125,.2,.25,.3,.375,.4,.45,.49,.5):
        r=(1-2*p)*f
        gap=np.abs(r)-np.abs(c)
        opt=.25*w@(np.abs(c+r)+np.abs(r-c))
        opposed=.5*w@np.abs(c)
        gain=.5*w@gap.clip(0.)
        np.testing.assert_allclose(gain,opt-opposed,atol=1e-11)
        yield dict(game=name,p=p,offers=len(w),number=int((gap>TOL).sum()),mass=w@(gap>TOL),
                   value=gain,full=opt,opposite=opposed,center=.5*w@np.abs(c),
                   flexible=.5*w@np.abs(r),zero=w@(np.abs(gap)<TOL))


def account(name,seed,q):
    g,_,_,z=game(name)
    y=z[:,:2]
    _,s,_,test=split(g,seed)
    i,j,w=pairs(g,test)
    uv=y[i]-y[j]
    c=.5*(uv[:,0]-uv[:,1])
    f=uv.mean(1)
    g1=q[i,:2]-q[j,:2]
    raw_agree=(g1[:,0]*g1[:,1]>0)
    measure=w@raw_agree
    changes=[]
    for sig,cal in enumerate(disjoint(g,seed,s)):
        # The same-end replica only enters a separate diagnostic in guard.
        # It does not affect the three rules being checked here.
        betas=train(y,q,q,sig,pairs(g,cal))[np.array([0,2,3])][:,[0,1,3]]
        x=np.column_stack([g1[:,[sig,1-sig]],f])
        h,b,v=(x@betas.T).T
        priority=cap(w,-np.abs(b),measure)
        h,b,v=np.sign(np.stack([h,b,v]).round(10))
        changes.append(np.stack([h,b,v,b+raw_agree*(v-b),b+priority*(v-b)]))
    a,b=changes
    middle=(a-b)*c*.25
    power=(a+b)*f*.25
    flags=[(np.abs(f)>np.abs(c)+TOL),(np.abs(f)<np.abs(c)-TOL),
           (np.abs(np.abs(f)-np.abs(c))<=TOL) & (np.abs(f)>TOL),
           np.maximum(np.abs(c),np.abs(f))<=TOL]
    assert np.all(np.sum(flags,0)==1)
    for key,idx in zip(("strict","conflict","one_tie","two_ties","all"),[*flags,np.ones(len(w))]):
        v=w*idx
        m=middle@v
        p=power@v
        net=m+p
        yield dict(mass=v.sum(),kind=key,house=net[0],pooled=net[1],guard=net[2],
                   pooling=net[1]-net[0],center=m[1]-m[0],power=p[1]-p[0],
                   verify=net[2]-net[1],verify_c=m[2]-m[1],verify_f=p[2]-p[1],
                   agree=net[3]-net[1],margin=net[4]-net[1],
                   attainable=.5*v@np.maximum(np.abs(f),np.abs(c)),
                   common=.5*v@(np.abs(f)-np.abs(c)).clip(0))


def write(src,name,first,count):
    g,_,_,z=game(name)
    for seed in range(first,first+count):
        f=path(src/"attribution",name,32,"audit",seed)
        if f.exists():
            continue
        if name in ("lines","count"):
            q=next(x for t,x in snapshots(src/"trace",name,32,"original",seed) if t==400)[:,:2]
        else:
            q=neural(g,seed,split(g,seed)[0],z,32,400)[0][:,:2]
        obs=list(account(name,seed,q))
        d=read(src,name,32,seed,1)
        for j,k in enumerate(["house","pooled","guard"]):
            np.testing.assert_allclose(obs[-1][k],d["t_gain"][0,:,[0,2,3][j]].mean(),atol=1e-9)
        for i,r in [(1,"agree"),(5,"margin")]:
            np.testing.assert_allclose(obs[-1][r],d["t_review"][0,:,i].mean(),atol=1e-9)
        f.parent.mkdir(exist_ok=True,parents=True)
        tmp=f.with_suffix(".new.npz")
        np.savez(tmp,**{k:np.array([r[k] for r in obs]) for k in obs[0]})
        tmp.replace(f)
        print(name,seed,flush=True)


def report(src,dest):
    data,rows=[],[]
    for name,(start,n) in DRAWS.items():
        data+=list(ceiling(name))
        seq=[]
        for i in range(start,start+n):
            with np.load(path(src/"attribution",name,32,"audit",i)) as z:
                seq.append(dict(z))
        for j,k in enumerate(seq[0]["kind"]):
            obs={v:np.mean([d[v][j] for d in seq]) for v in seq[0] if v!="kind"}
            rows.append(dict(game=name,subset=k,**obs))
    save(dest/"ceiling.csv",data)
    save(dest/"groups.csv",rows)


if __name__=="__main__":
    if sys.argv[1]=="run":
        write(Path(sys.argv[2]),sys.argv[3],*map(int,sys.argv[4:]))
    else:
        report(Path(sys.argv[2]),Path(sys.argv[3]))
