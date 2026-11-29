"""Check a quantitative forced-gate bound on complete 2D value-network slices."""

import argparse
from itertools import combinations
import json
from pathlib import Path

import atlas
import numpy as np
import option_units as op
from scipy.optimize import linprog
import torch


def vertices(lines,L,r):
    corners = [[u,t] for u in (-L,L) for t in (-r,r)]
    constraints = np.vstack((lines,[[1,0,-L],[1,0,L],[0,1,-r],[0,1,r]]))
    for a,b in combinations(constraints,2):
        det = a[0]*b[1]-a[1]*b[0]
        if abs(det)>1e-13:
            u,t = (a[1]*b[2]-a[2]*b[1])/det,(a[2]*b[0]-a[0]*b[2])/det
            if abs(u)<=L+1e-12 and abs(t)<=r+1e-12:
                corners.append([u,t])
    return np.unique(corners,axis=0)


def average_triangle(b,T,N,L,r):
    if abs(N)<1e-15:
        return 0.
    points = [-L,L]
    if abs(T)>1e-15:
        for target in (-r*abs(N),0.,r*abs(N)):
            loc = (target-b)/T
            if abs(loc)<L:
                points.append(loc)
    points = np.sort(points)
    value = np.maximum(0.,r-abs(b+T*points)/abs(N))
    return float(np.trapezoid(value,points)/(2*L))


def strip(w,b,head,b0,c,u,n,L,r):
    pw = np.array([u@w,n@w,c@w+b]).T
    true = np.array([u@op.NORM.T,n@op.NORM.T,c@op.NORM.T]).T
    pts = vertices(np.vstack((pw,true)),L,r)
    affine = np.column_stack((pts,np.ones(len(pts))))
    v = np.maximum(0.,affine@pw.T)@head+b0
    target = .2+np.maximum(0.,affine@true.T).sum(1)
    err = v-target
    a = np.vstack((np.c_[affine,-np.ones(len(pts))],np.c_[-affine,-np.ones(len(pts))]))
    lp = linprog([0.,0.,0.,1.],A_ub=a,b_ub=np.r_[err,-err],bounds=[(None,None)]*3+[(0,None)])
    assert lp.success
    eps = float(max(abs(err-affine@lp.x[:3])))+1e-10
    T,N,B = pw.T
    positive = np.maximum(head,0.)*abs(N)
    mass = np.array([average_triangle(o,t,g,L,r) for o,t,g in zip(B,T,N)])
    active = (mass>0)&(head>0)
    cash = np.linalg.norm(op.NORM[0])
    required = cash-4*eps/r
    assert (np.sum(head*abs(N)*mass)/r)+1e-7>=required
    out = dict(forced=required>0,eps=eps,normalized_actual=np.sum(head*abs(N)*mass)/(cash*r))
    if required>0:
        assert np.any(active)
        slope = abs(T[active]/N[active])
        A = sum(positive[active])
        bound = A*r/(2*L*required)
        assert min(slope)<=bound+1e-8
        near = slope<=.25
        guaranteed = max(0.,required-A*r/(2*L*.25))
        assert sum(positive[active][near])+1e-7>=guaranteed
        out.update(slope_limit=bound,smallest_slope=min(slope),certified_mass_fraction=guaranteed/cash)
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache",required=True,type=Path)
    parser.add_argument("--output",type=Path,default=Path("option_strips.json"))
    args = parser.parse_args()
    rng = np.random.default_rng(51941)
    planes = []
    for direction in op.NORM:
        n = direction/np.linalg.norm(direction)
        for _ in range(9):
            v = rng.normal(size=8)
            u = v-(v@n)*n
            c = rng.uniform(-.2,.2,8)
            planes.append((c-(c@n)*n,u/np.linalg.norm(u),n))
    out = []
    for seed in atlas.SEEDS:
        for training in op.TARGETS:
            net = atlas.make_model((24,),seed,inputs=8,outputs=1)
            net.load_state_dict(torch.load(args.cache/f"option-separate-shallow-{seed}-{training}.pt",
                                           weights_only=True))
            (w,b),(a,b0) = atlas.affines(net)
            for r in (.06,.12,.24):
                rows = [strip(op.ROT@w,b,a[:,0],b0[0],c,u,n,.55,r) for c,u,n in planes]
                forced = [v for v in rows if v["forced"]]
                row=dict(seed=seed,training=training,radius=r,total=len(rows),forced=len(forced),
                         median_cash_error=float(np.median([v["eps"] for v in rows])),
                         median_normalized_curvature=float(np.median([v["normalized_actual"] for v in rows])))
                if forced:
                    row.update({k:float(np.median([v[k] for v in forced])) for k in
                                ("slope_limit","smallest_slope","certified_mass_fraction")})
                out.append(row)
    args.output.write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8",newline="\n")


if __name__=="__main__":
    main()
