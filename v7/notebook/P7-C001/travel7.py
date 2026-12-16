"""Six frozen tests of information about a future goal outside the development games."""
from pathlib import Path
import sys
from scipy.stats import t
import numpy as np
from purpose_test import (choose,reward,load,reduce,profiles,WORLD,GOALS,NAMES,se,save)
from license7 import profile

HOLDS=NAMES[4:]
N=48
BASE=6101


def differences(raw,fee=.005):
    v,u=raw.transpose(1,0,2,3,4)
    out={}
    for label,s in (("pilot",v),("exact",u)):
        x=[choose(s,"all",fee,k) for k in ("blind","axis","purpose")]
        now=[reward(u,j,fee) for j in x]
        free=reward(u,choose(s,"free",0,"purpose"),0)
        h=now[-1]-free
        out[label+"_a"]=(now[1]-now[0]).mean((1,2))
        out[label+"_d"]=(now[2]-now[1]).mean((1,2))
        out[label+"_opp"]=(x[2][:,:,0]!=x[2][:,:,1]).mean(1)
        out[label+"_transfer"]=h[:,4:].mean((1,2))
        out[label+"_all"]=h.mean((1,2))
    return out


def collect(work):
    values={}
    summary=[]
    individuals=[]
    full=[]
    goals=[]
    orders=[]
    for g in HOLDS:
        v,z,ns=load(work,g,BASE,N)
        full.extend(r for r in reduce(work,g,first=BASE,n=N)
                    if r["menu"] in ("all","free") and r["fee"]==.005)
        goals.extend(profiles(work,g,first=BASE,n=N))
        panel,_=profile(work,g,first=BASE,count=N)
        orders.extend(r for r in panel if r["fee"]==.005 and r["policy"]=="market")
        for k,n in enumerate(ns):
            for i,law in enumerate(WORLD):
                d=differences(v[:,k,:,0,:,i])
                for x,a in d.items():
                    summary.append(dict(game=g,n=n,world=law,index=x,value=a.mean(),se=se(a)))
                if n==64:
                    for j in range(N):
                        individuals.append(dict(game=g,world=law,id=BASE+j,**{x:a[j] for x,a in d.items()}))
                    values[g,law]=d
    return values,summary,individuals,full,goals,orders


def tests(values):
    def avg(tag,k="control"):
        return np.stack([values[g,k][tag] for g in HOLDS]).mean(0)
    action=avg("exact_d")
    first=values["claims","control"]["pilot_transfer"]
    second=values["delivery","control"]["pilot_transfer"]
    family=(("axis_exact",avg("exact_a")-2*action,.010,.003),
            ("axis_pilot",avg("pilot_a")-avg("pilot_d"),.009,.003),
            ("direction",action-avg("exact_d","chance"),.002,.0003),
            ("switch",avg("exact_opp"),.40,.20),
            ("claims",first,.007,.001),
            ("delivery",first-second,.005,.001))
    for name,x,forecast,cut in family:
        assert x.shape==(N,)
        delta=se(x)*t.ppf(1-.025/len(family),N-1)
        yield dict(test=name,n=N,predict=forecast,cut=cut,value=x.mean(),
             lo=x.mean()-delta,hi=x.mean()+delta,positive=(x>1.e-10).sum(),
             passes=int(x.mean()-delta>cut))


def report(work,out):
    v,summary,indiv,full,goals,orders=collect(work)
    save(out/"purpose_checks.csv",list(tests(v)))
    save(out/"travel_effects.csv",summary)
    save(out/"travel_units.csv",indiv)
    save(out/"travel_jobs.csv",full)
    save(out/"travel_goals.csv",goals)
    save(out/"travel_advance.csv",orders)


if __name__=="__main__":
    report(Path(sys.argv[1]),Path(sys.argv[2]))
