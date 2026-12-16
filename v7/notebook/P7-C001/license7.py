"""A license lets buyers retain ordinary alternatives after learning their goal."""
from pathlib import Path
import numpy as np
import sys
from purpose_test import (C,T,K,V,PAID,AXES,WORLD,NAMES,load,choose,reward,save,se)

FEES=(.002,.005,.010)
GROUPS=dict(all=slice(None),other=slice(1,None),new=slice(4,None),named=slice(4),
            positive=slice(None),negative=slice(None))


def bid(s):
    # s = population, representation, axis, sign. Compute gains after access.
    public=s[:,:C].round(11).argmax(1)
    j=np.arange(T)
    d=s[:,C:].reshape(len(s),3,T,*s.shape[2:])
    code=d.round(11).argmax(1)
    paid=C+T*code+j[:,None,None]
    best_public=reward(s,public,0)
    best_paid=np.take_along_axis(s,paid,axis=1)
    use=best_paid.round(11)>best_public[:,None].round(11)
    benefit=np.where(use,best_paid-best_public[:,None],0)
    return public,paid,use,benefit


def license_plan(s,who,fee,record=None):
    public,paid,use,bonus=bid(s) if record is None else record
    if who=="victory":
        j=np.zeros(len(s),int)
    elif who=="better":
        j=bonus[:,:2].mean((2,3)).round(11).argmax(1)
    else:
        j=bonus.mean((2,3)).round(11).argmax(1)
    i=np.arange(len(s))
    willing=bonus[i,j].mean((1,2))
    bought=willing.round(11)>fee
    active=use[i,j]&bought[:,None,None]
    chosen=np.where(active,paid[i,j],public)
    return j,bought,chosen,active,willing,public


def order(s,t,who,fee,has_win=True,record=None):
    j,yes,c,u,b,public=license_plan(s,who,fee,record)
    base=reward(t,public,0)
    gain=reward(t,c,0)-base
    net=gain.mean((1,2))-fee*yes
    immediate=choose(s,"all",fee)
    rent=reward(t,immediate,fee)-base
    pair=(j<2)&yes
    rate=grant=np.full(len(s),np.nan)
    if has_win:
        rate=gain[:,0].mean(1)/gain.shape[1]
        grant=u[:,0].mean(1)/gain.shape[1]
    diff=gain.mean((1,2))
    return dict(chosen=j,yes=yes,use=u.mean((1,2)),price=b,wins=pair,
                fee=fee*yes,net=net,paid_gain=diff,access=rate,used=grant,
                jobs=(u.any(2)).sum(1),helps=(gain>1.e-10).mean((1,2)),
                hurts=(gain< -1.e-10).mean((1,2)),win_use=u[:,0].mean(1),
                advance=np.where(yes,b-fee,0),rent=rent.mean((1,2)),
                rent_buys=PAID[immediate].mean((1,2)))


def pair_runs(raw,group):
    signs={"positive":slice(0,1),"negative":slice(1,2)}
    return tuple(x[:,:,GROUPS[group],signs.get(group,slice(None))]
                 for x in raw.transpose(1,0,2,3,4))


def profile(work,g,w=32,first=101,count=64):
    v,_,sizes=load(work,g,first,count,w)
    v=v[:,:,:,0]
    seeds=[]
    panels=[]
    for z,how in enumerate(WORLD):
        for k,n in enumerate(sizes):
            raw=v[:,k]
            for group in GROUPS:
                yes_win=group not in ("new","other")
                val,test=pair_runs(raw[:,:,:,z],group)
                for name in ("market","oracle","victory","better"):
                    if name not in ("market","oracle") and group not in ("all","new"):continue
                    s=test if name=="oracle" else val
                    sample=bid(s)
                    for f in FEES if group in ("all","new","other") else (.005,):
                        r=order(s,test,name,f,yes_win,sample)
                        tag=dict(game=g,world=how,n=n,group=group,policy=name,fee=f)
                        if group in ("all","new","other") and name=="market" and f==.005:
                            for i in range(count):
                                seeds.append(dict(**tag,id=i+first,
                                    **{key:r[key][i] for key in r if key not in ("fee","access","used","win_use")}))
                        net=r["net"]
                        total=r["paid_gain"].mean()
                        hit=r["access"].mean() if yes_win else 0
                        panels.append(dict(**tag,share=r["yes"].mean(),pair=r["wins"].mean(),
                            use=r["use"].mean(),jobs=r["jobs"].mean(),gross=total,
                            victory=hit if yes_win else "",outside=total-hit,
                            victory_use=r["used"].mean() if yes_win else "",
                            net=net.mean(),se=se(net),predict=r["advance"].mean(),
                            rent=r["rent"].mean(),rent_share=r["rent_buys"].mean(),
                            advantage=(r["rent"]-net).mean(),adv_se=se(r["rent"]-net),
                            win=(net>1.e-10).mean(),lose=(net< -1.e-10).mean(),
                            help=r["helps"].mean(),harm=r["hurts"].mean()))
    return panels,seeds


def report(work,out):
    a,b=[],[]
    for g in NAMES[:2]:
        rows,units=profile(work,g)
        a+=rows
        b+=units
    save(out/"advance.csv",a)
    save(out/"license_orders.csv",b)


if __name__=="__main__":
    report(Path(sys.argv[1]),Path(sys.argv[2]))
