"""Preserve the purchase rate at each relevant state or only across the whole task."""
from pathlib import Path
import sys
import numpy as np
from premium import workfile
from wager7 import policies
from valuation import WIDTHS,save

FEES=(0.,.005,.02)
MIX=(.25,.5,.75)
TARGETS=("independent","obsolete","substitute","linked","rare","same")


def value(v,t,l,h):
    return (t-l)*(v-(t+l)*.5)/(h-l)


def compare(x,y,name,l,h,b):
    # Shape N by case. Cases equally likely. Old and revised values may be outside range.
    n=len(x)
    tx=x.clip(l,h)
    ty=y.clip(l,h)
    z=(1-b)*tx+b*ty
    q=z.mean(1,keepdims=True)
    u=(1-b)*x+b*y
    agree=u.clip(l,h)
    gap=((1-b)*(tx-z)**2+b*(ty-z)**2).mean(1)/(2*(h-l))
    total=gap+z.var(1)/(2*(h-l))
    fine=[]
    coarse=[]
    lottery=[]
    for v in (x,y):
        lottery.append(((1-b)*value(v,tx,l,h)+b*value(v,ty,l,h)).mean(1))
        fine.append(value(v,z,l,h).mean(1)-lottery[-1])
        coarse.append(value(v,q,l,h).mean(1)-lottery[-1])
        np.testing.assert_allclose(fine[-1],gap,atol=1.e-12)
        cov=((v-v.mean(1,keepdims=True))*(z-q)).mean(1)
        np.testing.assert_allclose(coarse[-1],total-cov/(h-l),atol=1.e-12)
    vx=value(u,tx,l,h).mean(1)
    vy=value(u,ty,l,h).mean(1)
    best=value(u,agree,l,h).mean(1)-np.maximum(vx,vy)
    assert best.min()>-1.e-10
    if l==-1:
        ideal=((x-y)**2).mean(1)/(2*(h-l))
        np.testing.assert_allclose(vx-vy,(1-2*b)*ideal,atol=1.e-12)
        np.testing.assert_allclose(best,min(b,1-b)**2*ideal,atol=1.e-12)
    use=gap[:n//2] if name=='linked' else gap
    for fee in FEES:
        a,c=coarse
        yield dict(pair=name,low=l,high=h,weight=b,fee=fee,
            choose_old=(vx-vy>fee+1.e-10).sum(),choose_new=(vy-vx>fee+1.e-10).sum(),
            improve=best.mean(),blend=(best>fee+1.e-10).sum(),
            buy=(q.mean()-l)/(h-l),saving=gap.mean(),se=use.std(ddof=1)/np.sqrt(len(use)),
            lower=np.quantile(gap,.1),both=(gap>fee+1.e-10).sum(),
            pooled_old=a.mean(),pooled_new=c.mean(),
            pooled_both=(np.minimum(a,c)>fee+1.e-10).sum(),
            veto=(np.minimum(a,c)<-1.e-10).sum(),lose=(np.maximum(a,c)<-1.e-10).sum())


def report(work,out):
    demo=np.array([[.10,.60]])
    test=list(compare(np.tile(demo,(2,1)),np.tile(demo-.10,(2,1)),"demo",0,.60,.50))[0]
    np.testing.assert_allclose([test["saving"],test["pooled_old"],test["pooled_new"]],
                               [1/480,-.05,-.05])
    rows=[]
    for w in WIDTHS:
        data=workfile(work,w,"zero")
        x=policies(data["linked"][-1])
        for key in TARGETS:
            y=x if key=="same" else policies(data[key][-1])
            if key=="linked":y=np.roll(y,len(y)//2,axis=0)
            for l,h in ((-1,1),(0,.60)):
                for b in MIX:
                    for row in compare(x,y,key,l,h,b):rows.append(dict(width=w,**row))
    save(out/"joint.csv",rows)


if __name__=="__main__":
    report(Path(sys.argv[1]),Path(sys.argv[2]))
