"""Two thresholds, purchasing history and paid authority to revise jointly."""
import sys
from pathlib import Path
import numpy as np
from scipy.stats import t
from course_choice import save,se
from erase_test import INITIAL,A,B,ALL,FEES,FEASIBLE,OPTION,namefile

M=.15
COST=.04
FIRST=7101
SIZE=96
WIDTH=(8,32,96)


def panel(work,w,n=SIZE,base=FIRST):
    both=[]
    for i in range(base,base+n):
        with np.load(namefile(work,"count",i,w)) as db:
            # pool, retained fraction, initial teacher, plan, student
            data=db["returns"].sum(0)
            both.append(data[:,[4,0],:2])
    y=np.stack(both).transpose(0,5,3,1,2,4)-FEES
    return np.where(FEASIBLE,y,-np.inf)


def fixed(x):
    # x has axes draw, signed customer, pool, practice, continuation.
    value=x[:,:,0]
    y=value.round(11).argmax(-1)
    d,j=np.indices(y.shape[:2])
    def payoff(z):
        return np.stack([x[d,j,z,i,y[:,:,k]] for i,k in
                       ((0,0),(0,1),(1,0),(1,1))])
    u,v=payoff(0),payoff(1)
    l=u[2]-u[0]
    h=u[3]-u[1]
    target=u[3]-u[0]
    actual=v[3]-v[0]
    assert np.all((l<=target+1.e-10)&(target<=h+1.e-10))
    cond=x[:,:,1].max(-1)
    ideal=cond[:,:,1]-cond[:,:,0]
    base=cond[:,:,0]-v[0]
    return y,l,h,target,actual,ideal,base


def steady(l,h):
    low=np.clip(l,0,M)
    high=np.maximum(low,np.clip(h,0,M))
    w=(high-low)/M
    q=np.divide(low,M-high+low,out=np.full_like(low,.5),where=w<1.-1.e-12)
    var=q*(1-q)*(high-low)**2
    # Equivalent to taking policy frequency as the mean threshold.
    np.testing.assert_allclose(low*(1-q)+high*q,q*M,atol=1.e-10)
    return low,high,w,q,var/(2*M)


def gross(threshold,t):
    a=np.clip(threshold,0,M)
    return (t*a-.5*a*a)/M


def rollout(l,h,target,true,ideal,base,c=COST):
    # Treat prices at an endpoint as preserving the current practice.
    from_keep=(c<l-1.e-10).astype(float)
    from_erase=(c<=h+1.e-10).astype(float)
    joint=(c<target-1.e-10).astype(float)
    best=base+np.maximum(ideal-c,0.)
    f=true-c
    return dict(coexist=from_erase-from_keep,from_keep=from_keep,
           from_erase=from_erase,joint=joint,perfect=(ideal>c),
           lift=(joint-from_keep)*f,lift_erase=(joint-from_erase)*f,
           losses=best-joint*f,loss_separate=best-from_keep*f,
           adverse=(joint-from_keep)*f < -1.e-10)


def office(x):
    y,l,h,target,true,ideal,base=fixed(x)
    low,high,w,q,saved=steady(l,h)
    d=rollout(l,h,target,true,ideal,base)
    assert min(d["losses"].min(),d["loss_separate"].min())>-1.e-8
    old=gross(low,true)*(1-q)+gross(high,true)*q
    joint=gross(target,true)
    np.testing.assert_allclose(gross(M*q,true)-old,saved,atol=1.e-10)
    d.update(l=l,h=h,t=target,actual=true,w=w,p=q,gain=saved,buy=(saved>.001),
        ideal_gain=base+gross(ideal,ideal)-old,joint_gain=joint-old,
        joint_beats=((joint-old)>saved),k4=w**4,k16=w**16,k64=w**64,
        k128=w**128,stationary_noise=2*q*(1-q),
        changed_plan=(y[:,:,0]!=y[:,:,1]))
    for key in ("coexist","buy","joint"):
        d["both_"+key]=d[key].all(1)[:,None]
    for key in ("from_keep","from_erase","joint","t","p"):
        d["distance_"+key]=np.abs(d[key][:,:1]-d[key][:,1:])
    return {k:a.mean(1) for k,a in d.items()}


def tests(ds):
    a=ds[32,A]
    b=ds[32,B]
    c=ds[96,B]
    family=(("disagreement",b["coexist"]-a["coexist"],.60,.40),
         ("value",b["lift"],.025,.012),
         ("joint_history",b["both_coexist"],.45,.28),
         ("wider",c["coexist"]-b["coexist"],.20,.03),
         ("cheaper",b["lift"]-c["lift"],.016,.005),
         ("decay",b["k4"]-b["k64"],.15,.06),
         ("joint_demand",b["both_buy"],.22,.08),
         ("saving",b["gain"]-a["gain"],.0025,.001))
    for key,v,pred,cut in family:
        assert v.shape==(SIZE,)
        hw=t.ppf(1-.025/len(family),SIZE-1)*se(v)
        yield dict(test=key,n=SIZE,forecast=pred,cut=cut,mean=v.mean(),lo=v.mean()-hw,
            hi=v.mean()+hw,positive=(v>1.e-9).sum(),passes=int(v.mean()-hw>cut))


def report(work,out):
    ds,units,summary={},{},[]
    for w in WIDTH:
        value=panel(work,w)
        for a in (A,B):
            ds[w,a]=d=office(value[:,:,INITIAL.index(a)])
            meta=dict(width=w,teacher=OPTION[a])
            summary.append(dict(**meta,**{k:z.mean() for k,z in d.items()}))
            for i in range(SIZE):
                units[w,a,i]=dict(**meta,id=FIRST+i,**{k:z[i] for k,z in d.items()})
    save(out/"office_units.csv",units.values())
    save(out/"office_checks.csv",tests(ds))
    save(out/"office_table.csv",summary)


if __name__=="__main__":
    report(Path(sys.argv[1]),Path(sys.argv[2]))
