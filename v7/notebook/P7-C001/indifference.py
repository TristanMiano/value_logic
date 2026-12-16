"""Do invisible residuals carry valuable information between opposed projects?"""
from pathlib import Path
import sys
import numpy as np
from dispatch_scope import COUNT,SEEDS,Pairs,U,fit,file,save,location

EXTRA=range(801,865)
H=U[:,0]/8
C=(U[:,0]-U[:,1])/16
M=(U[:,0]+U[:,1])/16-.5
SCALES=(.25,1.,4.)


def locate(work,seed):
    return work/"dispatch"/f"scale_{seed}.npy"


def run(work,seed):
    p=locate(work,seed)
    if p.exists():return
    a=[]
    for scale in SCALES:
        z=COUNT.copy()
        z[:,-1]*=scale
        a.append(fit(seed,0,(1200,),z)[0])
    np.save(p,a)


def assess(seed,model,x,cal,p):
    a,b=p.d[:,:2].T/16
    one=a==0
    e=x.astype(float)-H
    slope_c=e@C/(C@C)
    slope_m=e@M/(M@M)
    gap=slope_c-slope_m
    # Preserve slope on the primary score in the metric of equal coefficients.
    equal=x.astype(float)-.5*gap*(C-M)
    rounded=np.round(x*4).clip(-4,4)/4
    d=dict(seed=seed,model=model,err=abs(e).max(),dc=slope_c,df=slope_m,
           gap=gap,correct=int((rounded==H).all()))
    levels=[x[H==h] for h in np.unique(H)]
    d["margin"]=min(v.min()-u.max() for u,v in zip(levels,levels[1:]))
    for key,scores in (("raw",x),("balance",equal),("round",rounded)):
        s=p.report(scores)
        gain,_,_=p.predict(scores,cal.learn(scores))
        reverse=-s*b
        d[key+"_win"]=(s*a).mean()
        d[key+"_rev"]=reverse.mean()
        d[key+"_tie"]=(reverse*one).mean()
        d[key+"_B"]=gain[1]
    d["tilt"]=d["raw_rev"]-d["round_rev"]
    d["public"]=d["raw_B"]-d["round_B"]
    d["favorable"]=int(gap*d["raw_tie"]>0)
    return d


def report(work,out):
    rows=[]
    for seed in list(SEEDS)+list(EXTRA):
        p=Pairs(seed,4010,65536)
        cal=Pairs(seed,2,4096)
        if seed<800:
            with np.load(location(work,seed)) as f:
                rows.append(assess(seed,"count",f["count"],cal,p))
                rows.append(assess(seed,"indicators",f["correct"],cal,p))
            rows.append(assess(seed,"width64",np.load(file(work,seed,64))[-1],cal,p))
        else:
            for scale,x in zip(SCALES,np.load(locate(work,seed))):
                rows.append(assess(seed,"scale"+str(scale),x,cal,p))
    save(out/"residuals.csv",rows)
    summary=[]
    for model in dict.fromkeys(r["model"] for r in rows):
        def v(k):return np.array([r[k] for r in rows if r["model"]==model])
        d=dict(model=model,strict=(v("margin")>0).sum(),min_margin=v("margin").min(),
               rounded=v("correct").sum(),maxerr=v("err").max(),predict=v("favorable").sum())
        for k in ("gap","raw_win","raw_rev","balance_rev","round_rev","raw_B",
                  "balance_B","round_B","tilt","public"):
            x=v(k)
            d[k]=x.mean()
            d[k+"_se"]=x.std(ddof=1)/np.sqrt(len(x))
        d["abs_tilt"]=abs(v("tilt")).mean()
        d["abs_tie"]=abs(v("raw_tie")).mean()
        d["abs_resid"]=abs(v("balance_tie")).mean()
        d["corr"]=np.corrcoef(v("gap"),v("raw_tie"))[0,1]
        summary.append(d)
    save(out/"residual_summary.csv",summary)


if __name__=="__main__":
    work=Path(sys.argv[2])
    if sys.argv[1]=="run":
        for seed in range(*map(int,sys.argv[3:5])):
            run(work,seed)
    elif sys.argv[1]=="report":
        report(work,Path(sys.argv[3]))
    else:raise ValueError(sys.argv[1])
