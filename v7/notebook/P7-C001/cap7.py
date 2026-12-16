"""Widening early or late teaching. Shared offers isolate variation in the inherited estimate."""
import sys,time
from pathlib import Path
from itertools import product
import numpy as np
from erase7 import (source,split,stream,neural,pairs,interact,update,reward,A,B,C,N,SIZES)

ARMS=("small","wide","long","short","given32","given96")
FITS=((32,400),(96,400),(32,1600),(96,52))
START=7401
SAMPLES=64


def where(work,k):
    return work/"varied"/f"{k}.npz"


def paths(n):
    allact=np.array(list(product(range(n),repeat=2)))
    fees=.005*(((allact>=3)*1+(allact==7)).sum(1))
    return allact,fees


def advance(g,read,h,y,prior):
    result=[]
    for j,v in enumerate(h):
        if j==0:out=prior
        elif j==7:out=.5*(result[3]+result[4])
        else:out=update(g,y,prior,read,v)
        result.append(out)
    return np.stack(result,axis=-2)


def track(g,y,read,h,tests,earlier):
    a,b,c=SIZES[0]
    init=np.zeros_like(y)
    start=np.stack([update(g,y,init,read[:a],z) for z in earlier]+[init],axis=1)
    # Initial benefit, kept estimate(s), then a common reset.
    first=np.stack([reward(y,start,t) for t in tests],axis=1)
    stage=advance(g,read[:b],h,y,start)
    second=advance(g,read[:c],h,y,stage)
    arms=len(earlier)+1
    k=len(h)
    def returns(f):
        return np.stack([reward(y,f.reshape(len(y),-1,2),t) for t in tests],axis=0)
    scores=returns(stage).reshape(2,arms,k,1,2)+returns(second).reshape(2,arms,k,k,2)
    scores=scores.reshape(2,arms,k*k,2)
    np.testing.assert_allclose(scores[:,:,0],2*first.transpose(1,0,2),atol=1.e-10)
    outputs=[]
    for i in range(arms-1):
        outputs.append((first[i],scores[:,[i,-1]].transpose(3,0,1,2)))
    return outputs


def train(work,seed):
    g,_,opt,keys=source("count")
    opt=opt.copy()
    opt[:,11]=opt[:,7]
    tr,ids,mkt,tst=split(g,seed)
    read=stream("count",seed,2,0).permutation(ids)
    tests=[pairs(g,o) for o in (mkt,tst)]
    facts=np.hstack([g.raw,interact(g,g.X),g.M0])
    y=opt[:,6:8]
    panels=[]
    for w,steps in FITS:
        q=neural(g,seed,tr,opt,w,steps)[0]
        v=g.scatter(q).transpose(2,0,1)
        panels.append((None,g.raw,facts,*v[[0,1,6,7]],None,v[11]))
    outcomes=[track(g,y,read,h,tests,[h[B]])[0] for h in panels]
    both=panels[0]+(panels[1][A],panels[1][B])
    outcomes+=track(g,y,read,both,tests,[panels[0][B],panels[1][B]])
    np.testing.assert_allclose(outcomes[0][0],outcomes[4][0],atol=1.e-10)
    np.testing.assert_allclose(outcomes[1][0],outcomes[5][0],atol=1.e-10)
    np.testing.assert_allclose(outcomes[4][1][:,:,1],outcomes[5][1][:,:,1])
    data={arm:z for arm,(_,z) in zip(ARMS,outcomes)}
    dest=where(work,seed)
    dest.parent.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(dest,first=np.stack([r for r,_ in outcomes]),**data)


if __name__=="__main__":
    for k in range(*map(int,sys.argv[2:4])):
        start=time.monotonic()
        train(Path(sys.argv[1]),k)
        print(k,round(time.monotonic()-start,3),flush=True)
