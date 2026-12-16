"""Follow two early experiences into the same future, including optimizer exchanges."""
from pathlib import Path
import sys
import numpy as np
from memory7 import tapes,path
from transfer7 import COUNT,BATCH,trials,P,COST,premium


def file(work,off):
    return work/"ends"/f"carry_{off}.npz"


def follow(m,state,z,prime=None):
    m.reset(state)
    eye=m.lib.eye(4)*BATCH
    if prime is not None:
        for _ in range(3):m.update(eye[prime].repeat(COUNT,1))
    a=[]
    for j in range(len(z)+1):
        v=m.pred().detach().numpy().astype(float)
        a.append(premium(v,P)>COST)
        if j==len(z):break
        m.update(eye[m.lib.tensor(2*a[-1]+z[j],dtype=m.lib.long)])
    assert np.isfinite(v).all()
    return np.stack(a,axis=1),m.state()


def fit(work,off):
    m,_,_,_,_=trials(off,32)
    state=m.state()
    clock=tapes(off)
    with np.load(path(work,32,off)) as r:arr=r["a"]
    new=np.random.default_rng([789341,off])
    outcomes=[]
    swap=[]
    recover=[]
    for i in range(4):
        z=clock[2*i:2*i+2]
        later=z[1,32:]
        tail=(new.random((3584,COUNT))<P).astype(int)
        early=[follow(m,state,j[:32]) for j in z]
        for j,(_,kj) in enumerate(early):
            a,k=follow(m,kj,later)
            np.testing.assert_array_equal(a,arr[i,(3,1)[j],:,32:])
            out,_=follow(m,k,tail)
            outcomes.append(np.hstack([a,out[:,1:]]))
            swap.append(follow(m,(kj[0],early[1-j][1][1]),later)[0])
            for r in (1,3):
                recover.append(follow(m,k,tail[:512],r)[0])
    np.savez_compressed(file(work,off),a=np.stack(outcomes),b=np.stack(swap),
                        c=np.stack(recover))


if __name__=="__main__":
    fit(Path(sys.argv[1]),int(sys.argv[2]))
