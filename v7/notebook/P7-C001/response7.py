"""Response and path comparisons. Learners, not jobs, are units."""
from pathlib import Path
import sys
import numpy as np
from move7 import (OFF,WIDTHS,MODES,PROBES,path,premium,P,COST,Y,save)
from predict7 import load


def gather(work,w):
    out={}
    for off in OFF:
        with np.load(path(work,w,off)) as f:
            for k in f:out.setdefault(k,[]).append(f[k])
    return {k:np.concatenate(v) for k,v in out.items()}


def diag(a,b):
    d=a.astype(int)-b
    return dict(diff=d.mean(),se=d.std(ddof=1)/np.sqrt(len(d)),
                more=(d>0).sum(),less=(d<0).sum())


def predict(x,g):
    initial=premium(x["raw"],P)>COST
    default=P*(x["raw"][:,3]-x["raw"][:,1])>COST
    estimates={"initial":initial,"cells":initial&default,
               "stay":np.ones_like(initial),"stop":np.zeros_like(initial)}
    for name in PROBES:
        estimates[name]=initial&(g["q_"+name]>COST).all(1)
    return estimates


def report(work,out):
    methods=[]
    preds=[]
    for w in WIDTHS:
        x=load(work,w)
        g=gather(work,w)
        ref=g["native"]
        for mode in MODES:
            a=g[mode]
            assert (a[:,0]==ref[:,0]).all()
            v=g["last_"+mode]
            h=g["first_"+mode]-x["raw"]
            methods.append(dict(width=w,mode=mode,n=len(a),initial=a[:,0].sum(),
                always=a.all(1).sum(),buy=a[:,-1].sum(),
                mean=a[:,:-1].mean(),bid=premium(v,P).mean(),
                mae=abs(v-Y).mean(),first=premium(h,P).mean(),
                d10=h[:,2].mean(),d11=h[:,3].mean(),d01=h[:,1].mean(),
                d00=h[:,0].mean(),**diag(a[:,-1],ref[:,-1])))
        for target,truth in (("always",ref.all(1)),("last",ref[:,-1])):
            for k,est in predict(x,g).items():
                preds.append(dict(width=w,target=target,method=k,
                    predicted=est.sum(),observed=truth.sum(),
                    errors=(est!=truth).sum(),false_pay=(est&~truth).sum(),
                    false_stop=(~est&truth).sum(),
                    **diag(est!=truth,(premium(x["raw"],P)>COST)!=truth)))
    save(out/"movements.csv",methods)
    save(out/"shadow.csv",preds)


if __name__=="__main__":
    report(Path(sys.argv[1]),Path(sys.argv[2]))
