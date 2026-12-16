"""Score every prospective contrast with the specified ten t margins."""
from pathlib import Path
import sys
import numpy as np
from scipy.stats import binom,t,beta
from select7 import COST,PROBS,ARMS,OFFSETS,path,draw,premium
from valuation import save,COUNT


def load_all(work):
    heads=[]
    keys=[(p,arm,f"p{i}_{arm}") for i,p in enumerate(PROBS)
          for arm in (ARMS if p==1. else ARMS[:2])]
    data={(p,a):[] for p,a,k in keys}
    for offset in OFFSETS:
        z,r=draw(offset)
        with np.load(path(work,offset)) as f:
            heads.append(f["base"].astype(float))
            for p,arm,k in keys:
                u=f[k].astype(float)
                paid=premium(u,p)>.20
                who=r if arm=="random" else paid[:-1]*1
                np.testing.assert_array_equal(f[k+"_cells"],2*who+(z<p))
                if arm in ("random","chosen"):
                    np.testing.assert_array_equal(u[0],f["base"])
                data[p,arm].append(u)
    return np.concatenate(heads),{k:np.concatenate(v,axis=1) for k,v in data.items()}


def forecast(u,p,n=512):
    f=np.arange(n+1)
    d0=(u[:,2]-u[:,0]).clip(0,.60)
    d1=(u[:,3]-u[:,1]).clip(0,.60)
    d=(1-p)*d0[:,None]/(1+f)+p*d1[:,None]
    return (d>COST)@binom.pmf(f,n,1-p)


def report(work,out):
    init,data=load_all(work)
    count=len(init)
    h=t.ppf(1-.025/10,count-1)/np.sqrt(count)
    actual={}
    summary=[]
    comparisons=[]
    individuals=[dict(seed=OFFSETS[0]+i) for i in range(count)]
    for (p,arm),u in data.items():
        d=premium(u,p)
        act=d>COST
        actual[p,arm]=act[-1].astype(float)
        if arm=="chosen":
            pred=forecast(init,p)
            diff=act[-1]-pred
            base=premium(init,p)>COST
            comparisons.append(dict(p=p,initial=base.mean(),estimate=pred.mean(),
                    actual=act[-1].mean(),difference=diff.mean(),ae=abs(diff.mean()),
                    radius=diff.std(ddof=1)*h,
                    individ=abs(diff).mean(),higher=(diff>.5).sum(),lower=(diff<-.5).sum(),
                    persistent=act.all(0).sum(),stop=(base&~act[-1]).sum(),
                    starts=(~base&act[-1]).sum(),returns=(np.diff(act*1,axis=0)>0).any(0).sum()))
            for i,a in enumerate(individuals):
                a[f"pred{PROBS.index(p)}"]=pred[i]
                a[f"paid{PROBS.index(p)}"]=int(act[-1,i])
        for n in (0,1,2,3,4,8,16,32,64,128,256,512):
            summary.append(dict(p=p,arm=arm,t=n,fraction=act[n].mean(),
                    mean=d[n].mean(),tenth=np.quantile(d[n],.1),
                    late=act[max(0,n-31):n+1].mean(),
                    paid=-COST*act[:n].sum(0).mean(),ever=act[:n+1].any(0).mean(),
                    value0=(u[n,:,2]-u[n,:,0]).mean(),
                    value1=(u[n,:,3]-u[n,:,1]).mean()))
    ref=actual[1.,"chosen"]
    first=(("endpoints",ref-actual[0.,"chosen"],.50),
           ("assigned",ref-actual[1.,"random"],.50),
           ("three",ref-actual[1.,"three"],.50),
           ("middle",actual[.75,"chosen"]-actual[.25,"chosen"],.30))
    checks=[]
    for k,a,cut in first:
        lb=a.mean()-a.std(ddof=1)*h
        hi=a.mean()+a.std(ddof=1)*h
        yes,no=(a==1).sum(),(a==-1).sum()
        l=beta.ppf(.025/20,yes,count-yes+1) if yes else 0
        r=beta.ppf(1-.025/20,no+1,count-no) if no<count else 1
        checks.append(dict(test=k,est=a.mean(),lb=lb,hi=hi,cut=cut,
            passed=int(lb>cut),pos=yes,neg=no,alt_lower=l-r))
    est=.20-np.mean([z["ae"] for z in comparisons])
    m=np.mean([z["radius"] for z in comparisons])
    checks.append(dict(test="forecast",est=est,lb=est-m,hi=min(.2,est+m),
                cut=.05,passed=int(est-m>.05),pos="",neg="",alt_lower=""))
    save(out/"selective.csv",summary)
    save(out/"selective_priors.csv",comparisons)
    save(out/"selective_agents.csv",individuals)
    save(out/"selective_checks.csv",checks)


if __name__=="__main__":
    report(Path(sys.argv[1]),Path(sys.argv[2]))
