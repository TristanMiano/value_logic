"""Extra true records before or during a stream of decisions."""
import sys
from pathlib import Path
import numpy as np
from transfer7 import COUNT,BATCH,OFF,N,P,COST,ETA,premium,Y,trials,update

TIMES=dict(start=[0],three=[0]*3,wait=[32]*3,late=[256]*3,
           spread=[0,32,256],log=[2**i-1 for i in range(10)],
           square=[i*i-1 for i in range(1,23)])
TYPES=("exception","known","random","balanced")
CASES=[("none","none")]+[(k,j) for k in TYPES for j in TIMES]
LENSES=("adam","full","pair")


def history(off,s):
    g=np.random.default_rng([45751,off,s])
    z=(g.random((N,COUNT))<P).astype(int)
    sample=2*g.integers(2,size=(22,COUNT))+(g.random((22,COUNT))<P)
    order=g.random((6,COUNT,4)).argsort(axis=2).transpose(0,2,1).reshape(24,COUNT)
    keys=dict(random=sample,balanced=order,known=np.full_like(order,3),
              exception=np.full_like(order,1))
    return z,keys


def schedule(z,keys,kind,mode):
    time=TIMES.get(mode,[])
    for i in range(len(z)+1):
        for j,t in enumerate(time):
            if t==i:yield False,keys[kind][j]
        yield True,z[i] if i<len(z) else None


def roll(m,state,raw,k,z,keys,kind,mode,lens):
    if lens=="adam":
        m.reset(state)
        eye=m.lib.eye(4)*BATCH
    u=raw.copy()
    if lens!="adam":
        u[:,[0,3]]=Y[[0,3]]
        if lens=="pair":
            k=k.copy()
            k[:,:2,:]=np.eye(4)[:2]
            k[:,:,:2]=np.eye(4)[:,:2]
    actions=[]
    for regular,item in schedule(z,keys,kind,mode):
        if regular:
            if lens=="adam":u=m.pred().detach().numpy().astype(float)
            action=premium(u,P)>COST
            actions.append(action)
            if item is None:break
            idx=2*action+item
        else:idx=item
        if lens=="adam":m.update(eye[m.lib.tensor(idx,dtype=m.lib.long)])
        else:u=update(u,k,idx//2,idx%2,ETA)
    assert np.isfinite(u).all() and len(actions)==N+1
    return np.stack(actions,axis=1)


def path(work,off,s):
    return work/"ends"/f"schedule_{off}_{s}.npz"


def fit(work,off,s):
    m,u,k,h,_=trials(off,32)
    state=m.state()
    z,keys=history(off,s)
    result={}
    for lens in LENSES:
        result[lens]=np.stack([roll(m,state,u,k,z,keys,*case,lens) for case in CASES])
    np.savez_compressed(path(work,off,s),raw=u,**result)


if __name__=="__main__":
    fit(Path(sys.argv[1]),*map(int,sys.argv[2:]))
