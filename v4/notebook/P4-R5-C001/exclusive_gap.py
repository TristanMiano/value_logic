"""Bound the best positive-hinge price of two mutually exclusive exercise rights."""

import argparse
from fractions import Fraction as F
from itertools import combinations,product
import json
from math import gcd,lcm
from pathlib import Path

import atlas
import numpy as np
from scipy.optimize import linprog


def integer(v):
    scale=lcm(*(x.denominator for x in v))
    row=[int(scale*x) for x in v]
    d=gcd(*row)
    row=[z//d for z in row]
    if next(z for z in row if z)!=abs(next(z for z in row if z)):
        row=[-z for z in row]
    return tuple(row)


def line(a,b):
    x,y=a
    z,w=b
    return integer((y-w,z-x,x*w-y*z))


def lift(points):
    return np.array([[float(x),float(y),1.] for x,y in points])


def value(point):
    return max(0,*point)


def junctions(lines):
    cuts=set(lines)|{(1,0,0),(0,1,0),(1,-1,0),(1,0,1),(1,0,-1),(0,1,1),(0,1,-1)}
    for (a,b,c),(d,e,f) in combinations(cuts,2):
        det=a*e-d*b
        if det:
            x,y=F(b*f-e*c,det),F(c*d-a*f,det)
            if max(abs(x),abs(y))<=1:
                yield x,y


def rational(x):
    return F(float(x)).limit_denominator(10**6)


def solve(points,signed=False):
    n=len(points)
    lines=sorted({line(a,b) for a,b in combinations(points,2)})
    x=lift(points)
    t=np.array([float(value(p)) for p in points])
    h=np.maximum(0.,x@np.array(lines,float).T)
    mat=np.column_stack((x,h))
    A=np.vstack((np.c_[mat,-np.ones(n)],np.c_[-mat,-np.ones(n)]))
    bounds=[(None,None)]*3+([(None,None)] if signed else [(0,None)])*len(lines)+[(0,None)]
    lp=linprog(np.r_[np.zeros(mat.shape[1]),1.],A_ub=A,b_ub=np.r_[t,-t],bounds=bounds,method="highs")
    assert lp.success
    affine=tuple(map(rational,lp.x[:3]))
    used={line_:rational(z) for line_,z in zip(lines,lp.x[3:-1]) if abs(z)>1e-9}
    def pred(p):
        z=(*p,1)
        return sum(a*b for a,b in zip(z,affine))+sum(
            weight*max(F(0),sum(a*b for a,b in zip(z,row))) for row,weight in used.items())
    vertices=set(junctions(used))
    errors={p:abs(pred(p)-value(p)) for p in vertices}
    hi=max(errors.values())
    upper_points=[p for p,val in errors.items() if val==hi]
    # This sign convention makes dual dot target positive and dual dot each
    # allowed positive hinge nonpositive.
    dual=[rational(u-v) for u,v in zip(lp.ineqlin.marginals[:n],lp.ineqlin.marginals[n:])]
    dual={p:z for p,z in zip(points,dual) if z}
    assert sum(abs(z) for z in dual.values())<=1
    assert sum(dual.values())==0
    assert all(sum(z*p[i] for p,z in dual.items())==0 for i in range(2))
    for row in lines:
        val=sum(z*max(0,row[0]*p[0]+row[1]*p[1]+row[2]) for p,z in dual.items())
        assert val<=0 and (not signed or val==0)
    lo=sum(z*value(p) for p,z in dual.items())
    assert abs(float(lo)-lp.fun)<1e-7 and lo<=hi
    return lo,hi,upper_points,affine,used,dual


def describe(p,a,w,d):
    return dict(points=len(p),affine=list(map(str,a)),positive_hinges=[(list(k),str(v)) for k,v in w.items()],
                dual=[([str(x),str(y)],str(z)) for (x,y),z in d.items()])


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,default=Path("exclusive_gap.json"))
    args=parser.parse_args()
    p=set(product([F(k,2) for k in range(-2,3)],repeat=2))
    rows=[]
    for _ in range(7):
        lo,hi,extreme,a,w,d=solve(sorted(p))
        print(len(p),lo,hi,len(w),flush=True)
        rows.append(dict(lower=str(lo),upper=str(hi),**describe(p,a,w,d)))
        if lo==hi:
            break
        if len(p)>120:
            break
        p.update(extreme)
    args.output.write_text(json.dumps(rows,indent=2)+"\n",encoding="utf-8",newline="\n")


if __name__=="__main__":
    main()
