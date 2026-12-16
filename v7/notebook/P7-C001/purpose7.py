"""Buy a representation under uncertainty about future purposes. Development and transfer."""
from pathlib import Path
import sys,time
import numpy as np
from panel import (Game,stream,split,neural,TEACH,reader,predict,pairs,votes,
                   NAMES,teachers,lru_cache)
from prizes import students,interact,EXAM
from valuation import save

BLOCKS=("opening","final","scores")
DIRECT=("bias","raw","random","local","facts","both")
C=6
T=12
V=C+3*T
LEVELS=(16,64,160,512)
AXES=("outcome","center","adjacent","threat")+EXAM
K=len(AXES)
REGIMES=("chance","control")


def named(g,labels):
    if g.name in NAMES[:4]:return tuple(TEACH)
    return tuple(labels[:8]+list(TEACH[-4:]))


@lru_cache(maxsize=2)
def source(name):
    g=Game(name)
    allreward,labels=teachers(g)
    keys=named(g,labels)
    reward=allreward[:,[labels.index(k) for k in keys]]
    opt=g.solve(reward)[0]
    return g,reward,opt,keys


def tasks(g,reward,opt,seed):
    beneficiaries=students(g,7000+seed,k=1)
    pool=np.column_stack((reward[:,:8],beneficiaries))
    chance=g.solve(pool,uniform=True)[0]
    np.testing.assert_allclose(chance[:,::2],-chance[:,1::2],atol=1e-12)
    active=np.column_stack([opt[:,:8],g.solve(beneficiaries)[0]])
    return np.column_stack((chance,active))


def build(name,seed,w=32,steps=400):
    g,r,opt,keys=source(name)
    labels=tasks(g,r,opt,seed)
    tr,read,mkt,tst=split(g,seed)
    q,h,l,init=neural(g,seed,tr,opt,w,steps)
    # No hidden action flags in score reports; unoffered moves are filled with zero.
    score=g.scatter(q).transpose(2,0,1)
    obs=g.raw
    extra=interact(g,g.X)
    free=[np.empty((len(obs),0)),obs,init,np.hstack([obs,extra]),
          np.hstack([obs,g.M0]),np.hstack([obs,extra,g.M0])]
    features=free+[*h,*l,*score]
    assert len(features)==V
    ids=stream(name,seed,2,0).permutation(read)
    return g,keys,ids,labels,(mkt,tst),features,q


def size(name):
    return LEVELS if name in NAMES[:4] else LEVELS[:3]


def path(work,name,seed,w):
    return work/"purposes"/f"{name}_{seed}_{w}.npz"


def signs(z):
    return np.sign(np.round(z,10))


def grade(a,b,weight,values,est):
    y=(values[a]-values[b])/2
    e=(est[a]-est[b])/2
    return np.stack([weight@(y*signs(e)),weight@((e-y)**2)])


def fit(work,name,seed,w):
    g,keys,read,label,pools,features,q=build(name,seed,w)
    tr=[pairs(g,o) for o in pools]
    levels=size(name)
    assert len(read)>=max(levels)
    values=np.empty((len(levels),2,2,V,label.shape[1]))
    best=np.stack([mass@abs(label[a]-label[b])/2 for a,b,mass in tr])
    for k,n in enumerate(levels):
        ids=read[:n]
        for j,h in enumerate(features):
            p=predict(g,h,reader(g,h,ids,label))
            values[k,:,:,j]=np.stack([grade(a,b,c,label,p) for a,b,c in tr])
    assert np.isfinite(values).all()
    assert np.all(np.abs(values[:,:,0])<=best[None,:,None,:]+1.e-8)
    np.testing.assert_allclose(values[...,0:2*K:2],values[...,1:2*K:2],atol=1e-9)
    f=path(work,name,seed,w)
    f.parent.mkdir(exist_ok=True,parents=True)
    np.savez_compressed(f,values=values,best=best,keys=keys,n=levels,width=w,
                        counts=list(map(len,(read,*pools))))


def jobs(work,name,w,first,last):
    for seed in range(first,last):
        start=time.monotonic()
        fit(work,name,seed,w)
        print(name,seed,round(time.monotonic()-start,2),flush=True)


if __name__=="__main__":
    jobs(Path(sys.argv[1]),sys.argv[2],*map(int,sys.argv[3:]))
