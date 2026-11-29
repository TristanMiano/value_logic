"""Generate legally reached states after a public force disturbance."""

import argparse
import json
from pathlib import Path

import atlas
import cart_contracts
import cart_critic as cc
import numpy as np
import torch


def main():
    par = argparse.ArgumentParser(description=__doc__)
    par.add_argument("--cache",type=Path,required=True)
    par.add_argument("--output",type=Path,default=Path("cart_recovery.json"))
    a = par.parse_args()
    torch.set_num_threads(1)
    net,_ = cc.load(a.cache)
    rng = np.random.default_rng(109349)
    population = 8192
    x = rng.uniform(-.05,.05,(population,4))
    alive = np.ones(population,bool)
    for _ in range(24):
        _,_,action = cc.source_forward(net,x)
        x,failed = cc.step(x,action)
        alive &= ~failed
    assert alive.all()
    duration = rng.integers(0,23,population)
    force = rng.integers(0,2,population)
    for t in range(22):
        where = np.flatnonzero((duration>t)&alive)
        x[where],failed = cc.step(x[where],force[where])
        alive[where[failed]] = False
    ids = np.flatnonzero(alive)[:3072]
    assert len(ids)==3072
    last = int(ids[-1])+1
    x = x[ids]
    length,capped = cc.rollout(net,x,1000)
    mass,hid,ac = cc.source_forward(net,x)
    p = mass[np.arange(len(x)),ac].astype(float)
    p /= p.sum(1,keepdims=True)
    cache = dict(state=x,length=length,capped=capped,mass=p,hidden=hid)
    np.savez_compressed(a.cache/"cart_reached.npz",**cache)
    ideal = cc.projected(1000)[length]
    tv = (p[:,:50].sum(1)+abs(p[:,50:]-ideal).sum(1))/2
    raw = p@cc.GRID
    value = cc.discounted(length,.99)
    result = dict(attempted_until_full=last,early_falls=last-len(ids),survivors_used=len(x),
                  mean_disturbance_survived=float(duration[ids].mean()),
                  mean_disturbance_failed=float(duration[:last][~alive[:last]].mean()),
                  test_cap=float(capped[1536:].mean()),mean_test_length=float(length[1536:].mean()),
                  test_cash_rmse=float(np.mean((raw[1536:]-value[1536:])**2)**.5),
                  test_tv_to_ideal_quantiles=np.quantile(tv[1536:],[.1,.5,.9]).tolist(),
                  contracts=cart_contracts.evaluate(cache,"reached after disturbance"))
    a.output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8",newline="\n")


if __name__=="__main__":
    main()
