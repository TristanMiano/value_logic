"""Subscribers choose whether to pay for timely information.

After each date's outcomes settle, that date's morning observation also
becomes public to everyone, including non-subscribers. A sale buys timeliness.
"""
import sys
from pathlib import Path
import numpy as np
from audience import (branch, unit, curve, at, active, agreement, pieces, integrate,
                      common_scores)
from city_test import omit
from rentals import cities


def evaluate(info):
    scale=unit(info)
    start=info["split"]
    daily=curve(info["y"],info["ref"],info["act"])/scale
    return daily[:start],daily[start:]


def schedule(dates,period=14):
    return [slice(i,min(i+period,dates)) for i in range(0,dates,period)]


def deals(info,fee=.04,window=56,period=14,live=True):
    # The calibrated rule can be replayed on the public archive at time zero.
    cal,days=evaluate(info)
    best=days.mean(0)
    rows=[]
    for order,index in enumerate(schedule(len(days),period),start=1):
        archive=np.r_[cal,days[:index.start]] if live else cal
        predicted=archive[-window:].mean(0)
        actual=days[index].mean(0)
        m=active(predicted,fee)
        realized=active(actual,fee)
        overlap=agreement(predicted,actual,fee)
        bought=pieces(predicted,fee)
        net=sum(integrate(actual,x,y)-fee*(y-x) for x,y in bought)
        optimum=sum(integrate(actual,x,y)-fee*(y-x) for x,y in pieces(actual,fee))
        raw=at(actual,[1.,.5,0.])
        take=(at(predicted,[1.,.5,0.])>fee).astype(int)
        rows.append(dict(order=order,n=index.stop-index.start,fee=fee,take=m,
                    gainers=realized,profitable=overlap,net=net,hindsight=optimum,
                    early_overlap=0. if order==1 else agreement(predicted,prev,fee),
                    renewed=agreement(predicted,cal[-window:].mean(0),fee),
                    overlap_full=agreement(predicted,best,fee),
                    mid=take[0],center=take[1],quiet=take[2],
                    both=take[0]*take[2],pair_only=take[0]*take[2]*(1-take[1]),
                    mid_net=(raw[0]-fee)*take[0],center_net=(raw[1]-fee)*take[1],
                    quiet_net=(raw[2]-fee)*take[2]))
        prev=predicted
    return rows


def average(rows,name):
    return sum(v["n"]*v[name] for v in rows)/sum(v["n"] for v in rows)


def summaries(info,fee=.04):
    estate=deals(info,fee)
    static=deals(info,fee,live=False)
    selected=estate[0]
    cal,later=evaluate(info)
    d=at(later,[1.,.5,0.])
    low=omit(d).min(0)
    reference=integrate(later.mean(0))
    assert all(e["net"]<=e["hindsight"]+1.e-10 for e in estate)
    assert all(e["profitable"]<=e["take"]+1.e-10 for e in estate)
    return dict(fee=fee,mid_min14=low[0],center_min14=low[1],quiet_min14=low[2],
                first=selected["take"],last=estate[-1]["take"],
                mean_take=average(estate,"take"),mean_profit=average(estate,"profitable"),
                value=average(estate,"net"),static=average(static,"net"),
                universal=reference-fee,hindsight=average(estate,"hindsight"),
                renewing=average(estate[1:],"early_overlap"),first_retained=estate[-1]["renewed"],
                mid_rate=average(estate,"mid"),center_rate=average(estate,"center"),
                quiet_rate=average(estate,"quiet"),both=average(estate,"both"),
                pair_only=average(estate,"pair_only"),mid_net=average(estate,"mid_net"),
                center_net=average(estate,"center_net"),quiet_net=average(estate,"quiet_net"))


if __name__=="__main__":
    for tag,df in cities(Path(sys.argv[1])).items():
        s=common_scores(df)
        for name in ("am","contrast","average","public_joint"):
            info=branch(s,name)
            result=summaries(info)
            print(tag,name,{k:round(float(x),4) for k,x in result.items()
                            if k in ("first","last","mean_take","mean_profit","value","static",
                                     "mid_rate","quiet_rate","center_rate","both","mid_net","quiet_net")})
