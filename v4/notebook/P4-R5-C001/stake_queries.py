"""Optimal common-stake quotations for the probability that all tickets pay."""

import argparse
import json
from pathlib import Path

import numpy as np
from numpy.polynomial import Chebyshev, Polynomial
from power_options import MENUS, contexts, strikes
from power_source import observed
from scipy.spatial.distance import cdist


def interpolate(nodes):
    # Rows enforce exact leading coefficient for monomials of degree 1 through d.
    n=len(nodes)
    V=np.array([nodes**k for k in range(1,n+1)])
    return np.linalg.solve(V,np.eye(n)[-1])


def designs(d,b):
    c=np.cos(np.pi/(2*d))
    extrema=(np.cos(np.arange(d)*np.pi/d)+c)/(1+c)
    nodes=b*extrema
    weights=interpolate(nodes)
    ampl=2**(d-1)*((1+c)/b)**d
    assert abs(np.linalg.norm(weights,1)/ampl-1)<1e-8
    p=Chebyshev.basis(d).convert(kind=Polynomial)(Polynomial([-c,(1+c)/b]))
    assert abs(p(0))<1e-8 and abs(p.coef[-1]/ampl-1)<1e-8
    grid=np.linspace(0,b,1001)
    assert np.max(abs(p(grid)))<=1+1e-8
    uniform=b*np.arange(1,d+1)/d
    return [(nodes,weights),(uniform,interpolate(uniform))]


def variance(payoffs, weights, budget):
    # Analog draws independently for each column, or one retained draw reused for every column.
    sd=payoffs.std(1)
    shared=(payoffs@weights).std(1)/np.sqrt(budget)
    return dict(independent_equal_rms=float(np.sqrt((sd**2@weights**2).mean()*len(weights)/budget)),
                independent_optimal_rms=float(np.sqrt(np.mean((sd@abs(weights))**2)/budget)),
                shared_rms=float(np.sqrt(np.mean(shared**2))),
                price_noise_amplification=float(abs(weights).sum()))


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--cache",type=Path,required=True)
    ap.add_argument("--output",type=Path,default=Path("stake_queries.json"))
    args=ap.parse_args()
    days,tick,_=observed(args.cache)
    train,prices,test,_=contexts(days,tick)
    c=np.repeat(test,MENUS,axis=0)
    k=strikes(c,np.random.default_rng(9310))
    near=np.argsort(cdist(test,train),axis=1)[:,:32]
    hits=np.repeat(prices[near],MENUS,axis=0)>k[:,None]
    count=hits.sum(2)
    b=-np.expm1(-2.)
    rows={}
    for label,(nodes,w) in zip(("best_common","equally_spaced_common"),designs(3,b)):
        h=(1-nodes)**count[:,:,None]
        # Constant term is exactly 1. Evaluate differences, then undo the leading sign.
        moment=-((h-1)@w)
        assert abs(moment-(count==3)).max()<1e-10
        rows[label]=dict(nodes=nodes.tolist(),stakes=(-np.log1p(-nodes)).tolist(),**variance(h,w,96))
    masks=np.array([[bool(i & (1<<j)) for j in range(3)] for i in range(1,8)])
    h=(1-b)**(hits.astype(int)@masks.T.astype(int))
    w=np.array([(-1)**(3-sum(m)) for m in masks])/(-b)**3
    moment=(h@w)-1/(-b)**3
    assert abs(moment-(count==3)).max()<1e-12
    rows["seven_subsets"]=variance(h,w,96)
    sharp=[dict(d=d,with_max_stake_2=float(abs(designs(d,b)[0][1]).sum())) for d in range(1,9)]
    args.output.write_text(json.dumps(dict(queries=len(k),settlements=96,results=rows,
                                           dimension_cost=sharp),indent=2)+"\n",encoding="utf-8",newline="\n")


if __name__=="__main__":
    main()
