"""Conditional decomposition of a surprising validation result, same panel."""
from pathlib import Path
import sys
import numpy as np

from school import save
from share_test import RATES, SOURCE, PAIRS, estimates


def evaluate(work,h):
    with np.load(work/f"retainer_shared_{h}.npz") as d:
        cash=d["observed"]
        first=d["half"]
        benefit=d["log"][:,:,0].mean(0,dtype=float)
    advisors=np.tile(np.arange(2*PAIRS)<2*SOURCE,len(RATES))
    mu,a,n,s=estimates(cash[:,advisors],first[:,advisors])
    for k,pool in enumerate(['strong','middle']):
        take=(~advisors)&(np.arange(cash.shape[1])//(4*PAIRS)==k)
        val=cash[:,take]
        for price in (400,1600):
            fee=price*1.e-6*np.array([0,0,1,1])[:,None]
            after=benefit[:,take]-fee
            ix=np.arange(len(after.T))
            blend=((1-a)*mu+a*val-fee).argmax(0)
            best=after.argmax(0)
            for rule,coef in [('shared',0.),('private',1.),('half',.5)]:
                ref=((1.-coef)*mu+coef*val-fee).argmax(0)
                delta=1.e6*(after[blend,ix]-after[ref,ix])
                diff=(blend>=2)!=(ref>=2)
                ideal=(best>=2)==(blend>=2)
                order=delta.reshape(-1,2).mean(1)
                ival=np.sort(order)
                yield dict(width=h,pool=pool,price=price,baseline=rule,
                      customers=len(ix),positive=sum(delta>0),negative=sum(delta<0),
                      uplift=delta.mean(),lose=np.minimum(delta,0).mean(),
                      within=np.mean(delta*(~diff)),move=np.mean(delta*diff),
                      right=sum(diff&ideal),wrong=sum(diff&~ideal),
                      right_gain=np.mean(delta*(diff&ideal)),wrong_gain=np.mean(delta*(diff&~ideal)),
                      lower=delta.min(),upper=delta.max(),omit_one=ival[:-1].mean(),
                      omit_six=ival[:-6].mean(),trimmed=ival[6:-6].mean(),
                      cap2000=np.clip(delta,-2000.,2000.).mean())


if __name__=='__main__':
    work,out=map(Path,sys.argv[1:])
    save(out/'who_gains.csv',(r for h in [1,8] for r in evaluate(work,h)))
