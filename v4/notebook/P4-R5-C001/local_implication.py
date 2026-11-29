"""Compile local implication on two market coordinates of the frozen verification nets."""

import argparse
import json
from pathlib import Path

import atlas
from archive import ORIGINAL, SCALES, signed_warrants
import numpy as np
from price_geometry import load_model


SQUARE = np.array([[0.,0.],[1.,0.],[1.,1.],[0.,1.]])
EPS = 1e-11
SLICES = [
    ("two_oriented",(3,2,0,3,2,0),.8),
    ("stronger_case",(2,2,0,3,2,0),.55),
    ("case_unoriented",ORIGINAL[1],.8),
    ("reference_unoriented",(3,2,0,3,1,0),.8),
    ("both_unoriented",ORIGINAL[0],.8)]


def line(poly, coef):
    return poly@coef[:2]+coef[2]


def clip(poly, coef):
    """Intersect a closed convex polygon, segment or point with coef(x)>=0."""
    if not len(poly):
        return poly
    score = line(poly,coef)
    keep = score>=-EPS
    if np.all(keep):
        return poly
    if not np.any(keep):
        return np.empty((0,2))
    out = []
    for j in range(len(poly)):
        k = (j-1)%len(poly)
        if keep[j] != keep[k]:
            t = np.clip(score[k]/(score[k]-score[j]),0,1)
            out.append(poly[k]+t*(poly[j]-poly[k]))
        if keep[j]:
            out.append(poly[j])
    unique = []
    for v in out:
        if not unique or np.max(abs(v-unique[-1]))>EPS:
            unique.append(v)
    if len(unique)>1 and np.max(abs(unique[0]-unique[-1]))<=EPS:
        unique.pop()
    return np.array(unique).reshape(-1,2)


def area(p):
    if len(p)<3:
        return 0.
    x,y = p.T
    return abs(x@np.roll(y,1)-y@np.roll(x,1))/2


def fail(poly,p,q):
    closed = clip(clip(poly,p),-q)
    return closed if len(closed) and max(line(closed,p))>EPS else np.empty((0,2))


def cutters(poly):
    # Facets of K + t B_infinity in 2D have normals from K or the square.
    side = np.roll(poly,-1,axis=0)-poly
    normal = np.column_stack((side[:,1],-side[:,0]))
    n = np.vstack((np.eye(2),-np.eye(2),normal,-normal))
    n = n[np.abs(n).sum(axis=1)>EPS]
    n /= np.abs(n).sum(axis=1,keepdims=True)
    return n,(poly@n.T).max(axis=0)


def distance(charts,where):
    quantity = np.ones(len(where))  # Domain diameter, including the cap for no failures.
    for poly in charts:
        if len(poly):
            n,h = cutters(poly)
            d = np.maximum(0.,(where@n.T-h).max(axis=1))
            quantity = np.minimum(quantity,d)
    return quantity


def input_map(file,dj):
    mapping = np.zeros((3,9))
    mapping[2] = np.array([*file,.2,dj,0.])/SCALES
    mapping[0,6] = .7
    mapping[1,8] = 1
    return mapping


def physical(file,dj):
    u,v = abs(signed_warrants(np.array([file]))[0])
    return np.array([.35*v,-.4,(.2-u)*v/2]),np.array([.35*v,0.,(.2*v-dj*u)/2])


def charts(layers,mapping):
    items = [(SQUARE,mapping)]
    for w,b in layers[:-1]:
        new = []
        for old,previous in items:
            pre = previous@w
            pre[2] += b
            cells = [old]
            for coef in pre.T:
                split = []
                for p in cells:
                    d = line(p,coef)
                    if d.min() < -EPS and d.max()>EPS:
                        for sub in (clip(p,coef),clip(p,-coef)):
                            if area(sub)>1e-16:
                                split.append(sub)
                    else:
                        split.append(p)
                cells = split
            for p in cells:
                active = np.r_[p.mean(axis=0),1.]@pre>0
                new.append((p,pre*active))
        items = new
    w,b = layers[-1]
    out = []
    for polygon,last in items:
        scores = last@w
        scores[2] += b
        out.append((polygon,(scores[:,1]-scores[:,0])/2,(scores[:,1]-scores[:,2])/2))
        compare = atlas.forward(layers,polygon@mapping[:2]+mapping[2])
        assert np.max(abs(polygon@scores[:2]+scores[2]-compare))<1e-7
    assert abs(sum(area(c[0]) for c in out)-1)<2e-8
    return out


def geometry(cells, pp, qq, where):
    err = [(max(abs(line(poly,p-pp))),max(abs(line(poly,q-qq)))) for poly,p,q in cells]
    bounds = np.max(err,axis=0)
    true = fail(SQUARE,pp,qq)
    true_d = distance([true],where)
    actual = [fail(poly,p,q) for poly,p,q in cells]
    observed = distance(actual,where)
    model_area = sum(area(z) for z in actual)
    overlap = sum(area(fail(z,pp,qq)) for z in actual if len(z))
    radii = {}
    for name,vals in (("global",[bounds]*len(cells)),("local",err)):
        outer,inner = [],[]
        for (poly,p,q),(ep,eq) in zip(cells,vals):
            # Numerical padding for the two conservative inclusions.
            dp,dq = np.array([0.,0.,ep+4*EPS]),np.array([0.,0.,eq+4*EPS])
            outer.append(fail(poly,p+dp,q-dq))
            inner.append(fail(poly,p-dp,q+dq))
        lo,hi = distance(outer,where),distance(inner,where)
        assert np.all(lo<=true_d+1e-7) and np.all(hi+1e-7>=true_d)
        radii[name] = dict(mean_width=float(np.mean(hi-lo)),
                           certified_at_02=float(np.mean(lo>=.02)),certified_at_05=float(np.mean(lo>=.05)))
    return dict(affine_cells=len(cells),oracle_failure_area=area(true),learned_failure_area=model_area,
                area_disagreement=area(true)+model_area-2*overlap,uniform_margin_error=list(bounds),
                clearance_mae=float(np.mean(abs(observed-true_d))),true_at_02=float(np.mean(true_d>=.02)),
                true_at_05=float(np.mean(true_d>=.05)),learned_at_05=float(np.mean(observed>=.05)),
                false_radius_05_population=float(np.mean((observed>=.05)&(true_d<.05))),bounds=radii)


def boundary_checks():
    # A counterexample on an entire line can have zero area and positive geometric force.
    v = np.array([1.,0.,-.5])
    const = np.array([0.,0.,1.])
    left,right = clip(SQUARE,-v),clip(SQUARE,v)
    cuts = [fail(left,const,-v),fail(right,const,v)]  # p=1, q=abs(x-.5)
    where = np.array([[.1,.2],[.5,.4],[.95,.9]])
    assert all(area(z)<1e-12 for z in cuts) and np.max(abs(distance(cuts,where)-abs(where[:,0]-.5)))<1e-12
    assert not len(fail(SQUARE,v,v)) and not len(fail(SQUARE,0*v,-const))
    return dict(line_distances=distance(cuts,where).tolist(),self_implication_clearance=1,flat_antecedent_clearance=1)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache",type=Path,required=True)
    parser.add_argument("--output",type=Path,default=Path("local_implication.json"))
    args = parser.parse_args()
    where = np.random.default_rng(674981).random((4096,2))
    out = dict(degenerate_checks=boundary_checks(),points=len(where),rows=[])
    for seed in atlas.SEEDS:
        for cond in ("full","initial","shuffled"):
            layers = atlas.affines(load_model(args.cache,"deep",seed,cond))
            for name,file,dj in SLICES:
                p,q = physical(file,dj)
                data = geometry(charts(layers,input_map(file,dj)),p,q,where)
                out["rows"].append(dict(seed=seed,condition=cond,slice=name,**data))
    args.output.write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8",newline="\n")


if __name__ == "__main__":
    main()
