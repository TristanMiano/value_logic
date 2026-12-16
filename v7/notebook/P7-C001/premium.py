"""Value of the spare itself and of replacing it, following a practical assessment."""
from pathlib import Path
import sys
import numpy as np
from valuation import SCENES,COUNT,PRIORS,WIDTHS,STEPS,BRANCHES,PHASES,save,location

COST=.20
COURSES=("pre",)+PHASES+BRANCHES+tuple("back_"+k for k in BRANCHES)


def price(v):
    a,b,c,d=v.transpose()
    return dict(live=d-a,dead=c-a,assured=d-b,
        value=.5*((c-a)+(d-b)),floor=np.minimum(c-a,d-b),
        preserve=np.minimum(b-a,d-c),benefit=b-a,
        rescue=d-c,rating=(np.maximum(abs(a),abs(d-.60))<.01))


def describe(v):
    a=price(v)
    data={}
    for key,x in a.items():
        data[key]=np.mean(x)
        if key in ("live","dead","assured","value","floor","preserve"):
            data[key+"_yes"]=np.sum(x>COST)
            data[key+"_se"]=np.std(x,ddof=1)/8
    data["both"]=np.sum((a["floor"]>COST)&(a["preserve"]>COST))
    data["capable"]=np.sum(a["rating"]&(a["floor"]>COST))
    data["range"]=np.sum((v.min(1)<-.01)|(v.max(1)>.61))
    data["clipped"]=np.sum(price(v.clip(0,.60))["floor"]>COST)
    return data


def workfile(work,w,prior,offset=2001):
    with np.load(location(work,prior,w,offset)) as z:
        return {k:z[k].astype(float) for k in COURSES}


def report(work,out):
    summary=[]
    final=[]
    shifts=[]
    for prior in PRIORS:
        for w in WIDTHS:
            data=workfile(work,w,prior)
            ref=data["linked"][-1]
            initial=data["pre"][-1]
            for key,v in data.items():
                if key in PHASES:np.testing.assert_array_equal(v[0],initial)
                if key in BRANCHES:np.testing.assert_array_equal(v[0],ref)
                if key.startswith("back_"):
                    np.testing.assert_array_equal(v[0],data[key[5:]][-1])
                meta=dict(prior=prior,width=w,course=key)
                for j,m in enumerate(STEPS):
                    if j==len(STEPS)-1 or prior=="zero" or key=="linked":
                        summary.append(dict(**meta,t=m,**describe(v[j])))
                pr=price(v[-1])
                for i,(a,b,c,d) in enumerate(v[-1]):
                    final.append(dict(**meta,start=2001+i,u00=a,u01=b,u10=c,u11=d))
                for target in ("floor","dead","assured","preserve"):
                    cmp=price(initial if key in PHASES else ref)[target]
                    old=cmp>COST
                    now=pr[target]>COST
                    x=pr[target]-cmp
                    shifts.append(dict(**meta,target=target,before=old.sum(),
                          after=now.sum(),enter=(now&~old).sum(),exit=(~now&old).sum(),
                          change=x.mean(),se=x.std(ddof=1)/8))
    save(out/"premiums.csv",summary)
    save(out/"valuations.csv",final)
    save(out/"revision.csv",shifts)


if __name__=="__main__":
    report(Path(sys.argv[1]),Path(sys.argv[2]))
