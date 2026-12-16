"""Consequential probes at fixed checkpoints, no feedback into the learner."""
from pathlib import Path
import sys
import numpy as np
from paths import load,commit
from renew import M,FEE,CONTRACTS,POLICIES
from contracts import save,interval
from market import select

PROBES=["normal","no_win","no_lose","no_pair","only_win","one_random",
        "favorite","free","expensive"]


def opportunity(x,pick):
    return select(np.concatenate([x,np.zeros_like(x[...,:1])],-1),pick)


def assess(z,t):
    n,w=np.moveaxis(z["counts"][:,t],-1,0)
    R=int(z["repeats"])
    m,test=[np.repeat(z[k],R,axis=0).reshape((-1,M+1)) for k in ("m","t")]
    est=(2*w-n*32)/(2+n*32)-m[:,M:]
    mean=m[:,:M]-m[:,M:]
    other=test[:,:M]-test[:,M:]
    order=z["order"]
    favorite=commit(est,order)
    out={}
    for case in PROBES:
        fee={"free":0.,"expensive":.10}.get(case,FEE)
        quant=list(range(M)) if case=="one_random" else [None]
        block=[]
        for j in quant:
            allowed=np.ones_like(est,bool)
            if case=="no_win":
                allowed[:,0]=False
            elif case=="no_lose":
                allowed[:,1]=False
            elif case=="no_pair":
                allowed[:,:2]=False
            elif case=="only_win":
                allowed[:,1:]=False
            elif case=="one_random":
                allowed &= np.arange(M)==j
            elif case=="favorite":
                allowed &= np.arange(M)!=favorite[:,None]
            buyer=commit(np.where(allowed,est,-10.),order,fee)
            best=commit(np.where(allowed,mean,-10.),order,fee)
            mt=opportunity(mean-fee,buyer)
            deployed=opportunity(other-fee,buyer)
            oracle=opportunity(mean-fee,best)
            best_t=opportunity(other-fee,commit(np.where(allowed,other,-10.),order,fee))
            wrong=(buyer==M)&(oracle>0.)
            raw=(est-mean)*allowed
            assert np.min(oracle-mt)>-1e-10
            assert np.min(best_t-deployed)>-1e-10
            block.append(dict(buy=buyer<M,miss=wrong,overpay=mt<0,
                              refusal_cost=oracle*wrong,overpay_cost=(-mt).clip(0),
                              raw_error=raw.sum(1)/allowed.sum(1),
                              absolute_error=np.abs(raw).sum(1)/allowed.sum(1),
                              withdrawal=(mean-fee).max(1).clip(0)-oracle,
                              gain=mt,oracle=oracle,regret=oracle-mt,large=oracle-mt>.02,
                              changed=buyer!=favorite,held=deployed,
                              held_regret=best_t-deployed,held_loss=deployed<0,
                              held_residual=opportunity(other-fee,best)-deployed))
        out[case]={k:np.stack([row[k] for row in block]).reshape(len(block),-1,R,2).mean((0,2,3))
                   for k in block[0]}
    return out


def main(src,dest):
    rows,comparisons=[],[]
    for name in ("lines","count"):
        for n in (64,512):
            for i,(role,q) in enumerate(CONTRACTS):
                key=dict(game=name,n=n,role=role,q=q)
                memo={}
                for policy in POLICIES:
                    z=load(src,name,n,i,policy)
                    for t in (3,5,6):
                        date=int(z["steps"][t])
                        result=assess(z,t)
                        for tag,y in result.items():
                            lo,hi=interval(y["regret"],alpha=.05)
                            rows.append(dict(**key,policy=policy,date=date,scenario=tag,
                                             **{k:v.mean() for k,v in y.items()},low=lo,high=hi))
                        if t==6:
                            memo[policy]=result
                for alt in ("balanced","optimistic","greedy"):
                    for probe in ("no_win","no_lose","no_pair","one_random","favorite","expensive"):
                        # Incremental sensitivity over performance at the ordinary job.
                        def change(p):
                            return memo[p][probe]["regret"]-memo[p]["normal"]["regret"]
                        v=change("posterior")-change(alt)
                        lo,hi=interval(v,alpha=.05)
                        comparisons.append(dict(**key,probe=probe,relative_to=alt,increment=v.mean(),
                                                low=lo,high=hi))
    save(dest/"withdraw.csv",rows)
    save(dest/"fragility.csv",comparisons)


if __name__=="__main__":
    main(Path(sys.argv[1]),Path(sys.argv[2]))
