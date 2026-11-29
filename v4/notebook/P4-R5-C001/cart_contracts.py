"""Revalue frozen survival contracts after observing a lottery over initial states."""

import argparse
import json
from pathlib import Path

import atlas
import cart_critic as cc
from control_critic import ridge_fit
import numpy as np
from sklearn.ensemble import ExtraTreesRegressor


def scalar_transfer(z,beta):
    return -np.expm1(np.log(np.maximum(1-np.clip(z,0,100)/100,1e-16))*np.log(beta)/np.log(cc.GAMMA))/(1-beta)


def features(x,h,mass):
    random_net = atlas.make_model((120,84),91891,inputs=4,outputs=202)
    random = x.copy()
    for w,b in atlas.affines(random_net)[:-1]:
        random = np.maximum(0.,random@w+b)
    return dict(critic_h2=h,untrained_h2=random,source_scalar=(mass@cc.GRID)[:,None],bin_masses=mass)


def fit_alternatives(x,h,mass,t):
    train,val = np.arange(1024),np.arange(1024,1536)
    y = np.column_stack([cc.discounted(t,1-j*cc.C) for j in cc.J])
    predictions = {}
    for name,feat in features(x,h,mass).items():
        z = feat.astype(float)
        w,b = ridge_fit(z,y,train,val)
        predictions[name] = z@w+b
    raw = ExtraTreesRegressor(n_estimators=160,min_samples_leaf=2,random_state=44077,n_jobs=1)
    raw.fit(x[train],y[train])
    predictions["physical_state_trees"] = raw.predict(x)
    return y,predictions


def episode_result(v,score,price):
    true = v-price
    net = score-price
    if np.any(price):
        true = np.column_stack((true,np.zeros(len(true))))
        net = np.column_stack((net,np.zeros(len(net))))
    j = net.argmax(1)
    loss = true.max(1)-true[np.arange(len(true)),j]
    return dict(regret=float(np.mean(loss)),correct=float(np.mean(loss<1e-7)))


def evaluate(data,identity="broad"):
    x,t,h,mass = [data[k] for k in ("state","length","hidden","mass")]
    y,fits = fit_alternatives(x,h,mass,t)
    rng = np.random.default_rng(85337)
    ids = rng.integers(1536,len(t),(8192,4,2))
    fees = rng.uniform(0,4,ids.shape[:2])
    mu = mass@cc.GRID
    old = mu[ids].mean(2)
    dist = cc.projected(1000)
    out = []
    for l,j in enumerate(cc.J):
        beta = 1-j*cc.C
        truth = y[ids,l].mean(2)
        native_state = mass@cc.patience(j)
        ideal_state = (dist@cc.patience(j)[50:])[t]
        score = {"categorical":native_state[ids].mean(2),
                 "scalar_after_mixing":scalar_transfer(old,beta),
                 "scalar_before_mixing":scalar_transfer(mu,beta)[ids].mean(2),
                 "old_ranking":old,"ideal_projected":ideal_state[ids].mean(2),
                 **{k:f[ids,l].mean(2) for k,f in fits.items()}}
        # old_ranking pays an unchanged fee from the old account. Its old values
        # are in the same cash units, though the new contract discounts differently.
        table = {k:dict(free=episode_result(truth,s,np.zeros_like(fees)),
                        fees=episode_result(truth,s,fees)) for k,s in score.items()}
        check = slice(1536,None)
        state_rmse = {k:float(np.mean((v[check]-y[check,l])**2)**.5) for k,v in
                      {"categorical":native_state,"individual_scalar":scalar_transfer(mu,beta),
                       **{k:f[:,l] for k,f in fits.items()}}.items()}
        out.append(dict(j=j,beta=beta,measured=table,state_rmse=state_rmse))
    # Exhibit actual available horizons with the same old expected payment.
    test_t = t[1536:]
    alias = {}
    if all((test_t == z).any() for z in (5,20,1000)):
        a,m,b = np.array([5,20,1000])
        base = cc.discounted(np.array([a,m,b]),cc.GAMMA)
        w = (base[1]-base[0])/(base[2]-base[0])
        alias["long_probability"] = float(w)
        alias["realized_state_indices"] = [int(1536+np.flatnonzero(test_t==z)[0]) for z in (a,m,b)]
        alias["values"] = []
        for beta in (.995,.99,.98,.95,.90,.75,.50):
            v = cc.discounted(np.array([a,m,b]),beta)
            alias["values"].append(dict(beta=beta,certain=v[1],lottery=(1-w)*v[0]+w*v[2]))
    return dict(population=identity,rows=out,matched_old_value=alias)


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--cache",type=Path,required=True)
    args.add_argument("--data",default="cart_paths.npz")
    args.add_argument("--output",type=Path,default=Path("cart_contracts.json"))
    ns = args.parse_args()
    data = np.load(ns.cache/ns.data)
    result = evaluate(data,ns.data)
    ns.output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8",newline="\n")


if __name__=="__main__":
    main()
