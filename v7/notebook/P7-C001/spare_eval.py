"""Pair identical private decision rules under different coincidence laws."""
from pathlib import Path
import sys
import numpy as np
from scipy.stats import t,beta
from spare import load,panels,STEPS,SEEDS,CASES,WIDTHS,MIX,PRICES,save


def mean(a):
    return a.mean(axis=1)


def summarize(a):
    return dict(avg=a.mean(),se=a.std(ddof=1)/8,p10=np.quantile(a,.1),
                p90=np.quantile(a,.9))


def behaviors(p,y,weight,price):
    buy=(.60*p>price)
    yes=buy@(weight*y*2)
    no=buy@(weight*(1-y)*2)
    # Conditional decision probabilities given a useful or useless spare.
    m=yes+no-1
    d=yes-no
    earn=.5*((.60-price)*yes-price*no)
    ach=.5*(yes+1-no)
    abs_err=np.abs(p-y)@weight
    decision_change=(buy!=buy[:,:,:1])@weight
    flip=(buy!=np.concatenate([buy[:,:,:1],buy[:,:,:-1]],axis=2))@weight
    pred=dict(earn=mean(earn),acc=mean(ach),mae=mean(abs_err),
              worst=earn.min(1),freq=.5*(1+mean(m)),hit=mean(yes),false=mean(no),
              change=mean(decision_change),flip=mean(flip),bias=m.prod(1),skill=d.prod(1))
    return pred,yes,no


def shared(hits,misses,r):
    a,b=hits[:,0],hits[:,1]
    c,d=misses[:,0],misses[:,1]
    both=(r*(a*b+c*d)+(1-r)*(a*d+b*c))/2
    same=2*both+1-(a+b+c+d)/2
    positive=r*a*b/2
    correct=(r*(a*b+(1-c)*(1-d))+(1-r)*(a*(1-d)+b*(1-c)))/2
    return dict(both=both,agree=same,profitable=positive,right=correct)


def report(work,out):
    rows=[]
    cases={}
    info=[]
    for case,d in CASES:
        x,y,weight=panels(case,d)
        np.testing.assert_allclose(weight@y,.5)
        for w in WIDTHS:
            p=load(work,case,d,w)
            for price in PRICES:
                base,a,b=behaviors(p,y,weight,price)
                for r in MIX:
                    z=shared(a,b,r)
                    np.testing.assert_allclose(z["agree"],
                         (1+base["bias"]+(2*r-1)*base["skill"])/2,atol=1e-12)
                    for i,step in enumerate(STEPS):
                        if price!=.20 and step!=STEPS[-1]:continue
                        row=dict(case=case,d=d,width=w,price=price,r=r,t=step)
                        for k,v in {**base,**z}.items():
                            a1=v[:,i]
                            row[k]=a1.mean()
                            if k in ("earn","acc","agree"):
                                row[k+"_se"]=a1.std(ddof=1)/8
                                row[k+"_p10"]=np.quantile(a1,.1)
                        rows.append(row)
                    if case=="raw" and d==4 and price==.2:
                        cases[w,r]={k:v[:,-1] for k,v in {**base,**z}.items()}
            unc=p[:,:,-1]
            for k,seed in enumerate(SEEDS):
                for j in range(2):
                    scores=unc[k,j]
                    info.append(dict(case=case,d=d,width=w,seed=seed,agent=j,
                         useful=(scores@(weight*y*2)),bad=(scores@(weight*(1-y)*2)),
                         pmin=scores[y==1].min(),pmax=scores[y==0].max(),
                         mae=abs(scores-y)@weight,
                         acc=(((.6*scores>.20)==y)@weight)))
    save(out/"spares.csv",rows)
    save(out/"compatibility.csv",info)

    tests=[]
    pairs=[dict(seed=s) for s in SEEDS]
    for key,r,direction,name,cut in (
        ("earn",1,1,"payoff",.015),("acc",1,1,"accuracy",.05),
        ("agree",1,1,"shared",.1),("agree",0,-1,"opposed",.1),
        ("earn",1,0,"level",.19)):
        x=cases[64,r][key]
        if direction:x=direction*(x-cases[4,r][key])
        for pair,value in zip(pairs,x):pair[name]=value
        m=x.mean()
        se=x.std(ddof=1)/8
        h=t.ppf(1-.025/5,63)*se
        success=np.sum(x>cut)
        # Different estimand. Distribution-free independent-population probability.
        lb=beta.ppf(.05/5,success,65-success) if success else 0.
        tests.append(dict(test=name,estimate=m,se=se,lo=m-h,hi=m+h,
           cut=cut,passed=int(m-h>cut),success=success,p_lb=lb,
           lowest=x.min(),highest=x.max()))
    save(out/"spare_checks.csv",tests)
    save(out/"spare_changes.csv",pairs)


if __name__=="__main__":
    report(Path(sys.argv[1]),Path(sys.argv[2]))
