"""Compare a student's decision with its sponsor's on a fresh rollout."""
from pathlib import Path
import sys
import numpy as np
from schedule7 import OFF,COUNT,P,N,COST,TIMES,CASES,LENSES,path,premium
from valuation import save

PRICES=(.05,1.,10.,40.)
FEEDS=("personal","others","rule","one","all")
UNITS=np.array([len(TIMES.get(k,[])) for h,k in CASES])
MISSING=np.array([j=="exception" for j,k in CASES])


def se(x):
    return x.std(ddof=1)/np.sqrt(len(x))


def unpack(work,lens,s):
    u=[]
    values=[]
    for off in OFF:
        with np.load(path(work,off,s)) as r:
            u.append(r["raw"])
            values.append(r[lens])
    return np.vstack(u),np.concatenate(values,axis=1)


def observations(x):
    return x[:,:,:-1].sum(2)


def pilots(data,source):
    if source=="personal":return observations(data)
    if source=="others":
        first,second=np.split(observations(data),2,axis=1)
        banks=[np.repeat(g.mean(1,keepdims=True),COUNT,1) for g in (second,first)]
        return np.hstack(banks)
    return None


def pick(data,coeff,price,source):
    if source in ("rule","one"):
        return np.full(len(coeff),CASES.index(("exception","three" if source=="rule" else "start")))
    if source=="all":return (data*coeff-UNITS[:,None]*price).argmax(0)
    return (pilots(data,source)*coeff-UNITS[:,None]*price).argmax(0)


def report(work,out):
    assigned=[]
    orders=[]
    conflict=[]
    for lens in LENSES:
        u,sample=unpack(work,lens,0)
        v,test=unpack(work,lens,1)
        np.testing.assert_array_equal(u,v)
        counts=observations(test)
        assert counts.shape==(len(CASES),len(u))
        expected=premium(u,P)-COST
        ix=np.arange(len(u))
        for i,(kind,mode) in enumerate(CASES):
            d=counts[i]-counts[0]
            assigned.append(dict(lens=lens,kind=kind,mode=mode,
                extra=UNITS[i],purchases=counts[i].mean(),end=test[i,:,-1].mean(),
                sponsor=-COST*d.mean(),se=COST*se(d),owner=(expected*d).mean(),
                owner_se=se(expected*d),helped=(d<0).sum(),hurt=(d>0).sum()))
        for price in PRICES:
            for source in FEEDS:
                chosen=[]
                for who,coeff in (("sponsor",np.full(len(u),-COST)),("owner",expected)):
                    pickset=counts if source=="all" else sample
                    a=pick(pickset,coeff,price,source)
                    chosen.append(a)
                    pay=UNITS[a]*price
                    diff=counts[a,ix]-counts[0]
                    net=diff*coeff-pay
                    sunk=UNITS.sum()+len(CASES)*N
                    orders.append(dict(lens=lens,price=price,source=source,who=who,
                            order=(a!=0).sum(),extra=UNITS[a].mean(),miss=MISSING[a].sum(),
                            net=net.mean(),se=se(net),win=(net>0).sum(),loss=(net<0).sum(),
                            tenth=np.quantile(net,.1),break_even=net.mean()/sunk,
                            sponsor=(-COST*diff-pay).mean(),owner=(expected*diff-pay).mean()))
                a,b=chosen
                extra=counts[b,ix]-counts[a,ix]
                fee=(UNITS[b]-UNITS[a])*price
                conflict.append(dict(lens=lens,price=price,source=source,
                        diff=(a!=b).sum(),both=((a>0)&(b>0)).sum(),
                        spare=extra.mean(),owner=(expected*extra-fee).mean(),
                        sponsor=(COST*extra+fee).mean()))
    save(out/"record_value.csv",assigned)
    save(out/"record_orders.csv",orders)
    save(out/"record_disputes.csv",conflict)


if __name__=="__main__":
    report(Path(sys.argv[1]),Path(sys.argv[2]))
