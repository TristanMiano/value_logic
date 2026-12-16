"""Compare calendar and supplier-by-use coupling for one changed outcome."""
import sys
import csv
from pathlib import Path
import numpy as np
from numba import njit
from persist import (panel,preferred,load,save,interval,quantiles,outcome,avg,seedkey,
                     TAPES,LATER,M,FEE,BATCH,TARGETS,CONTRACTS)


@njit
def counter(start,order,base,prob,random,usage,refresh):
    after=start.copy()
    used=np.zeros((len(start),M),dtype=np.int32)
    for i in range(len(after)):
        for t in range(LATER):
            if refresh and t%10==0:
                k=order[i,(t//10)%M]
            else:
                best=base[i]+FEE
                k=M
                for a in range(M):
                    j=order[i,a]
                    val=avg(after[i,j,1],after[i,j,0])
                    if val>best:
                        best=val
                        k=j
            if k==M:
                if not refresh:
                    break
                continue
            u=random[i,k,used[i,k]] if usage else random[i,0,t]
            after[i,k,1]+=outcome(prob[i,k],u)
            after[i,k,0]+=1
            used[i,k]+=1
    return after,used


def pair(z,origin,pub,tape,usage,refresh):
    m,t=panel(z)
    stats=[]
    counts=[]
    for high in (0,1):
        start=z["counts"][:,0].copy()
        start[:,0,1]=origin+high
        last,u=counter(start,z["order"],m[:,M],pub,tape,usage,refresh)
        stats.append(preferred(last,z["order"],m,t))
        counts.append(u[:,0])
    if usage and not refresh:
        assert np.all(counts[1]>=counts[0])
    lo,hi=stats
    a,b=lo["choice"],hi["choice"]
    swing=(b==0).astype(float)-(a==0)
    other=(a!=b)&(b!=0)
    rows=dict(disagree=a!=b,swing=swing,other=other,gain=hi["gain"]-lo["gain"],
              swing_use=(counts[1]-counts[0])/LATER,
              under=(counts[1]<counts[0]),cost=np.abs(hi["gain"]-lo["gain"]),
              material=(np.abs(hi["gain"]-lo["gain"])>.01))
    if not refresh:
        possible=np.minimum(1.,2-hi["stable"]-lo["stable"])
        rows["error"]=possible
        rows["floor"]=(a!=b)*(1-possible)
        rows["ceiling"]=(a!=b)+(a==b)*possible
    return rows


def work(src,name,n,idx):
    z=load(src,name,n,idx,"greedy")
    m,t=panel(z)
    gap=np.diff(np.sort(m[:,:-1],axis=-1),axis=-1).min()
    assert gap>1e-12
    key=seedkey(name,101,791,n,idx)
    wins=np.random.default_rng(key).binomial(BATCH-1,.5+.5*m[:,0])
    pub=quantiles(m)
    groups=int(z["size"])
    store={}
    for r in range(TAPES):
        gen=np.random.default_rng([int(key.entropy[1]),765425,11,r])
        for usage in (False,True):
            # Date case duplicates the earlier experiment. Order of the
            # draws below keeps its first tape exactly the same.
            tape=gen.random((len(m),M if usage else 1,LATER))
            for refresh in (False,True):
                d=pair(z,wins,pub,tape,usage,refresh)
                for k,v in d.items():
                    store.setdefault((usage,refresh,k),[]).append(v)
    rows=[]
    for (usage,refresh,k),x in store.items():
        q=np.mean(x,axis=0).reshape(groups,-1).mean(1)
        lo,hi=interval(q,alpha=.05)
        role,prob=CONTRACTS[idx]
        rows.append(dict(game=name,n=n,role=role,q=prob,match="usage" if usage else "calendar",
                         rule="refresh" if refresh else "greedy",metric=k,
                         mean=q.mean(),low=lo,high=hi,min_gap=gap))
    save(src/f"matching_{name}_{idx}.csv",rows)
    print(name,idx,flush=True)


def report(src,dest):
    with (dest/"forks.csv").open() as f:
        old={(r["game"],r["n"],r["q"],r["rule"]):float(r["mean"]) for r in csv.DictReader(f)
             if r["arm"]=="coin" and r["metric"]=="diverge"}
    rows=[]
    for name in ("lines","count"):
        for n,i in TARGETS:
            with (src/f"matching_{name}_{i}.csv").open() as f:
                rows.extend(csv.DictReader(f))
    for r in rows:
        if r["metric"]=="disagree" and r["match"]=="calendar":
            np.testing.assert_allclose(float(r["mean"]),old[r["game"],r["n"],r["q"],r["rule"]])
    save(dest/"matching.csv",rows)


if __name__=="__main__":
    if sys.argv[1]=="run":
        work(Path(sys.argv[2]),sys.argv[3],*map(int,sys.argv[4:]))
    else:
        report(Path(sys.argv[2]),Path(sys.argv[3]))
