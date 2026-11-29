"""Train scalar value networks on three mixed, separately or jointly exercisable offers."""

import argparse
import json
from pathlib import Path

import atlas
import numpy as np
import torch


ROT = np.linalg.qr(np.random.default_rng(90267).normal(size=(8,8)))[0]
NORM = .35*(np.eye(8)[:3]-np.eye(8)[3:6])
ARCHS = {"shallow":(24,), "deep":(12,9)}
MARKETS = ("separate","exclusive")
TARGETS = ("settled","expected","shuffled","initial")


def economic(z, market):
    prob = .5+.35*z[:,:3]
    cost = .5+.35*z[:,3:6]
    net = prob-cost
    if market == "separate":
        exercise = net > 0.
    else:
        best = net.argmax(1)
        exercise = np.zeros(net.shape,dtype=bool)
        exercise[np.arange(len(z)),best] = net.max(1)>0.
    value = .2+(exercise*net).sum(1)
    return prob,cost,net,exercise,value


def table(size, seed, market):
    rng = np.random.default_rng(seed)
    z = rng.uniform(-1.,1.,(size,8))
    prob,cost,_,exercise,value = economic(z,market)
    sample = .2+(((rng.random(prob.shape)<prob)-cost)*exercise).sum(1)
    return z,sample,value


def check(model,z,market):
    layers = atlas.affines(model)
    h = z@ROT
    gates = []
    for w,b in layers[:-1]:
        h = np.maximum(0.,h@w+b)
        gates.append(h>0)
    w,b = layers[-1]
    pred = (h@w+b)[:,0]
    grad = np.broadcast_to(w[:,0],h.shape)
    for (w,b),active in zip(layers[-2::-1],gates[::-1]):
        grad = (grad*active)@w.T
    slope = -(grad@ROT.T)[:,3:6]/.35
    _,_,net,exercise,value = economic(z,market)
    if market == "separate":
        buy = slope>.5
    else:
        j = slope.argmax(1)
        buy = np.zeros_like(exercise)
        buy[np.arange(len(buy)),j] = slope.max(1)>.5
    loss = value-.2-(buy*net).sum(1)
    return dict(parameters=sum(p.numel() for p in model.parameters()),
                cash_rmse=float(np.mean((pred-value)**2)**.5),derivative_mae=float(abs(slope-exercise).mean()),
                exact_choices=float(np.mean(np.all(buy==exercise,axis=1))),mean_regret=float(loss.mean()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache",type=Path,required=True)
    parser.add_argument("--output",type=Path,default=Path("option_units.json"))
    args = parser.parse_args()
    args.cache.mkdir(exist_ok=True,parents=True)
    torch.set_num_threads(1)
    torch.use_deterministic_algorithms(True)
    results = []
    for market in MARKETS:
        z,sample,value = table(131072,63077,market)
        test = table(16384,107531,market)[0]
        x = atlas.tensor(z@ROT)
        perm = np.random.default_rng(92357).permutation(len(x))
        for seed in atlas.SEEDS:
            for name,width in ARCHS.items():
                for training in TARGETS:
                    model = atlas.make_model(width,seed,inputs=8,outputs=1)
                    if training != "initial":
                        values = {"expected":value,"settled":sample,"shuffled":sample[perm]}[training]
                        atlas.fit(model,x,atlas.tensor(values[:,None]),seed,steps=4500)
                    torch.save(model.state_dict(),args.cache/f"option-{market}-{name}-{seed}-{training}.pt")
                    results.append(dict(market=market,architecture=name,seed=seed,training=training,
                                        **check(model,test,market)))
                print(market,name,seed,flush=True)
    args.output.write_text(json.dumps(results,indent=2)+"\n",encoding="utf-8",newline="\n")


if __name__ == "__main__":
    main()
