"""One exchange after a legal offer, before play continues. Paired new boards."""
from pathlib import Path
import sys
import numpy as np
from numba import njit
from games import sample,keys
from disc import setup,emit,finish
from prizes import board_summary,schedules,beneficiaries,targets,BASIS
from schools import SEEN,FUTURE,STATES,TRAIN

ROUNDS=7
LABELS=('victory','defeat','margin','swing','border')
GRADES=('normal','exchange')


def slots(n,k):
    i,j=np.indices((n,n))
    d=np.minimum(i,n-1-i)
    w=np.minimum(j,n-1-j)
    corners=np.flatnonzero((d==0)&(w==0))
    valid=np.flatnonzero((d>0)&(w>0)&(np.minimum(d,w)<n//2-1))
    rng=np.random.default_rng([7921,k,n])
    special=rng.choice(valid,4,replace=False)
    source=np.arange(n*n)
    source[corners],source[special]=special,corners
    return corners,special,source


@njit(cache=True)
def replay(x,y,flip,rounds,seed):
    np.random.seed(seed)
    count,_,n,_=y.shape
    w=n+2
    b,dirs=setup(n)
    scratch=np.empty(len(b),np.int16)
    start=np.zeros_like(scratch)
    moves=np.empty(n*n,np.int32)
    z=np.empty((count,2,rounds,n,n),np.int8)
    t=np.zeros((count,2,rounds,8),np.int32)
    for j in range(count):
        for a in range(2):
            total=0
            for h in range(n*n):
                u,v=flip[h]//n,flip[h]%n
                pos=(h//n+1)*w+h%n+1
                b[pos]=y[j,a,u,v]
                start[pos]=int(b[pos]==1 and x[j,u,v]==-1)
                total+=start[pos]
            assert total>0
            for m in range(rounds):
                state=b.copy()
                scratch[:]=start
                score=t[j,a,m]
                score[1]=score[2]=score[4]=total
                score[3]=score[5]=1
                finish(state,-1,dirs,moves,0,0,scratch,score)
                emit(state,z[j,a,m],w,1)
    return z,t


def labels(z,t):
    gap=z.sum((-1,-2))
    edge=z[...,0,:].sum(-1)+z[...,-1,:].sum(-1)+z[...,1:-1,0].sum(-1)+z[...,1:-1,-1].sum(-1)
    return np.stack([np.sign(gap),-np.sign(gap),gap,t[...,7],edge],axis=-1).mean(2).astype('f')


def make(work,n,k):
    dest=work/'tunnel'/str(n)/str(k)
    dest.mkdir(exist_ok=True,parents=True)
    corners,anchors,flip=slots(n,k)
    seeds=np.random.SeedSequence([184711,n,k]).generate_state(2*(1+ROUNDS))
    schedule=schedules(n,k,12,trial=118849)
    blocked=set()
    for j in range(-1,ROUNDS):
        count,reps=(STATES,16) if j<0 else (TRAIN,4)
        x,a,y,z,t,_=sample(n,count+256,reps,3,int(n*n*.64),int(seeds[2*(j+1)]))
        seen=blocked if j<0 else blocked.copy()
        legal=np.column_stack([keys(x),keys(y).reshape(-1,2)])
        ix=[]
        for row,pos in enumerate(legal.tolist()):
            if seen.isdisjoint(pos):
                seen.update(pos)
                ix.append(row)
            if len(ix)==count:
                break
        assert len(ix)==count
        x,a,y,z,t=x[ix],a[ix],y[ix],z[ix],t[ix]
        other,path=replay(x,y,flip,reps,int(seeds[2*(j+1)+1]))
        goal=np.concatenate([labels(z,t),labels(other,path)],-1)
        if j>=0:
            np.savez(dest/f'bank{j}.npz',y=y,goal=goal)
        else:
            cash=[]
            for q,u in ((z,t),(other,path)):
                units=beneficiaries(q[:SEEN],u[:SEEN],schedule)
                cash.append(targets(q,u,schedule,units)[:,:,:96])
            np.savez(dest/'probe.npz',x=x,a=a,y=y,goal=goal,cash=cash,flip=flip,
                     corners=corners,anchors=anchors)


if __name__=='__main__':
    import time
    for job in map(int,sys.argv[2:]):
        s=time.perf_counter()
        make(Path(sys.argv[1]),*divmod(job,1000))
        print(job,round(time.perf_counter()-s,1),flush=True)
