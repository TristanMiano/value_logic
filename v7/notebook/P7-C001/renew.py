"""Choosing paid batches of teaching or advice, without off-policy observations."""
from pathlib import Path
import sys
import numpy as np
from numba import njit
from scipy.stats import binom
from lessons import read, SIZES
from panel import M, NAMES
from receipts import FEE
from market import plain,select

BATCH=32
TIMES=np.array([0,16,64,256,1024,4096,16384])
SLOTS=M
POLICIES=["greedy","optimistic","posterior","cold","balanced"]
CONTRACTS=[("L",0.),("A",0.),("A",.1),("A",.5),("A",1.)]


def seedkey(name,first,idx,h=0,extra=0):
    return np.random.SeedSequence([775219,NAMES.index(name),first,idx,h,extra])


def room(d,n,role,q):
    # Last coordinate is the known incumbent, the best free market rule.
    market,test=[plain(d,role,q,tag)[:,SIZES.index(n),:2,:] for tag in ("m","t")]
    incumbent=market[...,:3].argmax(-1)
    a,b=[np.concatenate([x[...,3:],select(x,incumbent)[...,None]],axis=-1)
         for x in (market,test)]
    assert a.shape[-1]==M+1 and np.max(np.abs(a))<1.
    return a,b


def quantiles(m):
    k=np.arange(BATCH+1)
    return binom.cdf(k,BATCH,((1+m[...,:M])/2)[...,None])


@njit
def outcome(cdf,uniform):
    low=0
    high=BATCH
    while low<high:
        m=(low+high)//2
        if cdf[m]>=uniform:
            high=m
        else:
            low=m+1
    return low


@njit
def avg(wins,n):
    return (2*wins-BATCH*n)/(2+BATCH*n)


@njit
def sample(wins,n):
    return 2.*np.random.beta(wins+1,BATCH*n-wins+1)-1.


@njit
def play(cdf,incumbent,tape,order,policy,seeds,checkpoints):
    """Potential receipts coupled by date. One chosen payoff is observed."""
    n=len(tape)
    tmax=checkpoints[-1]
    history=np.full((n,tmax),M,np.uint8)
    stored=np.zeros((n,len(checkpoints),M,2),np.int32)
    for i in range(n):
        np.random.seed(seeds[i])
        count=np.zeros(M,np.int32)
        earned=np.zeros(M,np.int32)
        if policy!=3:
            for j in range(M):
                count[j]=1
                earned[j]=outcome(cdf[i,j],tape[i,j])
                stored[i,0,j,0]=1
                stored[i,0,j,1]=earned[j]
        idx=1
        for t in range(tmax):
            selected=M
            best=incumbent[i]+FEE
            if policy==4:
                selected=order[i,t%M]
            else:
                urgent=np.sqrt(8.*np.log(BATCH*(t+M)+1.)/BATCH)
                for k in range(M):
                    j=order[i,k]
                    if policy==0:
                        value=avg(earned[j],count[j])
                    elif policy==1:
                        value=(2.*earned[j]/BATCH-count[j])/count[j]+urgent/np.sqrt(count[j])
                    else:
                        value=sample(earned[j],count[j])
                    if value>best:
                        selected=j
                        best=value
            history[i,t]=selected
            if selected<M:
                count[selected]+=1
                earned[selected]+=outcome(cdf[i,selected],tape[i,t+M])
            if t+1==checkpoints[idx]:
                stored[i,idx,:,0]=count
                stored[i,idx,:,1]=earned
                idx+=1
    return stored,history


def path(work,name,n,contract,first,size,repeats,policy):
    return work/f"{name}_{first}_{size}_{repeats}"/f"{n}_{contract}_{policy}.npz"


def uniforms(name,first,groups,repeats,checkpoints,extra=0):
    gen=np.random.default_rng(seedkey(name,first,411,extra=extra))
    B=groups*repeats*2
    # Independent buyers, independent restarts at a fixed supplier draw.
    u=gen.random((B,checkpoints[-1]+M))
    order=np.argsort(gen.random((B,M)),axis=1)
    seeds=gen.integers(0,2**32,size=B,dtype=np.uint32)
    return u,order,seeds


def main(src,name,n,contract,first=101,size=64,repeats=4,checks=TIMES):
    role,q=CONTRACTS[contract]
    d=read(src/"scores",name,"control",32,first,size)
    m,t=room(d,n,role,q)
    tape,order,seeds=uniforms(name,first,size,repeats,checks)
    base=np.repeat(m,repeats,axis=0).reshape(-1,M+1)
    cdf=quantiles(base)
    for j,policy in enumerate(POLICIES):
        f=path(src/"renew",name,n,contract,first,size,repeats,policy)
        if f.exists():
            with np.load(f) as z:
                np.testing.assert_array_equal(checks,z["steps"])
            continue
        tally,actions=play(cdf,base[:,M],tape,order,j,seeds,checks)
        f.parent.mkdir(exist_ok=True,parents=True)
        tmp=f.with_suffix(".new.npz")
        np.savez_compressed(tmp,counts=tally,action=actions,m=m,t=t,n=n,contract=contract,
                            order=order,first=first,size=size,repeats=repeats,
                            policy=policy,name=name,steps=checks)
        tmp.replace(f)
        print(name,n,role,q,first,policy,flush=True)


if __name__=="__main__":
    main(Path(sys.argv[1]),sys.argv[2],*map(int,sys.argv[3:]))
