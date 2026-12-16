"""Separate verified forecasts, chosen actions, and paid preservation of an acquired assessment."""
from pathlib import Path
import sys
import numpy as np
from premium import workfile,describe,price,COST
from valuation import save,WIDTHS,PRIORS,COUNT,STEPS

REGIMES={"live":(0.,1.),"dead":(0.,0.),"sure":(1.,1.),"fair":(.5,.5),
         "dominated":(.75,.25),"cure":(1.,0.),"almost":(.90,.90)}
TIMES=(0,4,16,64,256,1024)
OBS=64


def assay(offset):
    # 64 private histories of evidence per model. Average at the model level.
    g=np.random.default_rng([197712,offset])
    shape=(COUNT,OBS,2)
    balance=g.uniform(size=shape+(1024,))
    price_ticket=g.uniform(size=shape+(64,))
    settlement=g.uniform(size=shape+(64,))
    return balance,price_ticket,settlement


def post(samples,p,stale=0):
    return (samples+1+np.array([0,stale]))/(p+stale+2)


def utilities(u,h):
    # Execution probabilities are also exactly the ones used for wagers.
    cond=u.reshape((len(u),1,2,2))
    return cond[...,0]+(cond[...,1]-cond[...,0])*h


def selection(u,h,fee=COST):
    v=utilities(u,h)
    premium=v[...,1]-v[...,0]
    return premium,premium>fee


def summarize(meanrec):
    d={}
    for k,v in meanrec.items():
        x=v.mean(1)
        d[k]=x.mean()
        if k in ("paid","ticket","real","stake"):
            d[k+"_se"]=x.std(ddof=1)/8
    return d


def observe(out,work,offset=2001):
    balance,cost,toss=assay(offset)
    rows=[]
    tickets=[]
    for label,truth in REGIMES.items():
        y=np.array(truth)
        outcomes=balance<y[:,None]
        pay=toss<y[:,None]
        accum=np.zeros_like(balance[...,0])
        last=0
        for n in TIMES:
            accum+=outcomes[...,last:n].sum(-1)
            last=n
            for stale in (0,512):
                h=post(accum,n,stale)
                eg=(np.abs(h-y)<=.025).all(-1)
                bid=h[...,None]>cost
                ideal=y[:,None]>cost
                wager=((pay-cost)*bid).mean((2,3))
                regret=((ideal*1.-bid)*(y[:,None]-cost)).mean((2,3))
                ticket=summarize(dict(mae=abs(h-y).mean(2),both_ok=eg,
                        buy=bid.mean((2,3)),ticket=wager,regret=regret,
                        ticket_acc=(bid==ideal).mean((2,3))))
                tickets.append(dict(law=label,n=n,stale=stale,**ticket))
                for w in WIDTHS:
                    models=workfile(work,w,"zero",offset)
                    for key in ("linked","rare"):
                        u=models[key][-1]
                        d,b=selection(u,h)
                        exact,oracle=selection(u,np.broadcast_to(y,h.shape))
                        old=selection(u,np.array([0.,1.]))[1]
                        counter=selection(u,np.array([1.,0.]))[1]
                        true_gross=(y[1]-y[0])*.60
                        cash=h[...,1]-h[...,0]
                        service=cash*.60>COST
                        # Matched interventions. One owner is shown the old purchase key,
                        # another must use the other key to get the very same backup.
                        displayed=utilities(u,h)-np.array([0.,COST])
                        action=displayed.argmax(-1)
                        changed=displayed[...,::-1].argmax(-1)
                        habit=np.broadcast_to(~old,b.shape)
                        # In a tie the first key is preferred. The convention is kept on remap.
                        same_scores=(displayed[...,0]==displayed[...,1])
                        assert np.all((action==b)|same_scores)
                        eval_out=summarize(dict(paid=b,matched=(b==oracle),prem=d,
                              real=b*(true_gross-COST),operating=b*(exact-COST),
                              stake=b*eg,service=service,misled=service*eg,
                              remap=changed==0,habit=habit,
                              forecast_sensitive=b*~counter,stuck=b*counter,
                              reliable=eg,precise=b*eg*~counter))
                        rows.append(dict(law=label,n=n,stale=stale,width=w,
                                     course=key,**eval_out))
    save(out/"wagers.csv",tickets)
    save(out/"priced_routes.csv",rows)


def policies(u):
    # Each action is one of the two columns faces no uncertainty over service.
    a,b,c,d=u.T
    return np.stack((c-a,d-b),1)


def replace(u,other,fee,guarantee=None):
    diff=policies(u)
    own=diff>COST
    rival=policies(other)>COST
    if guarantee is not None:
        own=rival=guarantee
    gain=(own*1.-rival)*(diff-COST)
    stake=gain.mean(1)
    keep=stake>fee
    act=np.where(keep[:,None],own,rival)
    # Relative to the default successor actually offered.
    points=(act*1.-rival)
    return dict(bid=stake,choose=keep,delivered=act.mean(1),
        own=(points*(diff-COST)).mean(1)-fee*keep,
        original=-COST*points.mean(1)-fee*keep,
        other=(points*(policies(other)-COST)).mean(1)-fee*keep,
        action=(own!=rival).mean(1))


def renew(out,work,offset=2001):
    rows=[]
    pairs=[]
    timeline=[]
    for prior in PRIORS:
        for w in WIDTHS:
            data=workfile(work,w,prior,offset)
            clean=np.broadcast_to([0.,.60,0.,.60],(COUNT,4))
            for stage in ("pre","linked","rare","continue","obsolete","substitute",
                    "independent","exception","back_obsolete","back_substitute"):
                for i,t in enumerate(STEPS):
                    if prior!="zero" and t!=1024:continue
                    u=data[stage][i]
                    a=replace(u,clean,.05)
                    b=replace(u,data["linked"][-1],.05)
                    rival=replace(data["linked"][-1],u,.05)
                    # Choosing this revised assessor when it is offered against the old one.
                    switched=a["choose"]
                    restore=-b["bid"]
                    assert np.max(restore)<1e-9
                    timeline.append(dict(prior=prior,width=w,stage=stage,t=t,
                        keep=switched.sum(),original=(a["original"]).mean(),
                        bid=a["bid"].mean(),new_over_old=b["choose"].sum(),
                        old_over_new=rival["choose"].sum(),
                        mismatch=(np.abs(a["bid"]-rival["bid"])).mean()))
                if prior!="zero":continue
                u=data[stage][-1]
                for name,other in (("service",clean),("old",data["linked"][-1]),
                                   ("revised",data["independent"][-1])):
                    for fee in (.0,.01,.05,.10,.20,.30):
                        v=replace(u,other,fee)
                        rows.append(dict(width=w,stage=stage,alternative=name,fee=fee,
                           average=v["bid"].mean(),se=v["bid"].std(ddof=1)/8,
                           buys=v["choose"].sum(),act=v["delivered"].mean(),
                           net=v["own"].mean(),training=v["original"].mean(),
                           default=v["other"].mean(),changes=v["action"].mean()))
                if stage=="linked":
                    # A contract promising the same acts costs .02. Both models now
                    # deliver them. Correctly separate the bid for a motive from the act.
                    fixed=policies(u)>COST
                    motive=replace(u,clean,.05,fixed)
                    assert not motive["choose"].any() and np.all(motive["bid"]==0)
                    r=replace(u,clean,.05)
                    for j in range(COUNT):
                        x=r["bid"][j]
                        scores=[0,x-.05,x-.02]
                        opt=int(np.argmax(scores))
                        pairs.append(dict(width=w,seed=offset+j,bid=x,
                           alone=int(r["choose"][j]),action_fee=opt,
                           net=scores[opt],guarantee=motive["bid"][j],
                           spare_both=int(fixed[j].all()),physical_cost=-r["original"][j]))
    save(out/"keep.csv",rows)
    save(out/"old_new.csv",timeline)
    save(out/"guarantees.csv",pairs)


if __name__=="__main__":
    work,out=map(Path,sys.argv[1:3])
    observe(out,work)
    renew(out,work)
