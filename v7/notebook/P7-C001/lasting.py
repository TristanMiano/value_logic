"""Operations, matched competence, stability and sharp dependence bounds for the backup experiment."""
from pathlib import Path
import sys
import numpy as np
from spare_long import LONG,track
from spare import load,panels,STEPS,SEEDS,PRICES,save
from spare_eval import behaviors,shared


def bounds(a,b):
    return abs(a+b-1),1-abs(a-b)


def package(p,w,ts,prices,details):
    x,y,weight=panels("raw",4)
    rows=[]
    for price in prices:
        d,yes,no=behaviors(p,y,weight,price)
        agree=shared(yes,no,1.)["agree"]
        apart=shared(yes,no,0.)["agree"]
        lo1,hi1=bounds(yes[:,0],yes[:,1])
        lo2,hi2=bounds(no[:,0],no[:,1])
        lo3,hi3=bounds(no[:,0],yes[:,1])
        lo4,hi4=bounds(yes[:,0],no[:,1])
        buy=p*.60>price
        acc=(buy==y)@weight
        cue=(buy==(x[:,4]>0))@weight
        perfect=acc>1-1e-9
        for t,k in enumerate(ts):
            out=dict(width=w,t=k,price=price,perfection=perfect[:,:,t].sum(),
              copies=(cue[:,:,t]>1-1e-9).sum(),prev=0 if t==0 else (buy[:,:,t]!=buy[:,:,t-1]).any(2).sum(),
              macs=k*128*(12*w+w*w+w),tenth=np.quantile(acc[:,:,t],.1))
            for label,stat in dict(**d,same=agree,opposite=apart,lo_shared=(lo1+lo2)/2,
                    hi_shared=(hi1+hi2)/2,lo_split=(lo3+lo4)/2,hi_split=(hi3+hi4)/2).items():
                a=stat[:,t]
                out[label]=a.mean()
                out[label+"_se"]=a.std(ddof=1)/8
            rows.append(out)
        if price==.20:
            for i,seed in enumerate(SEEDS):
                for j in range(2):
                    pp=p[i,j]
                    v=perfect[i,j]
                    first=int(np.argmax(v)) if v.any() else -1
                    details.append(dict(width=w,seed=seed,who=j,
                        initial=acc[i,j,0],last=acc[i,j,-1],
                        last_cue=cue[i,j,-1],
                        first=-1 if first<0 else ts[first],
                        lost=int(first>=0 and not v[first:].all()),
                        ever_change=int((buy[i,j]!=buy[i,j,0]).any()),
                        late_change=int((buy[i,j,-3:]!=buy[i,j,-3]).any()),
                        price_shift=np.sum(np.abs(pp[-1]-pp[-3])*weight)*.60,
                        stable_error=int((not v[-1]) and (buy[i,j,-3:]==buy[i,j,-3]).all())))
    return rows


def report(work,out):
    hist=np.stack([[np.load(track(work,s,j)) for j in range(2)]
                   for s in SEEDS]).astype(float).clip(0,1)
    wide=load(work,"raw",4,64)
    chosen=(0,20,33,50,100,200,400,800,2400)
    big=np.stack([hist[:,:,0] if t==33 else wide[:,:,STEPS.index(t)] for t in chosen],2)
    small=hist[:,:,1:]
    matching=[]
    details=[]
    rows=package(small,4,LONG,PRICES,details)
    rows+=package(big,64,chosen,PRICES,details)
    save(out/"long_spares.csv",rows)
    save(out/"extended.csv",details)
    x,y,weight=panels("raw",4)
    for ww,tt in ((33,2400),(200,14494),(2400,19200)):
        v=[]
        for p in (big[:,:,chosen.index(ww):][:,:,:1],small[:,:,LONG.index(tt):][:,:,:1]):
            d,a,b=behaviors(p,y,weight,.2)
            v.append(dict(**d,same=shared(a,b,1.)["agree"],opposite=shared(a,b,0.)["agree"]))
        row=dict(wide=ww,narrow=tt,ratio=ww*4928/(tt*68))
        for k in v[0]:
            a=(v[0][k]-v[1][k]).ravel()
            row.update({k:a.mean(),k+"_se":a.std(ddof=1)/8})
        matching.append(row)
    save(out/"training_budget.csv",matching)


if __name__=="__main__":
    report(Path(sys.argv[1]),Path(sys.argv[2]))
