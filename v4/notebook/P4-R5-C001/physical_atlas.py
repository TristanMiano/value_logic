"""Locate actual survival transitions and neural landmarks on angle interventions."""

import argparse
import json
from pathlib import Path

import atlas
import cart_critic as cc
from control_critic import ridge_fit
import numpy as np
from sklearn.metrics import balanced_accuracy_score, roc_auc_score
import torch


HORIZONS = np.array([10,25,60])
ANGLE = np.linspace(-.20,.20,257)
RADIUS = .004
OFFSET = .016


def make_lines():
    rng = np.random.default_rng(239741)
    state = rng.uniform(-1.,1.,(48,4))*[2.3,1.8,0.,2.]
    x = np.repeat(state,len(ANGLE),axis=0)
    x[:,2] = np.tile(ANGLE,len(state))
    return state,x


def hidden(layers,x):
    acts = x
    for w,b in layers[:-1]:
        acts = np.maximum(0.,acts@w+b)
    return acts


def regions(layers,base):
    knots = np.array([ANGLE[0],ANGLE[-1]])
    for depth,(w,b) in enumerate(layers[:-1]):
        x = np.tile(base,(len(knots),1))
        x[:,2] = knots
        h = x
        for pw,pb in layers[:depth]:
            h = np.maximum(0.,h@pw+pb)
        gates = h@w+b
        i,j = np.nonzero(gates[:-1]*gates[1:]<0.)
        lo,hi = gates[i,j],gates[i+1,j]
        knots = np.unique(np.r_[knots,knots[i]+np.diff(knots)[i]*lo/(lo-hi)])
    mid = (knots[1:]+knots[:-1])/2
    x = np.tile(base,(len(mid),1))
    x[:,2] = mid
    grad = np.zeros_like(x)
    grad[:,2] = 1.
    h = x
    for w,b in layers[:-1]:
        pre = h@w+b
        grad = (grad@w)*(pre>0)
        h = np.maximum(0.,pre)
    return knots,h,grad


def switches(net,base,labels):
    n,line,k = np.nonzero(labels[:,:-1]!=labels[:,1:])
    left,right = ANGLE[line].copy(),ANGLE[line+1].copy()
    old = labels[n,line,k]
    for _ in range(10):
        mid = (left+right)/2
        x = base[n].copy()
        x[:,2] = mid
        t,_ = cc.rollout(net,x,60)
        same = (t>=HORIZONS[k]) == old
        left,right = np.where(same,mid,left),np.where(same,right,mid)
    return n,k,(left+right)/2


def mass_score(points,weight,loc):
    out = []
    for displacement in (0.,-OFFSET,OFFSET):
        distance = abs(points[None,:]-(loc[:,None]+displacement))
        out.append((distance<=RADIUS)@weight)
    a,b,c = out
    return list(.5*((a>b+1e-10)+.5*(abs(a-b)<=1e-10)+(a>c+1e-10)+.5*(abs(a-c)<=1e-10)))


def trace(layers,base,switches_,w,b,labels):
    n,k,loc = switches_
    stats = [dict(cuts=[],readout=[],root_mass=[],nearest_mm=[],missed=0,lines=0,knots=[]) for _ in HORIZONS]
    for i,row in enumerate(base):
        knots,h,grad = regions(layers,row)
        mid = (knots[1:]+knots[:-1])/2
        scores = h@w+b
        slopes = grad@w
        for j,r in enumerate(stats):
            q = loc[(n==i)&(k==j)]
            q = q[(q>ANGLE[0]+OFFSET+RADIUS)&(q<ANGLE[-1]-OFFSET-RADIUS)]
            r["knots"].append(len(knots)-2)
            if not len(q):
                continue
            r["lines"] += 1
            r["cuts"].extend(mass_score(knots[1:-1],np.ones(len(knots)-2),q))
            r["readout"].extend(mass_score(knots[1:-1],abs(np.diff(slopes[:,j])),q))
            delta = np.full(len(mid),np.inf)
            np.divide(.5-scores[:,j],slopes[:,j],out=delta,where=abs(slopes[:,j])>1e-12)
            roots = mid+delta
            roots = np.unique(roots[(roots>=knots[:-1])&(roots<=knots[1:])])
            r["root_mass"].extend(mass_score(roots,np.ones(len(roots)),q))
            if len(roots):
                r["nearest_mm"].extend(1000*np.min(abs(q[:,None]-roots[None,:]),axis=1))
            else:
                r["missed"] += len(q)
    out = []
    for j,r in enumerate(stats):
        out.append(dict(horizon=int(HORIZONS[j]),observed_switches=int(np.sum(k==j)),
                        scored_switches=len(r["cuts"]),lines_with_scored_switch=r["lines"],
                        mean_cuts=float(np.mean(r["knots"])),cut_alignment=float(np.mean(r["cuts"])),
                        readout_jump_alignment=float(np.mean(r["readout"])),crossing_alignment=float(np.mean(r["root_mass"])),
                        median_nearest_crossing_milliradians=float(np.median(r["nearest_mm"])) if r["nearest_mm"] else None,
                        no_model_crossing_on_line=r["missed"]))
    return out


def describe(y,p):
    return [dict(horizon=int(h),positive=float(y[:,j].mean()),
                 balanced_accuracy=float(balanced_accuracy_score(y[:,j],p[:,j]>=.5)),
                 brier=float(np.mean((y[:,j]-np.clip(p[:,j],0,1))**2)),
                 auc=float(roc_auc_score(y[:,j],p[:,j]))) for j,h in enumerate(HORIZONS)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache",type=Path,required=True)
    parser.add_argument("--output",type=Path,default=Path("physical_atlas.json"))
    args = parser.parse_args()
    torch.set_num_threads(1)
    net,_ = cc.load(args.cache)
    trained = [(w.astype(float),b.astype(float)) for w,b in net]
    random = atlas.affines(atlas.make_model((120,84),91891,inputs=4,outputs=202))
    data = np.load(args.cache/"cart_paths.npz")
    base,x = make_lines()
    t,_ = cc.rollout(net,x,60)
    y = t[:,None]>=HORIZONS
    boundaries = switches(net,base,y.reshape(len(base),len(ANGLE),-1))
    np.savez_compressed(args.cache/"cart_atlas_lines.npz",base=base,angles=ANGLE,labels=y,
                        owner=boundaries[0],horizon_id=boundaries[1],location=boundaries[2])
    out = {}
    tr,val = np.arange(1024),np.arange(1024,1536)
    target = (data["length"][:,None]>=HORIZONS).astype(float)
    shuffle = target.copy()
    shuffle[tr] = shuffle[np.random.default_rng(97173).permutation(tr)]
    for tag,layers,labels in (("trained",trained,target),("random",random,target),("shuffled",trained,shuffle)):
        feat = hidden(layers,data["state"])
        w,b = ridge_fit(feat,labels,tr,val)
        pred = hidden(layers,x)@w+b
        out[tag] = dict(performance=describe(y,pred),geometry=trace(layers,base,boundaries,w,b,labels))
    all_mass,_,action = cc.source_forward(net,x)
    mass = all_mass[np.arange(len(x)),action]
    cuts = cc.discounted(HORIZONS,cc.GAMMA)
    p = mass@(cc.GRID[:,None]>=cuts)
    out["native_bins"] = describe(y,p)
    out["native_mean_as_deterministic"] = describe(y,(mass@cc.GRID)[:,None]>=cuts)
    args.output.write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8",newline="\n")


if __name__=="__main__":
    main()
