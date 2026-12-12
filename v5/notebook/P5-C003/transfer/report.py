"""Reproduce main transfer estimates. Pass 'tests', 'ranks', etc. for a subset."""
import sys
import numpy as np
from scipy.stats import rankdata, t
from panel import read, early, NAMES, M, F, C, SPLIT, BLOCKS, DIAG, CONTROLS

G=len(NAMES)
ORD=np.arange(G)
WIN=C
LOSE=C+1
SHUFFLE=slice(C+96,C+112)
LOTTERY=slice(C+112,C+128)
DRIVERS=("pair","outcome","own","participation","alignment","factual_mse","fit_mse","structural")


def estimate(v):
    # Average remaining axes WITHIN a block before computing paired uncertainty.
    v=v.reshape(len(v),-1).mean(1)
    w=t.ppf(.975,len(v)-1)*np.std(v,ddof=1)/np.sqrt(len(v))
    return np.array([v.mean(),v.mean()-w,v.mean()+w])


def trip(v):
    return " ".join("%+.6f"%x for x in estimate(v))


def tab(v,d=4):
    return " ".join(f"{x:.{d}f}" for x in np.ravel(v))


def rho(x,y):
    a=rankdata(x,axis=-1)
    b=rankdata(y,axis=-1)
    a-=a.mean(axis=-1,keepdims=True)
    b-=b.mean(axis=-1,keepdims=True)
    den=np.linalg.norm(a,axis=-1)*np.linalg.norm(b,axis=-1)
    return np.divide((a*b).sum(axis=-1),den,out=np.zeros_like(den),where=den>0.)


def choose(scores,ids):
    return scores[:,ORD,ids]


def grade(data):
    picks=early(data)
    v=data["cash"][SPLIT:]
    w=v[:,:,:,:-1].mean(-1)
    named={key:choose(v,index) for key,index in picks.items()}
    named.update(zip(CONTROLS,v.transpose(2,0,1,3)[:C]))
    named.update(win=v[:,:,WIN],lose=v[:,:,LOSE],both=v[:,:,WIN:LOSE+1].mean(2),
                 pool=v[:,:,C:].mean(2),shuffle=v[:,:,SHUFFLE].mean(2),
                 noise=v[:,:,LOTTERY].mean(2),optimal=data["best"][SPLIT:],
                 uniform=data["random"][SPLIT:])
    return picks,v,w,named


def tests(data):
    picks,v,w,n=grade(data)
    a={k:x[:,:,:-1].mean(-1) for k,x in n.items()}
    print("structured order, followed by mean and paired interval")
    print("settings",*NAMES)
    for label in ("seven","five","forecast","alignment","own","win","lose","both",
                  "shuffle","noise","pool","uniform","optimal","control",*CONTROLS):
        print(label,tab(a[label].mean(0)),trip(a[label]))
    print("H1 before lottery, lottery, new recipes, all eight")
    for m in (slice(None,7),slice(7,8),slice(5,7),slice(None)):
        effect=(n["both"]-n["shuffle"])[:,:,m].mean(-1)
        print("outcome-shuffled",tab(effect.mean(0),5),trip(effect))
    u=a["both"]-a["shuffle"]
    print("H1 structured minus lottery",trip(u-(n["both"]-n["shuffle"])[:,:,7]))
    print("H1 lines minus count",trip(u[:,0]-u[:,1]))
    print("H2 differences first pick minus rival")
    for key in ("pool","win","both","five","control","move","raw","untrained","designed",
                "forecast","alignment","own"):
        x=a["seven"]-a[key]
        print(key,tab(x.mean(0),5),trip(x))
    print("H2 new recipes / lottery / all eight: pick - pool, five - pool")
    for m in (slice(5,7),slice(7,8),slice(None)):
        for key in ("seven","five"):
            effect=(n[key]-n["pool"])[:,:,m].mean(-1)
            print(key,tab(effect.mean(0),5),trip(effect))
    print("H2 controls vs pick: positive is better control")
    print("best of five ex post",tab(w[:,:,:C].mean(0).max(1)-a["seven"].mean(0)))
    scaled=(a["seven"].mean(0)-a["pool"].mean(0))/(a["optimal"]-a["uniform"]).mean(0)
    print("increments / available",tab(scaled,5),"mean",scaled.mean())
    print("per-game intervals H1, H2 vs pool / control / both / forecast vs pool")
    for i,g in enumerate(NAMES):
        print(g,trip(u[:,i]),*[trip(a["seven"][:,i]-a[key][:,i]) for key in ("pool","control","both")],
              trip(a["forecast"][:,i]-a["pool"][:,i]))
    for what in ("first","mse"):
        # Lower is better. Show improvement, pool minus early pick and controls.
        y=data[what][SPLIT:]
        print(what,"loss",y[:,:,C:].mean(),choose(y,picks["seven"]).mean(),
              "gains",trip(y[:,:,C:].mean(2)-choose(y,picks["seven"])),
              "vs ctl",trip(choose(y,picks["control"])-choose(y,picks["seven"])))


def ranks(data):
    picks,v,w,_=grade(data)
    truth=w[:,:,C:]
    scores=truth.mean(0)
    earlier=data["cash"][:SPLIT,:,C:,:-1].mean((0,3))
    diag=data["diag"][SPLIT:]
    pred=diag.mean(0)
    x=data["diag"][:SPLIT].mean(0)
    print("driver, Spearman by game across teachers, mean, early predictor vs later return")
    for key in DRIVERS:
        j=DIAG.index(key)
        sign=-1 if "mse" in key else 1
        r=rho(pred[:,:,j]*sign,scores)
        y=rho(x[:,:,j]*sign,scores)
        print(key,tab(r,3),round(r.mean(),4),tab(y,3),round(y.mean(),4))
    print("rank replication")
    print("early vs evaluation",tab(rho(earlier,scores),3))
    print("two evaluation halves",tab(rho(truth[:24].mean(0),truth[24:].mean(0)),3))
    print("opposite signs",tab(rho(scores[:,::2],scores[:,1::2]),3))
    print("detailed score ranks: early picks, win, lose, top of fresh evaluation (descriptive)")
    d=rankdata(-scores,axis=-1)
    for i,g in enumerate(NAMES):
        j=picks["seven"][i]
        ids=np.argsort(-scores[i])[:5]+C
        tags=data["names"][i]
        fmt=lambda k: f"{tags[k]}({k-C}):{scores[i,k-C]:.6f}"
        print(g,"prior",fmt(j),int(d[i,j-C]),"W/L",int(d[i,0]),int(d[i,1]),"top",*[fmt(k) for k in ids])
    print("per-family rank replication, correlation with B, across teachers")
    for i,f in enumerate(data["families"]):
        j=DIAG.index("pair")
        r=rho(pred[:,:,j],v[:,:,C:,i].mean(0))
        rw=rho(scores,v[:,:,C:,i].mean(0))
        print(f,tab(r,3),round(r.mean(),4),tab(rw,3),round(rw.mean(),4))


def uncertainty(data,draws=1200):
    _,v,w,_=grade(data)
    p=data["diag"][SPLIT:]
    scores=w[:,:,C:]
    rng=np.random.default_rng(53188)
    # Recompute ranks of means after resampling paired blocks (not teachers).
    hist=rng.multinomial(len(w),np.ones(len(w))/len(w),size=draws)/len(w)
    def agg(x):
        return (hist@x.reshape(len(x),-1)).reshape(draws,*x.shape[1:])
    target=agg(scores)
    allr={}
    for key in DRIVERS:
        sign=-1 if "mse" in key else 1
        allr[key]=rho(sign*agg(p[:,:,:,DIAG.index(key)]),target).mean(axis=1)
    for key,value in allr.items():
        print(key,"mean Spearman resampling interval",tab(np.quantile(value,[.025,.975])),
              "pair advantage",tab(np.quantile(allr['pair']-value,[.025,.975])))
    print("Leader uncertainty on replication (descriptive bootstrap)")
    for i,g in enumerate(NAMES):
        observed=np.argmax(scores.mean(0)[i])
        rank=rankdata(-target[:,i],axis=-1)[:,observed]
        print(g,"freq #1",round(np.mean(rank==1),3),"rank range",np.quantile(rank,[.025,.975]),
              "different #1s",len(np.unique(np.argmax(target[:,i],axis=1))))


if __name__=="__main__":
    data=read()
    for fn in (tests,ranks,uncertainty):
        if len(sys.argv)==1 or fn.__name__ in sys.argv[1:]:
            fn(data)
