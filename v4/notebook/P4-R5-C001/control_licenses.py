"""Physical deadline licenses for an initial angle interval and frozen critic."""

import argparse
import json
from pathlib import Path

import atlas
import cart_critic as cc
import numpy as np
import torch


RADII = (.00025,.0025,.010)
HORIZONS = (10,25,60)
LIMIT = np.array([2.4,12*np.pi/180])
CASH_PADDING = .0005
BOX_CAP = 8


def widened(a,b):
    pad = 3e-13*(1+max(abs(a),abs(b)))
    return a-pad,b+pad


def plus(x,y):
    return widened(x[0]+y[0],x[1]+y[1])


def times(x,y):
    endpoints = [a*b for a in x for b in y]
    return widened(min(endpoints),max(endpoints))


def scale(x,a):
    return times(x,(a,a))


def square(x):
    low = 0. if x[0]<=0<=x[1] else min(x[0]**2,x[1]**2)
    return widened(low,max(x[0]**2,x[1]**2))


def physics(box,action):
    pos,vel,theta,omega = box.T
    sin = widened(np.sin(theta[0]),np.sin(theta[1]))
    ends = np.cos(theta)
    cos = widened(min(ends),1. if theta[0]<=0<=theta[1] else max(ends))
    force = 10. if action else -10.
    tmp = scale(plus((force,force),scale(times(square(omega),sin),.05)),1/1.1)
    numerator = plus(scale(sin,9.8),scale(times(cos,tmp),-1.))
    denominator = scale(plus((4/3,4/3),scale(square(cos),-.1/1.1)),.5)
    angular = times(numerator,widened(1/denominator[1],1/denominator[0]))
    horizontal = plus(tmp,scale(times(angular,cos),-.05/1.1))
    return np.array([plus(pos,scale(vel,.02)),plus(vel,scale(horizontal,.02)),
                     plus(theta,scale(omega,.02)),plus(omega,scale(angular,.02))]).T


def expected_bounds(l,u,grid):
    """Exact extrema of the scalar mean for one box of possible logits."""
    offset = np.max(u)
    a,b = np.exp(l-offset),np.exp(u-offset)
    def cut_values(left,right):
        den = np.r_[0.,np.cumsum(left)]+np.r_[np.cumsum(right[::-1])[::-1],0.]
        num = np.r_[0.,np.cumsum(left*grid)]+np.r_[np.cumsum((right*grid)[::-1])[::-1],0.]
        if den.min()<1e-250:
            return None
        return num/den
    lower,upper = cut_values(b,a),cut_values(a,b)
    if lower is None or upper is None:
        return grid[0],grid[-1]
    return lower.min(),upper.max()


class Judge:
    def __init__(self,net):
        self.layers = [(w.astype(float),b.astype(float),abs(w.astype(float))) for w,b in net]
        self.grid = cc.GRID.astype(float)

    def logits(self,box,mode):
        center,radius = box.mean(axis=0),(box[1]-box[0])/2
        if mode=="box":
            for w,b,absw in self.layers[:-1]:
                center,radius = center@w+b,radius@absw+1e-11
                lo,hi = np.maximum(0.,center-radius),np.maximum(0.,center+radius)
                center,radius = (lo+hi)/2,(hi-lo)/2
            w,b,absw = self.layers[-1]
            mid = center@w+b
            spread = radius@absw+1e-9
            return (mid-spread).reshape(2,-1),(mid+spread).reshape(2,-1)
        gens = np.diag(radius)
        for w,b,_ in self.layers[:-1]:
            center,gens = center@w+b,gens@w
            radius = abs(gens).sum(0)+1e-11
            low,high = center-radius,center+radius
            mixed = (low<0)&(high>0)
            factor = (low>=0).astype(float)
            factor[mixed] = high[mixed]/(high[mixed]-low[mixed])
            extra = -.5*low[mixed]*factor[mixed]
            center,gens = center*factor,gens*factor
            if np.any(mixed):
                center[mixed] += extra
                new = np.zeros((len(extra),len(center)))
                new[np.arange(len(extra)),np.flatnonzero(mixed)] = extra
                gens = np.vstack((gens,new))
        w,b,_ = self.layers[-1]
        center = (center@w+b).reshape(2,-1)
        gen = (gens@w).reshape(len(gens),2,-1)
        # A common logit shift cancels from each probability distribution.
        ix = center.argmax(1)
        center -= center[np.arange(2),ix][:,None]
        gen -= gen[:,np.arange(2),ix][:,:,None]
        radius = abs(gen).sum(0)+1e-8
        return center-radius,center+radius

    def choices(self,box,mode):
        l,u = self.logits(box,mode)
        q = [expected_bounds(a,b,self.grid) for a,b in zip(l,u)]
        if q[0][0]>q[1][1]+CASH_PADDING:
            return (0,)
        if q[1][0]>q[0][1]+CASH_PADDING:
            return (1,)
        return (0,1)


def trim(box):
    """Can some state have failed, and which bounding box remains live?"""
    coords = [0,2]
    fail = bool((box[0,coords]<-LIMIT).any() or (box[1,coords]>LIMIT).any())
    if (box[1,coords]<-LIMIT).any() or (box[0,coords]>LIMIT).any():
        return True,None
    box[0,coords] = np.maximum(box[0,coords],-LIMIT)
    box[1,coords] = np.minimum(box[1,coords],LIMIT)
    return fail,box


def merged(boxes):
    if len(boxes)<=BOX_CAP:
        return boxes
    ordered = sorted(boxes,key=lambda z:z[:,2].sum())
    return [np.array([block[:,0].min(0),block[:,1].max(0)]) for block in np.array_split(ordered,BOX_CAP)]


def check(judge,state,radius,mode):
    x = np.tile(state,(2,1))
    x[:,2] += [-radius,radius]
    possible = [x]
    failed,stopped = False,False
    checks,branches,merges = 0,0,0
    out = {}
    for step in range(1,max(HORIZONS)):
        future = []
        for box in possible:
            choices = (0,1) if mode=="all" else judge.choices(box,"box" if mode=="box" else "zone")
            checks += 1
            branches += len(choices)>1
            if mode=="strict" and len(choices)>1:
                stopped = True
                break
            for a in choices:
                bad,live = trim(physics(box,a))
                failed |= bad
                if live is not None:
                    future.append(live)
        merges += len(future)>BOX_CAP
        possible = [] if stopped else merged(future)
        if step+1 in HORIZONS:
            code = "unknown" if stopped or (failed and bool(possible)) else ("safe" if possible else "fails")
            out[step+1]=dict(label=code,visits=checks,branch_visits=branches,merging_steps=merges)
    return out


def panel(cache):
    rng = np.random.default_rng(743881)
    lines = np.load(cache/"cart_atlas_lines.npz")
    base = lines["base"][:32].copy()
    base[:,2] = rng.uniform(-.18,.18,len(base))
    observed = np.flatnonzero((lines["horizon_id"]==1)&(abs(lines["location"])<.178))
    nearest = rng.choice(observed,32,replace=False)
    switch = lines["base"][lines["owner"][nearest]].copy()
    switch[:,2] = lines["location"][nearest]+rng.choice([-.01,-.002,.002,.01],32)
    reached = np.load(cache/"cart_reached.npz")["state"][1536:1600]
    reached = reached[abs(reached[:,2])<.19][:32]
    assert len(reached)==32
    return np.vstack((base,switch,reached)),np.repeat(("unselected","near_switch","reached"),32)


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--cache",required=True,type=Path)
    args.add_argument("--output",type=Path,default=Path("control_licenses.json"))
    ns = args.parse_args()
    torch.set_num_threads(1)
    net,_ = cc.load(ns.cache)
    judge = Judge(net)
    states,groups = panel(ns.cache)
    out = []
    for radius in RADII:
        points = np.repeat(states,33,axis=0)
        points[:,2] += np.tile(np.linspace(-radius,radius,33),len(states))
        lengths = cc.rollout(net,points,60)[0].reshape(-1,33)
        for mode in ("all","strict","box","zone"):
            records = [check(judge,x,radius,mode) for x in states]
            for h in HORIZONS:
                for group in np.unique(groups):
                    ids = np.flatnonzero(groups==group)
                    rows = [records[i][h] for i in ids]
                    label = np.array([r["label"] for r in rows])
                    true = lengths[ids]>=h
                    mismatch = (np.any(~true,axis=1)&(label=="safe"))|(np.any(true,axis=1)&(label=="fails"))
                    assert not mismatch.any(),(radius,mode,h,group,ids[mismatch])
                    out.append(dict(radius=radius,method=mode,horizon=h,group=str(group),cases=len(ids),
                                    licenses_success=int(sum(label=="safe")),licenses_failure=int(sum(label=="fails")),
                                    sample_mixed=int(sum(np.any(true,1)&np.any(~true,1))),
                                    mean_state_boxes=float(np.mean([v["visits"] for v in rows])),
                                    mean_ambiguous_at_visits=float(np.mean([v["branch_visits"] for v in rows])),
                                    mean_merging_steps=float(np.mean([v["merging_steps"] for v in rows]))))
            print(radius,mode,flush=True)
    ns.output.write_text(json.dumps(dict(cash_padding=CASH_PADDING,live_box_budget=BOX_CAP,rows=out),indent=2)+"\n",
                         encoding="utf-8",newline="\n")


if __name__=="__main__":
    main()
