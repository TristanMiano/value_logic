"""Price a conjunction via positive holdings on misses and compare separate audit designs."""

import argparse
from itertools import product
import json
from pathlib import Path

import numpy as np
from power_options import MENUS, contexts, strikes
from power_source import observed
from scipy.optimize import linprog
from scipy.spatial.distance import cdist
from stake_queries import designs


STATES=np.array(list(product((0,1),repeat=3)))
TARGET=STATES.all(1).astype(float)
PER_FILE=96


def alloc(weights,sd):
    active=abs(weights)>1e-8
    ns=active.astype(int)
    for _ in range(PER_FILE-ns.sum()):
        step=(weights*sd)**2/(np.maximum(ns,1)*(ns+1))
        step[~active]=-1
        ns[int(np.argmax(step))]+=1
    return ns


def var(q,weights,p,design_p):
    def individual(freq):
        return np.sqrt(np.maximum(0,freq@(q*q)-(freq@q)**2))
    fit=individual(design_p)
    truth=individual(p)
    ns=alloc(weights,fit)
    return float(np.sum((truth*weights)**2/np.maximum(ns,1)))


def weight_fit(q,law):
    deviation=np.sqrt(np.maximum(0.,law@(q*q)-(law@q)**2))
    # Constant settlement is free. One exact replication on all eight outcomes.
    features=q[1:]-q[:1]
    result=linprog(np.tile(deviation,2),A_eq=np.c_[features,-features],
                   b_eq=TARGET[1:]-TARGET[0],bounds=(0,None),method="highs")
    assert result.success
    n=q.shape[1]
    weights=result.x[:n]-result.x[n:]
    assert np.max(abs(features@weights-TARGET[1:]+TARGET[0]))<1e-7
    return weights


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--cache",type=Path,required=True)
    ap.add_argument("--output",type=Path,default=Path("failure_ticket.json"))
    args=ap.parse_args()
    days,tick,_=observed(args.cache)
    train,prices,test,_=contexts(days,tick)
    c=np.repeat(test,MENUS,axis=0)
    k=strikes(c,np.random.default_rng(9310))[::16]
    near=np.argsort(cdist(test,train),axis=1)[:,:32]
    hits=np.repeat(prices[near],4,axis=0)>k[:,None]
    codes=hits@np.array([4,2,1])
    high=-np.expm1(-2.)
    common,wcommon=designs(3,high)[0]
    qcommon=(1-common)**STATES.sum(1)[:,None]
    masks=STATES[1:]
    qsub=np.exp(-2*(STATES@masks.T))
    wsub=np.array([(-1.)**(3-sum(m)) for m in masks])/(-high)**3
    qmany=np.column_stack((qsub,np.exp(-STATES@masks.T),qcommon))
    rng=np.random.default_rng(73913)
    rows=[]
    for ids in codes:
        order=rng.permutation(32)
        # Independent groups of sixteen among each earlier analog panel.
        est=np.bincount(ids[order[:16]],minlength=8)+.5
        est/=est.sum()
        law=np.bincount(ids[order[16:]],minlength=8)/16
        p=law[-1]
        optimal=weight_fit(qmany,est)
        row=dict(common=var(qcommon,-wcommon,law,est),subsets=var(qsub,wsub,law,est),
                 combined=var(qmany,optimal,law,est),direct=p*(1-p)/PER_FILE,
                 used=int(np.sum(abs(optimal)>1e-8)),failure={})
        for stake in (.5,1.,2.,4.):
            z=np.exp(-stake)
            ticket=z**(3-STATES.sum(1))
            quote=law@ticket
            lo=max(0.,(quote-z)/(1-z))
            hi=min(1.,(quote-z**3)/(1-z**3))
            assert lo-1e-10<=p<=hi+1e-10
            # Raw one-price Laplace reader has small known bias at high stakes.
            mse=(law@ticket**2-quote**2)/PER_FILE+(quote-p)**2
            row["failure"][stake]=(hi-lo,mse)
        rows.append(row)
    def rms(key):
        return float(np.sqrt(np.mean([v[key] for v in rows])))
    out=dict(files=len(rows),settlements=PER_FILE,independent_rms={k:rms(k) for k in
             ("common","subsets","combined","direct")},mixed_mean_quote_types=float(np.mean([z["used"] for z in rows])),
             failure={s:dict(mean_interval=float(np.mean([v["failure"][s][0] for v in rows])),
                             single_file_rms=float(np.sqrt(np.mean([v["failure"][s][1] for v in rows]))))
                      for s in (.5,1.,2.,4.)})
    args.output.write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8",newline="\n")


if __name__=="__main__":
    main()
