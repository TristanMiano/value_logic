"""Recover compatible value differences from continuous and sampled tariff choices."""

import argparse
from itertools import permutations
import json
from pathlib import Path

import atlas
from archive import panels
import local_implication as geo
import numpy as np
from scipy.optimize import linprog
import torch
import two_tariffs as tt


N = tt.LOADS
CYCLES = [(0,1),(0,2),(1,2),(0,1,2),(0,2,1)]


def arc_matrix(outcomes):
    arc = np.full((3,3),np.inf)
    for a,prices in outcomes:
        if len(prices):
            arc[a] = np.minimum(arc[a], np.min(prices@(N-N[a]).T,axis=0))
    return arc


def recover(h):
    means = [sum(h[a,b] for a,b in zip(c,c[1:]+c[:1]))/len(c) for c in CYCLES]
    gap = max(0.,-min(means))
    pair = max(0.,-min(means[:3]))
    used = np.isfinite(h[:,0])
    d = h + gap
    np.fill_diagonal(d,0.)
    for j in range(3):
        d = np.minimum(d,d[:,j,None]+d[None,j,:])
    assert d.diagonal().min() > -1e-7
    g = np.mean(d[used]-d[used,:1],axis=0)
    assert np.max((g[None,:]-g[:,None]-h)[used]) <= gap + 1e-7
    return dict(g=g,delta=gap,pair=pair,used=int(sum(used)),paths=d)


def lp_check(h):
    rows, upper = [],[]
    for a,b in permutations(range(3),2):
        if np.isfinite(h[a,b]):
            vec = np.zeros(4)
            vec[b],vec[a],vec[3] = 1.,-1.,-1.
            rows.append(vec)
            upper.append(h[a,b])
    res = linprog([0.,0.,0.,1.],A_ub=rows,b_ub=upper,bounds=[(0,0),(None,None),(None,None),(0,None)])
    assert res.success
    return res.fun


def mapping(row):
    m = np.zeros((3,10))
    m[2,:8] = row[:8]/tt.SCALE[:8]
    m[:2,8:] = np.eye(2)
    return m


def planes(g):
    f = np.vstack((-.4*N.T,g))
    return [(geo.SQUARE,f[:,1]-f[:,0],f[:,1]-f[:,2])]


def regions(cells):
    outcomes = []
    for poly,p,q in cells:
        scores = (np.zeros(3),p,p-q)
        for a in range(3):
            part = poly
            for b in range(3):
                if b != a and len(part):
                    part = geo.clip(part,scores[a]-scores[b])
            if len(part):
                outcomes.append((a,.4*part))
    return outcomes


def grid_fares(n):
    x,y = np.meshgrid(np.linspace(0,.4,n),np.linspace(0,.4,n))
    return np.column_stack((x.flatten(),y.flatten()))


def metric(g,c,actions):
    net = g-c@N.T
    loss = net.max(1)-net[np.arange(len(net)),actions]
    return float(loss.mean())


def one(row, layers, method, outside):
    true = tt.gross(row[None])[0]
    def predict(c):
        if method == "oracle":
            return true-c@N.T
        if method == "habit":
            return np.tile([0.,-1.,-1.],(len(c),1))
        menus = np.column_stack((np.tile(row[:8],(len(c),1)),c))
        return tt.evaluate(layers,method,menus)
    if method in ("oracle","metered_choices"):
        cells = planes(predict(np.zeros((1,2)))[0])
    elif method == "habit":
        cells = [(geo.SQUARE,np.array([0.,0.,-1]),np.zeros(3))]
    else:
        cells = geo.charts(layers,mapping(row))
    h = arc_matrix(regions(cells))
    fit = recover(h)
    delta = fit["delta"]
    assert abs(delta-lp_check(h)) < 1e-7
    whole_truth_loss = float(np.max(true[None,:]-true[:,None]-h))
    g = fit["g"]
    loss = metric(true,outside,(g-outside@N.T).argmax(1))
    scores = predict(outside)
    data = dict(whole_delta=delta,pair_delta=fit["pair"],triple_extra=delta-fit["pair"],
                genuine_worst=whole_truth_loss,observed_actions=fit["used"],
                width=float(np.max(fit["paths"]+fit["paths"].T)) if fit["used"] == 3 else None,
                cash_span_error=float(np.ptp(g-true)),outside_recovered=loss,
                outside_native=metric(true,outside,scores.argmax(1)))
    for k in (5,17):
        c = grid_fares(k)
        v = predict(c)
        ties = v >= v.max(1,keepdims=True)-1e-11
        small = recover(arc_matrix([(a,c[ties[:,a]]) for a in range(3)]))
        assert small["delta"] <= delta+1e-7
        data[f"grid{k}_lower"] = small["delta"]
        data[f"grid{k}_outside"] = metric(true,outside,(small["g"]-outside@N.T).argmax(1))
    return data


def averaged(rows):
    result = {}
    for key in rows[0]:
        values = [r[key] for r in rows if r[key] is not None]
        result[key] = {"mean":float(np.mean(values)),"max":float(np.max(values)),
                       "count":len(values)} if values else None
    result["all_actions_rate"] = float(np.mean([r["observed_actions"] == 3 for r in rows]))
    result["triple_increases_rate"] = float(np.mean([r["triple_extra"] > 1e-6 for r in rows]))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache",type=Path,required=True)
    parser.add_argument("--output",type=Path,default=Path("tariff_recovery.json"))
    args = parser.parse_args()
    _,rows,_ = panels()
    gains = tt.gross(rows)
    lead = gains[:,1:]-gains[:,:1]
    panels_ = {"natural":rows[:32], "both_profitable":rows[(lead.min(1)>.025)&(lead.max(1)<.35)][:32]}
    assert all(len(b)==32 for b in panels_.values())
    rng = np.random.default_rng(50173)
    c = rng.uniform(-.15,.55,(8192,2))
    outside = c[((c<0)|(c>.4)).any(1)][:4096]
    example = arc_matrix([(i,np.array([c])) for i,c in enumerate(((.21,.38),(.20,.12),(.39,.30)))])
    witness = recover(example)
    assert abs(witness["delta"]-.17/3)<1e-10 and witness["pair"]==0
    results = []
    for method in ("oracle","habit",*tt.METHODS):
        for seed in (atlas.SEEDS if method in tt.METHODS else [0]):
            layers = None
            if seed:
                model = atlas.make_model((32,32),seed,inputs=8 if method=="metered_choices" else 10,outputs=3)
                model.load_state_dict(torch.load(args.cache/f"tariffs-{seed}-{method}.pt",weights_only=True))
                layers = atlas.affines(model)
            for label,group in panels_.items():
                observed = [one(row,layers,method,outside) for row in group]
                results.append(dict(method=method,seed=seed,group=label,cases=len(group),metrics=averaged(observed)))
            print(method,seed,flush=True)
    data = dict(discrete_witness={"pair":witness["pair"],"cycle":witness["delta"]},
                outside_prices=len(outside),results=results)
    args.output.write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8",newline="\n")


if __name__ == "__main__":
    main()
