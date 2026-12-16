"""Access to the true upper endpoint versus the value of dissent."""
import sys
from pathlib import Path
import numpy as np
from preserve import Panel, pairs, worlds, catalog, slopes, path, TARGETS
from contracts import interval,save

LEVEL=[0.,.5,.9,1.]
SUPPLY=["house","opponent","coupled","replica","spread","exact_spread",
        "low_model","exact_low","perfect_replica","center"]
CASES=["own","mix50","hostile","random"]


def evaluate(p):
    y,more=worlds(p)
    result=np.zeros((2,len(LEVEL),len(SUPPLY),len(CASES),3))
    for k,z in enumerate(catalog(p,y,more)):
        best,worst=y[:,k,0],y[:,k,5]
        target=y[:,k,:][:,[TARGETS.index(v) for v in CASES]]
        for j,amt in enumerate(LEVEL):
            h=(1-amt)*z[:,0]+amt*best
            # Reverse opposite sign to put both in buyer's units
            features=np.column_stack([h,-z[:,1],h+z[:,1],z[:,2],z[:,6],best-worst,
                                      z[:,9],worst,best,z[:,7]])
            tr=pairs(p.g,p.indices[k][:512])
            a,b,w=tr
            coeff,extra=slopes(features[a]-features[b],target[a]-target[b],w)
            for l,(a,b,w) in enumerate((tr,p.trades[1])):
                x=features[a]-features[b]
                fit=coeff*x[:,0,None,None]+extra*x[...,None]
                np.testing.assert_allclose(fit[:,1],fit[:,2],atol=1e-9)
                if amt==1:
                    np.testing.assert_allclose(fit[:,5],fit[:,7],atol=1e-9)
                    np.testing.assert_allclose(fit[:,7,:3],target[a,:3]-target[b,:3],atol=1e-9)
                actual=(target[a]-target[b])[:,None,:]
                loss=(w[:,None,None]*(fit-actual)**2).sum(0)
                result[k,j,:,:,l]=loss[:1]-loss
                if l==1:
                    score=.5*(w[:,None,None]*np.sign(fit.round(9))*actual).sum(0)
                    result[k,j,:,:,2]=score-score[:1]
    return result


def write(dest,name,first,count):
    for seed in range(first,first+count):
        f=path(dest,name,"control",32,seed)
        if f.exists():
            continue
        f.parent.mkdir(parents=True,exist_ok=True)
        tmp=f.with_suffix(".new.npz")
        z=evaluate(Panel(name,seed))
        np.savez_compressed(tmp,z=z,seed=seed,name=name,choices=SUPPLY)
        tmp.replace(f)
        print(name,seed,flush=True)


def read(src,name,first,count):
    seq=[]
    for seed in range(first,first+count):
        with np.load(path(src,name,"control",32,seed)) as x:
            assert x["seed"]==seed and x["name"]==name and list(x["choices"])==SUPPLY
            seq.append(x["z"])
    return np.stack(seq)


def report(src,dest,first=101,count=32):
    rows=[]
    for name in ("lines","count"):
        raw=read(src,name,first,count)
        values=raw.mean(1)
        for j,level in enumerate(LEVEL):
            for i,case in enumerate(CASES):
                for k,option in enumerate(SUPPLY[1:],1):
                    v=values[:,j,k,i]
                    delta=values[:,j,1,i]-v
                    lo,hi=interval(delta[:,2],alpha=.05)
                    rows.append(dict(game=name,level=level,case=case,option=option,
                                     train=v[:,0].mean(),test=v[:,1].mean(),gain=v[:,2].mean(),
                                     sq_adv=delta[:,1].mean(),opp_adv=delta[:,2].mean(),
                                     low=lo,high=hi))
    save(dest/"anchor.csv",rows)


if __name__=="__main__":
    if sys.argv[1]=="run":
        write(Path(sys.argv[2]),sys.argv[3],int(sys.argv[4]),int(sys.argv[5]))
    else:
        report(Path(sys.argv[2]),Path(sys.argv[3]))
