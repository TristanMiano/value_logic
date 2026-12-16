"""Enumerate response to every paid lesson history for the same student."""
from pathlib import Path
import sys,time
import numpy as np
from purpose7 import build,reader,predict,pairs,K,stream,signs,NAMES

TASKS=(0,3,4,10)
SIZES=((32,128,512),(16,64,160))
STAGES=3
B=8
WEIGHT=.75


def path(work,name,seed):
    return work/"courses"/f"{name}_{seed}.npz"


def panel(name,seed):
    g,keys,read,full,pools,views,q=build(name,seed)
    cols=(2*K+np.array(TASKS)[:,None]*2+np.arange(2)).ravel()
    y=full[:,cols]
    tr=[pairs(g,ids) for ids in pools]
    h=[views[1],views[5],*g.scatter(q[:,[0,1,6,7]]).transpose(2,0,1)]
    return g,y,h,tr,read


def grade(q,l,r,coefficient):
    val=signs(q[l]-q[r])
    return (val*coefficient[:,None,:]).sum(0)


def markets(name,seed,tr,y):
    left,right,p=tr[0]
    rng=stream(name,seed,421)
    trials=rng.choice(len(p),128,p=p)
    exams=list(tr)
    for n in (32,128):
        t=trials[:n]
        exams.append((left[t],right[t],np.full(n,1/n)))
    return [(l,r,(y[l]-y[r])*w[:,None]/2) for l,r,w in exams]


def fit(work,name,seed):
    g,y,h,tr,read=panel(name,seed)
    sizes=SIZES[int(name not in NAMES[:4])]
    tests=markets(name,seed,tr,y)
    # Carry each earlier estimate forward, along with the option to do nothing.
    value=np.zeros((len(y),1,len(y.T)))
    allrows=[]
    for i,n in enumerate(sizes):
        ids=read[:n]
        assert len(ids)==n
        previous=value
        new=np.empty((len(value),value.shape[1]*B,y.shape[1])) if i+1<STAGES else None
        resid=(y[:,None,:]-value).reshape(len(y),-1)
        stage=np.empty((len(tests),value.shape[1]*B,y.shape[1]))
        for j in range(B):
            if j==0:pred=previous
            elif j==7:pred=blend
            else:
                f=h[j-1]
                theta=reader(g,f,ids,resid)
                pred=predict(g,f,theta).reshape(previous.shape)
                pred*=WEIGHT
                pred+=previous
                if j==3:blend=.5*pred
                if j==4:blend+=.5*pred
            for r,exam in enumerate(tests):
                stage[r,j::B]=grade(pred,*exam)
            if new is not None:new[:,j::B]=pred
        allrows.append(stage)
        value=new
    flat=[]
    for i,data in enumerate(allrows):
        flat.append(np.repeat(data,B**(2-i),axis=1))
    scores=np.stack(flat,axis=0)
    assert scores.shape==(3,4,B**3,2*len(TASKS))
    best=np.stack([abs(x).sum(0) for _,_,x in tests])
    assert (abs(scores)<=best[None,:,None,:]+1.e-9).all()
    assert (scores[:,:,0]==0).all()
    dest=path(work,name,seed)
    dest.parent.mkdir(exist_ok=True,parents=True)
    np.savez_compressed(dest,scores=scores,best=best,n=sizes)


if __name__=="__main__":
    work,name=Path(sys.argv[1]),sys.argv[2]
    for i in range(*map(int,sys.argv[3:5])):
        start=time.monotonic()
        fit(work,name,i)
        print(name,i,round(time.monotonic()-start,3),flush=True)
