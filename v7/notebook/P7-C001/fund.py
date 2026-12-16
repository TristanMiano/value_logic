"""One slot before the next regime. Compare paid preservation against substitutes."""
import sys
from pathlib import Path
import numpy as np
from contracts import interval,save
from preserve import N,OPTIONS,TARGETS,read
from panel import game,pairs
from market import select

DATA=["own","mix125","mix50","hostile","random","known50"]
BASE=["house","other","replica","scramble","noise",*OPTIONS[11:]]
ALL=[v for v in OPTIONS if v!="direct"]


def pool(d,key,task):
    x=d[key]
    if task=="known50":
        return .5*(x[...,0]+x[...,5])
    return x[...,TARGETS.index(task)]


def margin(d,key,task):
    x=pool(d,key,task)
    return x-x[...,:1]


def spend(d,task,catalog=BASE,fee=.01,q=0.):
    ids=np.array([OPTIONS.index(a) for a in catalog])
    assert ids[0]==0
    cost=(ids>0)*fee
    def gains(part):
        y=pool(d,part+"_benefit",task)
        cmd=pool(d,part+"_command",task)[:,None,:,:]
        perf=(1-q)*y+q*cmd
        # the free option keeps its own rule and cannot be commandeered
        perf[...,0]=y[...,0]
        return (perf-y[...,:1])[...,ids]-cost
    m,t=gains("m"),gains("t")
    a=m.argmax(-1)
    other=catalog.index("other")
    return dict(pick=ids[a],deploy=select(t,a),test=t[...,other],
                regret=t.max(-1)-select(t,a),bid=m[...,other]+fee,
                endorse=m[...,other]>0,advantage=t[...,other]-np.delete(t,other,-1).max(-1))


def signals(d):
    for label in DATA:
        for h,n in enumerate(N):
            for menu,names in zip(("base","all"),(BASE,ALL)):
                z=spend(d,label,names)
                extra=z["pick"][:,h]==1
                vals=dict(bid=z["bid"][:,h].mean(),benefit=z["test"][:,h].mean()+.01,
                          pay=z["endorse"][:,h].mean(),both=z["endorse"][:,h].all(-1).mean(),
                          gain=(z["test"][:,h]>0).mean(),
                          overlap=(z["endorse"][:,h] & (z["test"][:,h]>0)).mean(),
                          selected=extra.mean(),together=extra.all(-1).mean(),
                          deployed=z["deploy"][:,h].mean(),regret=z["regret"][:,h].mean(),
                          unique=z["advantage"][:,h].mean())
                v=margin(d,"t_benefit",label)[:,h]
                for opt in OPTIONS[2:11]:
                    vals[opt]=v[:,:,OPTIONS.index(opt)].mean()
                if label!="known50":
                    vals["negative"]=(d["weight"][:,h,:,1,TARGETS.index(label)]<0).mean()
                else:
                    vals["negative"]="NA"
                yield dict(n=n,case=label,menu=menu,**vals)


def contrasts(d):
    delta={}
    for label in TARGETS+["known50"]:
        v=margin(d,"t_benefit",label).mean(2)
        delta[label]=v[...,1]-v[...,2]
        for h,n in enumerate(N):
            for name,col in (("house",0),("replica",2),("random",5),("spread",6),
                             ("middle",7),("anti",9)):
                x=v[:,h,1]-v[:,h,col]
                lo,hi=interval(x,alpha=.05)
                yield dict(case=label,n=n,comparison=name,mean=x.mean(),low=lo,high=hi)
    for label in ("mix50","hostile","known50"):
        for h,n in enumerate(N):
            x=(delta[label]-delta["own"])[:,h]
            lo,hi=interval(x,alpha=.05)
            yield dict(case=label,n=n,comparison="change_over_replica",mean=x.mean(),
                       low=lo,high=hi)


def prices(d):
    for label in DATA:
        for fee in (0.,.005,.01,.02):
            for q in (0.,.005,.01,.02,.1,1.):
                z=spend(d,label,ALL,fee,q)
                for h,n in enumerate(N):
                    ok=z["endorse"][:,h]
                    y=z["test"][:,h]
                    yield dict(case=label,n=n,fee=fee,q=q,accept=ok.mean(),
                               both=ok.all(-1).mean(),actual=(y>0).mean(),
                               advantage=y.mean(),bid=z["bid"][:,h].mean(),
                               paid_loss=(ok & (y<0)).mean(),
                               paid_gain=(ok & (y>0)).mean(),
                               other=(z["pick"][:,h]==1).mean())


def opportunities(gam):
    g,r,u,opt=game(gam)
    for era,ids in [("all",g.choice),("early",g.choice[g.num[g.choice]>=4])]:
        a,b,w=pairs(g,ids)
        for k in range(2):
            hi=.5*(opt[a,k]-opt[b,k])
            lo=.5*(opt[b,1-k]-opt[a,1-k])
            flip=hi*lo < -1e-10
            for q in (0.,.125,.5,1.):
                target=(1-q)*hi+q*lo
                regret=np.abs(target)-np.sign(hi.round(10))*target
                yield dict(game=gam,era=era,buyer=k,risk=q,flip=w@flip,
                           strict=w@((np.abs(hi)>1e-9)&(np.abs(lo)>1e-9)),
                           loss=w@regret,strict_loss=w@(regret*flip),
                           best=w@np.abs(target))


def main(src,dest):
    records,obs,curves,room=[],[],[],[]
    for name in ("lines","count"):
        d=read(src,name,32,101,32)
        records+= [dict(game=name,**r) for r in signals(d)]
        obs+= [dict(game=name,**r) for r in contrasts(d)]
        curves+= [dict(game=name,**r) for r in prices(d)]
        room+=list(opportunities(name))
    for stem,rows in [("licenses",records),("increment",obs),("authority",curves),
                      ("exposure",room)]:
        save(dest/(stem+".csv"),rows)


if __name__=="__main__":
    main(Path(sys.argv[1]),Path(sys.argv[2]))
