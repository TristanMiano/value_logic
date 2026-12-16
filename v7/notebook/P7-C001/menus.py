"""Exact subsets, public circles and buyer-specific responses to one judge."""
import itertools as it
import sys
from math import comb
import numpy as np
from pathlib import Path
from lessons import path
from panel import Panel, TEACH, M, CANDIDATES

KS = [2,3,4]
N = [64,512]
ROLES = ["top","cycle","extremes"]
BENCH = ["exact+","exact-","oracle"]
SIGNS = np.array([1,-1])


def subsets(g, ids, k):
    ids=ids[g.num[ids]>=4]
    sets = np.array(list(it.combinations(range(g.na),k)))
    keep = np.all(g.legal[ids][:,sets],axis=2)
    i,j = np.nonzero(keep)
    sid = ids[i]
    rows = g.row[sid[:,None],sets[j]]
    ways = np.array([comb(n,k) for n in range(g.na+1)])
    weights = g.weights(ids)[sid]/ways[g.num[sid]]
    np.testing.assert_allclose(weights.sum(),1)
    assert np.min(rows)>=0
    return rows, weights


def extreme(x,z):
    # ties: average uniformly, before taking expectations
    best = x == x.max(axis=1,keepdims=True)
    return (z*best).sum(1)/best.sum(1)


def targets(x,u):
    """First and second gains for +. u is centered and includes weights."""
    x = np.round(x,11)
    k = x.shape[1]
    high = extreme(x,u).sum(0)
    low = extreme(-x,u).sum(0)
    if k==2:
        cycle = np.stack((high,low),-1)
    else:
        seq=[]
        for tail in it.permutations(range(1,k)):
            a = [0,*tail]
            nxt = np.empty(k,dtype=int)
            nxt[a] = np.roll(a,-1)
            gap = (x-x[:,nxt]).round(10)
            seq.append([extreme(gap,u).sum(0),extreme(gap,u[:,nxt]).sum(0)])
        cycle = np.mean(seq,axis=0).T
    return np.stack((np.stack((high,-high/(k-1)),-1),
                     cycle,np.stack((high,low),-1)))


def analyze(p):
    g=p.g
    x = np.column_stack((p.q,p.truth[:,:2],p.pay[:,0]))
    out={}
    for k in KS:
        for part, ids in zip(("m","t"),(p.market,p.test)):
            rr,w=subsets(g,ids,k)
            u=p.pay[rr,0]
            u=(u-u.mean(1,keepdims=True))*w[:,None]
            ends=targets(x[rr],u[...,None])
            # oracle on these very positions has the constructive guarantee
            assert ends[1,-1,1] <= ends[0,-1,1]+1e-8
            assert ends[1,-1,0] >= -ends[2,-1,1]/(k-1)-1e-8
            out[part+str(k)+"_ends"]=ends
            out[part+str(k)+"_opt"]=np.array([u.max(1).sum(),-u.min(1).sum()])
            out[part+str(k)+"_read"]=np.zeros((len(N),2,len(CANDIDATES)))
        out[str(k)+"_cal"]=np.zeros((len(N),2,len(ROLES),x.shape[1],2))
    for h,n in enumerate(N):
        for side,s in enumerate(SIGNS):
            preds=p.predictions(side,n)
            for k in KS:
                rr,w=subsets(g,p.indices[side][:n],k)
                u=p.pay[rr,0]
                u=(u-u.mean(1,keepdims=True))*w[:,None]
                out[str(k)+"_cal"][h,side]=s*targets(x[rr],u[...,None])
                for part,ids in zip(("m","t"),(p.market,p.test)):
                    rr,w=subsets(g,ids,k)
                    u=p.pay[rr,0]
                    u=(u-u.mean(1,keepdims=True))*w[:,None]
                    z=extreme(preds[rr].round(11),s*u[...,None]).sum(0)
                    out[part+str(k)+"_read"][h,side]=z
    return out


def write(dest,name,world,width,first,n):
    for seed in range(first,first+n):
        f=path(dest,name,world,width,seed)
        if f.exists():
            continue
        f.parent.mkdir(parents=True,exist_ok=True)
        pool=analyze(Panel(name,seed,world,width))
        temp=f.with_suffix(".new.npz")
        np.savez_compressed(temp,name=name,world=world,width=width,seed=seed,
                            **pool,n=N,k=KS,roles=ROLES,teacher=TEACH+BENCH)
        temp.replace(f)
        print(name,world,seed,flush=True)


def read(dest,name,world,width=32,first=1,n=8):
    data=[]
    for seed in range(first,first+n):
        with np.load(path(dest,name,world,width,seed)) as z:
            assert z["name"]==name and z["world"]==world and z["seed"]==seed
            assert z["width"]==width and list(z["teacher"])==TEACH+BENCH
            assert list(z["roles"])==ROLES and list(z["n"])==N and list(z["k"])==KS
            data.append({k:z[k] for k in z.files if "_" in k})
    return {k:np.stack([d[k] for d in data]) for k in data[0]}


if __name__=="__main__":
    write(Path(sys.argv[1]),*sys.argv[2:4],*map(int,sys.argv[4:]))
