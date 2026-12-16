"""Conditional performance in the independent three-round teaching study."""
import sys
from pathlib import Path
import numpy as np
from scipy.stats import t
from course_choice import (ALL,SWAP,RATE,REVERSE,LAW,CHANNELS,WORLDS,TASKS,load,pick,results,
                           eval_policy,summary,save,se,aggregates)

START,N=6601,64
CASES={"named":slice(4),"new":slice(4,None),"any":slice(None)}


def data(work,g):
    x=load(work,g,START,N)
    prior=load(work,g,6501,8)[:,:,0].mean(0)
    obs={k:x[:,:,i] for i,k in enumerate(LAW)}
    obs["archive"]=np.broadcast_to(prior,x[:,:,0].shape)
    obs["mixed"]=.2*obs["short"]+.8*prior
    return x,obs,obs["perfect"]


def courses(obs,test):
    d={}
    for k,r in obs.items():
        for menu in ["free","one","any","greedy"]:
            a,b,c=eval_policy(r,test,"any" if menu=="greedy" else menu,greedy=menu=="greedy")
            d[k,menu]=b
            if k=="market" and menu=="any":
                alt=results(test,REVERSE[a])
                d["market","reverse"]=alt[0].sum(-1)
                d["final","reverse"]=alt[1][:,:,-1]
                d["final","any"]=c
    assert (d["perfect","any"]>=d["perfect","one"]-1.e-9).all()
    return d


def blocks(d):
    # Each independent observation averages both signs of both distinctions.
    def diff(k,m="any",j=None,n="free",group="named"):
        return (d[k,m]-d[j or k,n])[:,CASES[group]].mean(1)
    return dict(plan=diff("market",n="greedy"),named=diff("market"),
        new=diff("market",group="new"),short=-diff("short",group="new"),
        pool=diff("mixed",j="short",n="any",group="new"),
        adapt=diff("mixed",j="archive",n="any",group="new"),
        order=diff("market",n="reverse"),final=diff("final",n="reverse"),
        breadth=diff("perfect",n="one",group="any"))


def assess(ds):
    def avg(k,games=WORLDS):
        return np.stack([ds[g][k] for g in games]).mean(0)
    def boards(k):return avg(k,WORLDS[:2])
    family=(("plan",boards("plan"),.020,.010),
            ("named",avg("named"),.09,.05),
            ("auction",ds["bids"]["new"]-boards("new"),.020,.008),
            ("short",boards("short"),.010,.003),
            ("pool",avg("pool"),.020,.006),
            ("adapt",avg("adapt"),.007,.001),
            ("order",boards("order"),.09,.05),
            ("breadth",.002-avg("breadth"),.0015,0))
    for k,a,forecast,cut in family:
        assert a.shape==(N,)
        hw=se(a)*t.ppf(1-.025/len(family),N-1)
        yield dict(test=k,n=N,forecast=forecast,cut=cut,mean=a.mean(),
           lo=a.mean()-hw,hi=a.mean()+hw,positive=(a>1.e-10).sum(),passes=int(a.mean()-hw>cut))


def patterns(g,obs,test):
    ideal=eval_policy(test,test)[1]
    for law,r in obs.items():
        a,v,f=eval_policy(r,test)
        counts=ALL[a]
        rev=results(test,REVERSE[a])[1][:,:,-1]
        one=eval_policy(r,test,"one")[1]
        free=eval_policy(r,test,"free")[1]
        greedy=eval_policy(r,test,greedy=True)[1]
        pay=counts>=3
        repeat=pay.sum(2)>1
        for name,ids in CASES.items():
            def mean(z):return z[:,ids].mean()
            yield dict(game=g,info=law,goals=name,**aggregates(a,v,f,ids,free,one,ideal),
                open=mean(pay[:,:,0]),later=mean(pay[:,:,1]),finish=mean(pay[:,:,2]),
                repeat=mean(repeat),leave=mean(pay[:,:,0]&~pay[:,:,2]),
                final_order=mean(f-rev),plan=mean(v-greedy),
                same_path=(a[:,ids][:,::2]==a[:,ids][:,1::2]).mean(),
                same_first=(counts[:,ids][:,::2,0]==counts[:,ids][:,1::2,0]).mean())


def report(work,out):
    ds,unit,views,menus={},[],[],[]
    for g in WORLDS:
        x,obs,test=data(work,g)
        ds[g]=d=blocks(courses(obs,test))
        unit.extend(dict(game=g,id=START+i,**{k:a[i] for k,a in d.items()}) for i in range(N))
        views.extend(patterns(g,obs,test))
        menus.extend(summary(x,g))
    save(out/"course_tests.csv",assess(ds))
    save(out/"course_units.csv",unit)
    save(out/"course_patterns.csv",views)
    save(out/"course_menus.csv",menus)


if __name__=="__main__":
    report(Path(sys.argv[1]),Path(sys.argv[2]))
