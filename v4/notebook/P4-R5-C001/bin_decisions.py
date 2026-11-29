"""Certify prices for changed physical contracts from an approximate bin report."""

import argparse
from fractions import Fraction as F
import json
from math import comb
from pathlib import Path

import cart_critic as c
import numpy as np
from scipy.optimize import linprog


def upper(S,u,eta,bounded=False):
    n,k = S.shape
    # Variables are weights, uniform bias tolerance, lower and upper weights.
    data = np.vstack((np.c_[S,-np.ones(n),np.zeros((n,2))],
                      np.c_[-S,-np.ones(n),np.zeros((n,2))],
                      np.c_[np.eye(k),np.zeros((k,2)),-np.ones(k)],
                      np.c_[-np.eye(k),np.zeros(k),np.ones(k),np.zeros(k)]))
    rhs = np.r_[u,-u,np.zeros(2*k)]
    objective = np.r_[np.zeros(k),1.,-eta,eta]
    bounds = ([(0.,1.)] if bounded else [(None,None)])*k+[(0.,None),(None,None),(None,None)]
    lp = linprog(objective,A_ub=data,b_ub=rhs,bounds=bounds,method="highs",
                 options={"primal_feasibility_tolerance":1e-9,"dual_feasibility_tolerance":1e-9})
    assert lp.success,lp.message
    w = lp.x[:k]
    bias = abs(S@w-u).max()
    return float(bias+eta*np.ptp(w)),w,float(bias)


def lower(S,u,eta):
    n,k = S.shape
    eye = np.eye(k)
    rows = np.vstack((np.c_[S.T,-S.T,-eye],np.c_[-S.T,S.T,-eye],
                      np.r_[np.zeros(2*n),np.ones(k)]))
    constraint = np.array([np.r_[np.ones(n),np.zeros(n+k)],np.r_[np.zeros(n),np.ones(n),np.zeros(k)]])
    lp = linprog(np.r_[-u/2,u/2,np.zeros(k)],A_ub=rows,b_ub=np.r_[np.zeros(2*k),4*eta],
                 A_eq=constraint,b_eq=[1.,1.],bounds=(0,None),method="highs",
                 options={"primal_feasibility_tolerance":1e-9,"dual_feasibility_tolerance":1e-9})
    assert lp.success,lp.message
    a,b = [np.maximum(0,z) for z in (lp.x[:n],lp.x[n:2*n])]
    a,b = a/a.sum(),b/b.sum()
    totalvar = abs((a-b)@S).sum()/2
    if totalvar>2*eta:
        a = b+(a-b)*(2*eta/totalvar)
    return float((a-b)@u/2),a,b


def arithmetic():
    for n,cost in ((3,F(1,5)),(5,F(1,10)),(12,F(1,20))):
        dist = [F(int(k==0)) for k in range(n+1)]
        for t in range(28):
            for j in range(1,n+1):
                coeff = [F(comb(n-k,j),comb(n,j)) for k in range(n+1)]
                assert sum(p*w for p,w in zip(dist,coeff))==(1-j*cost)**t
            out = [p*(1-cost*(n-k)) for k,p in enumerate(dist)]
            for k in range(n):
                out[k+1] += dist[k]*cost*(n-k)
            dist = out
    # A one-period delay and a lottery over payment have identical projected bins.
    c0 = F(1,100)
    immediate = [1-50*c0,50*c0]
    delayed = [immediate[0]+c0*immediate[1],(1-c0)*immediate[1]]
    lottery = [c0+(1-c0)*immediate[0],(1-c0)*immediate[1]]
    assert delayed==lottery
    return {"delay_and_immediate_lottery":list(map(str,delayed)),"cash_at_half_discount":["1/2","99/100"]}


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--output",type=Path,default=Path("bin_decisions.json"))
    ns = args.parse_args()
    t = np.arange(1,1001)
    S = c.projected(1000)[1:]
    mu = c.discounted(t,c.GAMMA)/100
    functions = {"discount_95":1-.95**t,"discount_975":1-.975**t,"discount_995":1-.995**t,
                 "by_20":np.asarray(t>=20,float),"by_100":np.asarray(t>=100,float),
                 "gradual_15_to_25":np.clip((t-15)/10,0,1),"shortfall_60":np.maximum(0.,60-100*mu)/60}
    result = []
    for name,code in (("categorical",S),("mean",np.column_stack((1-mu,mu)))):
        for market,value in functions.items():
            for eta in (.001,.01,.05):
                hi,w,bias = upper(code,value,eta)
                bound,positive,_ = upper(code,value,eta,True)
                lo,a,b = lower(code,value,eta)
                assert lo<=hi+5e-8 and hi-lo<5e-6, (name,market,eta,hi,lo)
                row=dict(code=name,market=market,reported_tv=eta,lower=lo,upper=hi,
                         positive_bounded_upper=bound,approximation_bias=bias,weight_range=[min(w),max(w)])
                if name=="categorical" and market in ("by_20","discount_995") and eta==.01:
                    row.update(weights=w.tolist(),bounded_weights=positive.tolist(),
                               witness=[[([int(i+1),float(p[i])]) for i in np.flatnonzero(p>0)] for p in (a,b)])
                result.append(row)
        print(name,flush=True)
    data=dict(checks=arithmetic(),regret_metric="worst absolute unit-payout pricing error",
              horizons=[1,1000],integer_deadlines_inclusive=True,rows=result)
    ns.output.write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8",newline="\n")


if __name__=="__main__":
    main()
