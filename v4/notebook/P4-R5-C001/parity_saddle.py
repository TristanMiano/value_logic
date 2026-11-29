"""Enumerate all two-read plans; certify the robust saddle over a selective filing rectangle."""

from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from file_symmetry import SIGN,product_law,expected


def plans(delta,fees,depth):
    stop={tuple(Q(x*j==answer) for x,j in SIGN):('+' if answer>0 else '-') for answer in (1,-1)}
    if not depth:
        return stop
    previous=plans(delta,fees,depth-1)
    out=dict(stop)
    for i,name in enumerate(("X","J")):
        for (high,hname),(low,lname) in product(previous.items(),repeat=2):
            alpha=tuple(((1+state[i]*delta[i])*u+(1-state[i]*delta[i])*v)/2-fees[i]
                        for state,u,v in zip(SIGN,high,low))
            tree=f"{name}[{hname},{lname}]"
            if alpha not in out or len(tree)<len(out[alpha]):
                out[alpha]=tree
    return out


def solve(xi,ji,deltas,fees):
    allplans=plans(deltas,fees,2)
    laws=[product_law(x,j) for x,j in product(xi,ji)]
    arr=[[expected(row,mu) for mu in laws] for row in allplans]
    mat=np.array(arr,dtype=float)
    target=np.r_[0.,0.,0.,0.,1.]
    lp=linprog(target,A_ub=np.c_[mat,-np.ones(len(arr))],b_ub=np.zeros(len(arr)),
               A_eq=[[1,1,1,1,0]],b_eq=[1],bounds=[(0,None)]*4+[(None,None)],method="highs")
    assert lp.success
    recover=lambda z:Q(float(z)).limit_denominator(10000000)
    nature=list(map(recover,lp.x[:4]))
    weights=list(map(recover,-lp.ineqlin.marginals))
    assert sum(weights)==sum(nature)==1 and min(weights+nature)>=0
    upper=max(expected(row,nature) for row in arr)
    guaranteed=[sum(w*row[i] for w,row in zip(weights,arr)) for i in range(4)]
    assert min(guaranteed)==upper
    low=max(r[0] for r in arr)
    active=[i for i,r in enumerate(arr) if r[0]==low]
    trees=list(allplans.values())
    return dict(rectangle=[list(map(str,xi)),list(map(str,ji))],deltas=list(map(str,deltas)),fees=list(map(str,fees)),
                distinct_payoff_vectors=len(allplans),value=str(upper),prior_value=str(low),gap=str(low-upper),
                prior_plans=[trees[i] for i in active],prior_best_high_high=str(max(arr[i][3] for i in active)),
                nature=list(map(str,nature)),guarantees=list(map(str,guaranteed)),
                office=[dict(plan=tree,weight=str(w),corners=list(map(str,row)))
                        for tree,w,row in zip(trees,weights,arr) if w])


def main():
    results=[]
    for a,d,c in ((Q(1,4),Q(1,2),Q(1,25)),(Q(1,8),Q(1,4),Q(1,100)),
                  (Q(1,5),Q(1,3),Q(1,50))):
        for high in (Q(3,4),Q(9,10),Q(1)):
            results.append(solve((a,high),(a,high),(d,d),(c,c)))
    Path("parity_saddle.json").write_text(json.dumps(results,indent=2)+"\n",encoding="utf-8",newline="\n")


if __name__=="__main__":
    main()
