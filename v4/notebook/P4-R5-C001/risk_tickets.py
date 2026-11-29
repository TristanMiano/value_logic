"""Utility prices of separate rights and information in their interactions."""

import argparse
from itertools import product
import json
from pathlib import Path

import numpy as np
from power_options import MENUS, contexts, paired_blocks, strikes
from power_source import observed
from scipy.spatial.distance import cdist


def field(train, prices, test, real):
    c=np.repeat(test,MENUS,axis=0)
    k=strikes(c,np.random.default_rng(9310))
    neighbor=np.argsort(cdist(test,train),axis=1)[:,:32]
    paid=np.repeat(prices[neighbor],MENUS,axis=0)>k[:,None]
    marginal=paid.mean(axis=1)
    observed=(np.repeat(real,MENUS,axis=0)>k).sum(1)
    rng=np.random.default_rng(23911)
    result=[]
    for rate in (.25,1.,2.):
        a=np.expm1(-rate)
        # The Laplace transform of a sum at fixed stakes determines its cash equivalent.
        joint=-np.log(np.mean(np.exp(-rate*paid.sum(axis=2)),axis=1))/rate
        independent=-np.log1p(a*marginal).sum(axis=1)/rate
        average=marginal.sum(axis=1)
        def utility(price):
            gain=(price-np.exp(-rate*observed)*np.expm1(rate*price)/rate)/(3*rate)
            return gain.reshape(-1,MENUS).mean(axis=1)
        forecasts={"joint":joint,"product":independent,"mean":average}
        utilities={method:utility(p) for method,p in forecasts.items()}
        # Recover the joint all-three indicator probability by inclusion-exclusion.
        moment=np.zeros(len(k))
        for mask in product((0,1),repeat=3):
            m=np.array(mask)
            quote=np.mean(np.exp(-rate*(paid*m).sum(axis=2)),axis=1)
            moment+=(-1)**(3-sum(mask))*quote
        error=abs(moment/a**3-paid.all(axis=2).mean(axis=1)).max()
        assert error<2e-10
        result.append(dict(risk_aversion=rate,mean_joint_purchase_price=float(joint.mean()),
                           mean_product_purchase_price=float(independent.mean()),mean_cash=float(average.mean()),
                           mean_absolute_repricing=float(abs(joint-independent).mean()),
                           new_day_utilities={m:float(u.mean()) for m,u in utilities.items()},
                           joint_minus_product=paired_blocks(utilities["joint"],utilities["product"],rng),
                           joint_minus_mean=paired_blocks(utilities["joint"],utilities["mean"],rng),
                           max_joint_moment_inversion_error=float(error)))
    return result


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--cache",type=Path,required=True)
    ap.add_argument("--output",type=Path,default=Path("risk_tickets.json"))
    args=ap.parse_args()
    days,tick,_=observed(args.cache)
    rows=field(*contexts(days,tick))
    parity=[]
    for d in (2,3,6):
        all_states=np.array(list(product((0,1),repeat=d)))
        count=all_states.sum(1)
        for rate in (.1,.5,1.,2.,8.):
            ce=[-np.log(np.exp(-rate*count[count%2==side]).mean())/rate for side in (0,1)]
            gap=2*np.arctanh(np.tanh(rate/2)**d)/rate
            assert abs(float(abs(ce[0]-ce[1]))-gap)<1e-10
            parity.append(dict(dimensions=d,risk_aversion=rate,exact_cash_gap=float(gap)))
    args.output.write_text(json.dumps(dict(held_out=rows,parity=parity),indent=2)+"\n",
                           encoding="utf-8",newline="\n")


if __name__=="__main__":
    main()
