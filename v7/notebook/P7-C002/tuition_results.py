"""Paired estimates for tuition_plan.md, including exposure and alternative menus."""
from pathlib import Path
import sys
import numpy as np
from scipy.stats import t
from fit_tuition import SITES,WIDTHS,SIZE,FIRST,location
from tutor_market import (S,H,C,PLUS,RIVAL,MORN,TASK,MENU,tape,summaries)
from school import save

ARCHIVES=("own","matched","common","selected","fixed")
COMPANIES=("score","hidden","both","pair","special","trained","all","raw")
SEEDS=range(FIRST,FIRST+SIZE)


def per_seed(rows,case,x,test,margin):
    assert x.shape==(SIZE,)
    se=x.std(ddof=1)/np.sqrt(len(x))
    m=x.mean()
    radius=t.ppf(1-.05/16,SIZE-1)*se
    rows.append(dict(test=case,question=test,n=len(x),estimate=m,se=se,
                     lower=m-radius,upper=m+radius,threshold=margin,
                     passed=int(m-radius>margin),fraction=(x>margin).mean()))


def tables(tmp,site,w):
    paired=[]
    choices=[]
    assigned=[]
    by_person=[]
    modes=("fixed","update")
    policy={}
    gross={}
    with np.load(location(tmp,site,w)) as z:
        d=int(z["delay"])
        for mode in modes:
            p=z[mode]
            assert p.shape[0]==SIZE
            g=p[:,:,d:,:].mean(2)
            gross[mode]=g
            supplement={j:z[j] for j in ("transductive","mean_effect",
                        mode+"_limit","positive","corr","fitloss")}
            for i,role in enumerate(("mid","quiet")):
                for j,name in enumerate(MENU):
                    val=g[:,i,j]
                    typ="direct"
                    source=name
                    if S<=j<C:
                        typ="score" if j<H else "hidden"
                        source=TASK[(j-S)%len(TASK)]
                    record=dict(site=site,width=w,reading=mode,role=role,kind=typ,source=source,
                        n=SIZE,gain=val.mean(),sd=val.std(ddof=1),
                        lower_decile=np.quantile(val,.1),above_fee=(val>.04).mean(),
                        net_over_raw=(val-g[:,i,C+1]).mean())
                    for key,values in supplement.items():
                        marker="limited" if key.endswith("_limit") else key
                        record[marker]=""
                        if S<=j<H:
                            part=values[:,i,j-S] if values.ndim==3 else values[:,j-S]
                            if marker in ("mean_effect","transductive") and mode!="fixed":
                                continue
                            record[marker]=part.mean()
                    assigned.append(record)
            studies=[("both",a) for a in ARCHIVES]+[(k,"own") for k in COMPANIES if k!="both"]
            for company,archive in studies:
                hist=tape(p,d,SEEDS,company,archive)
                for window,measures in summaries(hist):
                    policy[mode,company,archive,window]=measures
                    net=measures["net"]
                    choices.append(dict(site=site,width=w,reading=mode,offer=company,
                        archive=archive,window=window,n=SIZE,sd_net=net.std(ddof=1),
                        p10_net=np.quantile(net,.1),both_gain=(measures["both_net"]>0).mean(),
                        **{k:a.mean() for k,a in measures.items()}))
            # Exposure of each service, separately for the two roles.
            chosen,cash,est,days,fees=tape(p,d,SEEDS)
            assert chosen.shape[1]==2
            for role in (0,1):
                for j,source in enumerate(MENU):
                    take=chosen[:,role]==j
                    gain=cash[:,role,:,0]
                    denom=(take*days).sum()
                    by_person.append(dict(site=site,width=w,reading=mode,role=role,source=source,
                        paid_dates=int(denom),share=np.average(take.mean(0),weights=days),
                        net_if_chosen=(gain*take*days).sum()/max(denom,1),
                        gain_at_assignment=g[:,role,j].mean(),
                        belief=np.average(est[:,role,:,j].mean(0),weights=days)))
    old=gross["fixed"]
    new=gross["update"]
    diff=old[:,:,S+PLUS]-old[:,:,S+RIVAL]
    dnew=new[:,:,S+PLUS]-new[:,:,S+RIVAL]
    def get(key,mode="update",company="both",archive="own"):
        return policy[mode,company,archive,"all"][key]
    if w==16 and site=="road":
        for i in range(2):
            per_seed(paired,i+1,diff[:,i],"traffic contrast "+str(i),.18)
        per_seed(paired,7,get("same_task",archive="common")-get("same_task"),
                 "traffic full audits vs disjoint",.08)
        per_seed(paired,8,get("net",company="all")-get("net",company="raw"),
                 "traffic full menu vs direct",.025)
    if w==16 and site=="power":
        for i in range(2):
            per_seed(paired,i+3,-diff[:,i],"power average "+str(i),.10)
        per_seed(paired,5,(dnew-diff).mean(1),"power change of difference",.15)
        per_seed(paired,6,get("net")-get("net","fixed"),"power purchase change",.15)
    changes=[]
    for name,v in (
        ("mid order",dnew[:,0]),("quiet order",dnew[:,1]),
        ("both rank contrast higher",np.all(dnew>0,1).astype(float)),
        ("both flip",np.all((dnew>0)&(diff<0),1).astype(float)),
        ("same evidence",get("same_task",archive="matched")-get("same_task")),
        ("more evidence",get("same_task",archive="common")-get("same_task",archive="matched")),
        ("selective net",get("net",archive="selected")-get("net",archive="common")),
        ("selective agreement",get("same_task",archive="selected")-get("same_task",archive="common")),
        ("gain over direct",get("net",company="all")-get("net",company="raw")),
        ("change in direct only",get("net",company="raw")-get("net","fixed","raw")),
        ("same teacher gain over no switch",get("net")-get("net",archive="fixed")),
        ("hidden after average",(new[:,:,H+RIVAL]-new[:,:,S+RIVAL]).mean(1)),
        ("hidden after contrast",(new[:,:,H+PLUS]-new[:,:,S+PLUS]).mean(1))):
        changes.append(dict(site=site,width=w,contrast=name,
                      value=v.mean(),se=v.std(ddof=1)/np.sqrt(SIZE),positive=(v>0).mean()))
    return paired,choices,assigned,by_person,changes


def main(tmp,out):
    results=[tables(tmp,site,w) for w in WIDTHS for site in SITES]
    names=("tuition_tests","tuition_choices","tuition_gains","tuition_people","tuition_changes")
    for name,group in zip(names,zip(*results)):
        rows=[row for sample in group for row in sample]
        if name==names[0]:
            rows.sort(key=lambda r:r["test"])
            print([(x["test"],x["passed"]) for x in rows])
        save(out/(name+".csv"),rows)


if __name__=="__main__":
    main(*map(Path,sys.argv[1:]))
