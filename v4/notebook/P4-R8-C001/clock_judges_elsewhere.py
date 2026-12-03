"""Check whether selective clock lookups travel to another laboratory."""
from collections import defaultdict
from functools import lru_cache

import numpy as np

from clock_names import evaluate
from metrology_archive import ORIGINS
from metrology_clocks import quarter


def bucket(n):
    return 2 if n==2 else 3 if n<=5 else 6


def main():
    data=[evaluate(quarter(i),10)[1] for i in ORIGINS]
    train=[g for groups in data[:12] for g in groups if g.n>1]
    hold=data[12:]
    all_labs=sorted({g.key[0] for groups in hold for g in groups})
    @lru_cache(None)
    def fit(rule,lab,model,band):
        live=[g for g in train if rule=="own" or g.key[0]!=lab]
        overall=np.average([g.gain for g in live],weights=[g.mass for g in live])
        if rule=="pooled":
            return overall
        if rule=="own":
            chosen=[g for g in live if g.key==(lab,model)]
        else:
            chosen=[g for g in live
                    if (rule not in ("hardware","both") or g.key[1]==model)
                    and (rule not in ("size","both") or bucket(g.n)==band)]
        return (sum(g.gain for g in chosen)+5*overall)/(len(chosen)+5)
    for fee in (.05,.10,.25):
        ledger=defaultdict(list)
        omitted=defaultdict(list)
        for groups in hold:
            values=defaultdict(lambda:np.zeros(2))
            contribution=defaultdict(float)
            for g in groups:
                if g.n<=1:
                    continue
                for rule in ("always","own","pooled","hardware","size","both"):
                    buy=rule=="always" or fit(rule,g.key[0],g.key[1],bucket(g.n))>fee
                    values[rule] += g.mass*np.array([buy*(g.gain-fee),buy])
                if fit("own",g.key[0],g.key[1],bucket(g.n))<=fee:
                    contribution[g.key[0]]-=g.mass*(g.gain-fee)
            all_gain=sum(contribution.values())
            for excluded in all_labs:
                mass=sum(g.mass for g in groups if g.key[0]!=excluded)
                if mass>0:
                    omitted[excluded].append((all_gain-contribution[excluded])/mass)
            for k,value in values.items():
                ledger[k].append(value)
        print("fee",fee,"held mean net saved / lookup rate",
              {k:np.round(np.mean(v,axis=0),5).tolist() for k,v in ledger.items()})
        influence={k:np.mean(v) for k,v in omitted.items()}
        print("leave-one-lab-out evaluation of original own minus always",
              len(all_labs), min(influence.values()),max(influence.values()),
              "lowest/highest omissions",min(influence,key=influence.get), max(influence,key=influence.get))


if __name__=="__main__":
    main()
