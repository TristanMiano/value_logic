"""Introduction and removal of a real price on early lottery news."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.io import loadmat

from posted_source import fingerprint


FINGERPRINTS={"exp1":"7b668969aaaec56a5aeb6adc34a15c642f5117a19b5dff0b7d2c2e025f2bbaca",
              "exp2":"517a196e812fa6e4c4ebd31df0f1a9ac9052c4a63aed4c1c476268cc6891dc39"}


def trial_table(directory):
    if fingerprint(directory)!=FINGERPRINTS[directory.name]:
        raise ValueError("Unexpected Bennett archive "+directory.name)
    trials=[]
    excluded=0
    for person, path in enumerate(sorted(directory.glob("*.mat"))):
        # Only task records are needed. The archive's participant-information structure is unused.
        log=loadmat(path,variable_names=["trialLog"],simplify_cells=True)["trialLog"]
        bad=sum(t.isCatchTrial==1 and np.size(t.catchCaught)>0 and t.catchCaught==0 for t in log.flat)
        if bad>2:
            excluded+=1
            continue
        schedule=bytes(int(t.decrement) for t in log.flat)
        schedule+=bytes(int(getattr(events[0],"drawInterval",3)) for events in log)
        seq=sha256(schedule).hexdigest()[:8]
        for block,events in enumerate(log):
            previous=None
            for ordinal,t in enumerate(events):
                if t.response=="None":
                    previous=None
                    continue
                assert t.response in ("Info","No Info")
                info=int(t.response=="Info")
                cost=int(t.decrement)
                paid=int(t.winnings)
                if paid>0:
                    assert paid==t.startAmount-info*cost
                trials.append(dict(person=person,block=block+1,ordinal=ordinal,price=cost,
                                   info=info,prev=previous,rate=int(getattr(t,"drawInterval",3)),
                                   charge=info*cost*(paid>0),payout=paid,sequence=seq))
                previous=cost
    return pd.DataFrame(trials),excluded


def paired_compare(pivot,a,b):
    z=pivot[[a,b]].dropna()
    delta=z[a]-z[b]
    return (len(z), *(round(float(v),4) for v in (z[a].mean(),z[b].mean(),delta.mean(),delta.median())),
            int(sum(delta>1e-10)),int(sum(delta< -1e-10)))


def heterogeneity(d,pivot):
    """Follow-up: repeatability and cancellation in the apparent response to price removal."""
    seq=d.groupby("person").sequence.first()
    for current in (0,5):
        delta=(pivot[5,current]-pivot[0,current]).dropna()
        groups=delta.groupby(seq).mean()
        print("  previous 5 vs 0 at current",current,"mean absolute paired change / sequence-mean range",
              *(round(float(v),4) for v in (delta.abs().mean(),groups.min(),groups.max())))
    b=d[d.price==5].pivot_table(index="person",columns=d.block>3,values="info")
    print("  buy at expensive offer >= half in both periods / <= half in both / always in both",
          int(((b[True]>=.5)&(b[False]>=.5)).sum()),int(((b[True]<=.5)&(b[False]<=.5)).sum()),
          int(((b[True]==1)&(b[False]==1)).sum()))
    # A broad indicator that pays for the *same* real opportunity in each half.
    paid=d.groupby(["person",d.block>3]).charge.sum().unstack()
    print("  people paying something in both periods",int(((paid[True]>0)&(paid[False]>0)).sum()))
    # Reproduce the crude expected-money-only comparison on realized positive awards.
    forfeited=d.charge.sum()
    available=d.loc[d.payout>0,"payout"].sum()+forfeited
    print("  share of obtainable positive awards given up to see information",round(forfeited/available,5))


def summarize(d,excluded):
    print("people / choices / exclusions",d.person.nunique(),len(d),excluded)
    by_price=d.pivot_table(index="person",columns="price",values="info")
    means=by_price.mean()
    print("current posted cost; person-weighted uptake",means.round(5).to_dict())
    print("stake .5 on win: empirical monotone-demand positive-value bounds (cents)")
    lower=sum(.5*(hi-lo)*means[hi] for lo,hi in ((0,1),(1,3),(3,5)))
    upper=sum(.5*(hi-lo)*means[lo] for lo,hi in ((0,1),(1,3),(3,5)))
    print(round(lower,5),round(upper,5))
    sums=d.groupby("person")[["charge","payout"]].sum()
    print("real charges per person cents: mean, median, range; paid positive",
          sums.charge.mean(),sums.charge.median(),int(sums.charge.min()),int(sums.charge.max()),
          int((sums.charge>0).sum()),"sum",int(sums.charge.sum()))
    pivot=d.pivot_table(index="person",columns=["prev","price"],values="info")
    # The first two contrast current price with history held fixed. Last two contrast history.
    for a,b in (((0,0),(0,5)),((5,0),(5,5)),((5,0),(0,0)),((5,5),(0,5))):
        print("pair (previous,current)",a,b,"n / two rates / mean,median diff / positive,negative",
              paired_compare(pivot,a,b))
    heterogeneity(d,pivot)
    first=d[(d.block<=3)&(d.price==0)].groupby("person").info.mean()
    later=d[d.block>3].pivot_table(index="person",columns="price",values="info")
    for label,mask in (("early seek",first>.5),("early avoid",first<.5),("tie",first==.5)):
        z=later.loc[first[mask].index]
        if len(z):
            print("free starts",label,len(z),"later free / expensive",
                  round(z[0].mean(),4),round(z[5].mean(),4))
    if d.rate.nunique()>1:
        speed=d.pivot_table(index="person",columns=["rate","price"],values="info")
        for p in (0,1,3,5):
            print("fast minus slow, same price",p,paired_compare(speed,(1,p),(5,p)))


def main():
    p=ArgumentParser(description=__doc__)
    p.add_argument("directory",type=Path)
    root=p.parse_args().directory
    for exp in ("exp1","exp2"):
        print(exp)
        summarize(*trial_table(root/exp))


if __name__=="__main__":
    main()
