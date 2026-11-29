"""Sharp uniform bounds when the reported right must satisfy public cash anchors."""

import argparse
from fractions import Fraction as F
from itertools import combinations,product
import json
from pathlib import Path

import atlas
import exclusive_gap as gap
import numpy as np
from scipy.optimize import linprog


Q = [F(k,2) for k in range(-2,3)]


def requirements(rule):
    paid = set()
    if "free" in rule:
        paid.update(product((F(-1),F(0)),repeat=2))
    if rule=="standalone":
        paid.update((s,F(0)) for s in Q)
        paid.update((F(0),s) for s in Q)
    return True,"cap" in rule,paid


def solve(points,rule):
    nonnegative,capped,anchors=requirements(rule)
    lines=sorted({gap.line(a,b) for a,b in combinations(points,2)})
    x=gap.lift(points)
    m=np.c_[x,np.maximum(0.,x@np.array(lines,float).T)]
    rows=[]
    for i,p in enumerate(points):
        f=gap.value(p)
        rows.extend([(i,1,-1,f),(i,-1,-1,-f)])
        if nonnegative:
            rows.append((i,-1,0,F(0)))
        if capped and all(abs(z)==1 for z in p):
            rows.append((i,1,0,F(1)))
        if p in anchors:
            rows.extend([(i,1,0,f),(i,-1,0,-f)])
    A=np.array([np.r_[sign*m[i],error] for i,sign,error,rhs in rows])
    rhs=np.array([float(row[-1]) for row in rows])
    lp=linprog(np.r_[np.zeros(m.shape[1]),1.],A_ub=A,b_ub=rhs,
               bounds=[(None,None)]*3+[(0,None)]*(len(lines)+1),method="highs")
    assert lp.success,lp.message
    affine=list(map(gap.rational,lp.x[:3]))
    w={l:gap.rational(v) for l,v in zip(lines,lp.x[3:-1]) if abs(v)>1e-9}
    def pred(p):
        z=(*p,1)
        return sum(a*b for a,b in zip(z,affine))+sum(
            v*max(0,sum(a*b for a,b in zip(z,l))) for l,v in w.items())
    vertices=set(gap.junctions(w))
    residual={p:abs(pred(p)-gap.value(p)) for p in vertices}
    hi=max(residual.values())
    worst=[p for p,z in residual.items() if z==hi]
    negative=[p for p in vertices if pred(p)<0]
    overflow=[p for p in vertices if capped and pred(p)>1]
    assert all(pred(p)==gap.value(p) for p in anchors)
    dual=[gap.rational(z) for z in lp.ineqlin.marginals]
    d={p:F(0) for p in points}
    for (i,sign,_,_),y in zip(rows,dual):
        d[points[i]]+=sign*y
    d={p:z for p,z in d.items() if z}
    assert all(y<=0 for y in dual)
    assert sum(z*row[2] for z,row in zip(dual,rows))<=1
    assert sum(d.values())==0 and all(sum(p[i]*v for p,v in d.items())==0 for i in range(2))
    for l in lines:
        assert sum(v*max(0,l[0]*p[0]+l[1]*p[1]+l[2]) for p,v in d.items())<=0
    lower=sum(y*row[3] for y,row in zip(dual,rows))
    assert abs(float(lower)-lp.fun)<1e-7
    bad=negative+overflow
    receipt=dict(points=len(points),lower=str(lower),upper=str(hi) if not bad else None,
                 affine=list(map(str,affine)),hinges=[(list(k),str(v)) for k,v in w.items()],
                 dual=[(list(map(str,points[i])),sign,error,str(rhs),str(y)) for (i,sign,error,rhs),y in zip(rows,dual) if y])
    return receipt,(bad if bad else worst),float(lower)==float(hi) and not bad


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--output",type=Path,default=Path("priced_constraints.json"))
    args=ap.parse_args()
    result={}
    for rule in ("nonnegative","cap","free","free_cap","standalone"):
        p=set(product(Q,repeat=2))
        for _ in range(4):
            receipt,extra,done=solve(sorted(p),rule)
            print(rule,len(p),receipt["lower"],receipt["upper"],len(extra),flush=True)
            if done or len(p)+len(extra)>140:
                break
            p.update(extra)
        result[rule]=receipt
    args.output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8",newline="\n")


if __name__=="__main__":
    main()
