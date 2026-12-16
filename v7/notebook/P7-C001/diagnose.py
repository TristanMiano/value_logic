"""Aggregate the trajectory estimates privately by seed, then compare seeds."""
import sys
import numpy as np
from pathlib import Path
from contracts import interval,save
from panel import game,TEACH,pairs,split
from implicit import UPDATES,WIDTHS,read
from trace import mac,matched,snapshots,factors,schedule

ROWS=["skill","sep","null_sep","capture","oppose","oppose_crit","middle","tilt",
      "change","strict","own_value","half_value","hostile_value","own_mse","half_mse",
      "hostile_mse","regret"]


def summarize(d,t,j):
    def fetch(part,metric):
        return d[f"{part}_{t}_{metric}"][:,2*j:2*j+2]
    def group(part,metric):
        return fetch(part,metric).mean(-1)
    tst=lambda key:group("test",key)
    test=fetch("test","b")
    marker=fetch("cal","b")
    positive=(fetch("cal","a")>0).all(-1)
    inrange=((marker>=0)&(marker<=1)).all(-1)
    extras=dict(score_positive=positive.astype(float),valid=(positive&inrange).astype(float),
                err=np.abs(marker-test).mean(-1),b_plus=test[:,0],b_minus=test[:,1],
                cal_sep=group("cal","sep"),train_sep=group("train","sep"),
                train_capture=group("train","capture"),market_capture=group("market","capture"),
                deficiency=tst("null_sep")-tst("sep"))
    return {m:tst(m) for m in ROWS if t in UPDATES or m!="change"} | extras


def test_parts(src,name,w,start,count):
    g,_,_,z=game(name)
    truth=factors(z)
    zt=[]
    for s in range(start,start+count):
        i,j,u=pairs(g,split(g,s)[3])
        X=truth[i]-truth[j]
        prod=lambda a,b:np.einsum("ij,ij,i->j",a,b,u)
        data={}
        for t,q in snapshots(src,name,w,"parts",s):
            Q=q[i]-q[j]
            skill=prod(X,Q)/np.sqrt(prod(X,X)*prod(Q,Q))
            data[t]=skill.reshape(-1,2)
        zt.append(data)
    return {t:np.stack([data[t] for data in zt]) for t in zt[0]}


def match(cases,lo,hi):
    # Choose closest pair of checkpoints at independently measured average
    # market capture (for each start). Report uncovered observations too.
    out=[]
    for s in range(len(cases[lo,UPDATES[0]]["sep"])):
        pairs=[]
        for t in UPDATES[1:]:
            for u in UPDATES[1:]:
                a=cases[lo,t]["market_capture"][s]
                b=cases[hi,u]["market_capture"][s]
                if min(a,b)>=.3:
                    pairs.append((abs(b-a),-(a+b),t,u))
        if not pairs:
            continue
        gap,_,t,u=min(pairs)
        if gap<=.04:
            x,y=cases[lo,t],cases[hi,u]
            out.append((t,u,gap,x["capture"][s],y["capture"][s],x["sep"][s],y["sep"][s]))
    return out


def safe(x):
    okay=x[np.isfinite(x)]
    return okay.mean() if len(okay) else ""


def aggregate(src,dest,start=101,count=24,partial=False):
    rows,all_goals,ci,compare,balance,raw=[],[],[],[],[],[]
    for name in ("lines","count"):
        g=game(name)[0]
        cases={}
        for w in WIDTHS:
            d=read(src/"marker",name,w,start,count)
            if not partial:
                part=test_parts(src/"trace",name,w,start,count)
            for t in schedule(g,w):
                context=dict(game=name,width=w,t=t,mac=mac(g,w)*t)
                for j,tag in enumerate(TEACH[::2]):
                    u=summarize(d,t,j)
                    if not partial:
                        u["direct_mid"]=part[t][:,j,0]
                        u["direct_gap"]=part[t][:,j,1]
                    obs=dict(**context,goal=tag[:-1],**{m:safe(v) for m,v in u.items()})
                    if j==0:
                        cases[w,t]=u
                        for i in range(count):
                            raw.append(dict(**context,seed=i+start,**{m:q[i] for m,q in u.items()}))
                        for metric in ("deficiency","sep","err","capture","own_value","half_value"):
                            x=u[metric]
                            lo,hi=interval(x,alpha=.05)
                            ci.append(dict(**context,metric=metric,mean=x.mean(),low=lo,high=hi))
                        rows.append(obs)
                    if t in (400,1600):
                        all_goals.append(obs)
        for (a,b) in ((8,32),(32,96),(8,96)):
            for t in (400,1600,"mac"):
                step=lambda w: matched(g,w) if t=="mac" else t
                x,y=cases[a,step(a)],cases[b,step(b)]
                for key in ("sep","capture","oppose","oppose_crit","half_value","deficiency"):
                    v=y[key]-x[key]
                    lo,hi=interval(v,alpha=.05)
                    compare.append(dict(game=name,low_width=a,high_width=b,t=t,metric=key,
                                        difference=v.mean(),lo=lo,hi=hi))
            obs=match(cases,a,b)
            fields=["lo_steps","hi_steps","market_gap","lo_capture","hi_capture","lo_sep","hi_sep"]
            vals=dict(zip(fields,np.mean(obs,axis=0) if obs else [""]*len(fields)))
            balance.append(dict(game=name,low=a,high=b,total=count,matched=len(obs),**vals))
    for stem,results in (("training",rows),("markers",raw),("goals",all_goals),("uncertainty",ci),
                         ("capacities",compare),("matches",balance)):
        for z in results:
            if "t" in z and z["t"] not in UPDATES and stem in ("training","markers"):
                z["change"]=""
        save(dest/(stem+".csv"),results)


if __name__=="__main__":
    aggregate(Path(sys.argv[1]),Path(sys.argv[2]),partial=len(sys.argv)>3)
