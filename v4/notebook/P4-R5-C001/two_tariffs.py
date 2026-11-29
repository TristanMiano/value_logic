"""Train W4 judges when the two verification offers have independent fees."""

import argparse
import json
from pathlib import Path

import atlas
from archive import panels, signed_warrants
import numpy as np
import torch
from torch.nn import functional as F


SCALE = np.array([5,5,5,5,5,5,1,1,.4,.4])
LOADS = np.array([[0.,0.],[1.,0.],[0.,1.]])
METHODS = ("net_values","net_choices","metered_choices","shuffled_choices")
STEPS = 3200


def gross(files):
    u,v = abs(signed_warrants(files[:,:6])).T
    dx,dj = files[:,6:8].T
    return (1 + np.column_stack((u*v,dx*v,dj*u)))/2


def panel(original, seed):
    rng = np.random.default_rng(seed)
    raw = np.column_stack((original,rng.uniform(0,.4,len(original))))
    net = gross(raw) - raw[:,-2:]@LOADS.T
    return raw,net


def evaluate(file, method, menus):
    x = menus/SCALE
    raw = atlas.forward(file,x[:,:8] if method == "metered_choices" else x)/2
    return raw-menus[:,8:]@LOADS.T if method == "metered_choices" else raw


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache",type=Path,required=True)
    parser.add_argument("--output",type=Path,default=Path("two_tariffs.json"))
    args = parser.parse_args()
    args.cache.mkdir(exist_ok=True,parents=True)
    torch.set_num_threads(1)
    torch.use_deterministic_algorithms(True)
    train,test,_ = panels()
    m,v = panel(train,56891)
    test,truth = panel(test,59176)
    x,y = atlas.tensor(m/SCALE),atlas.tensor(2*(v-.5))
    choices = y.argmax(1)
    shuffle = np.random.default_rng(1740).permutation(len(m))
    spend = atlas.tensor(2*m[:,8:]@LOADS.T)
    out = []
    for seed in atlas.SEEDS:
        for method in METHODS:
            metered = method == "metered_choices"
            model = atlas.make_model((32,32),seed,inputs=8 if metered else 10,outputs=3)
            opt = torch.optim.Adam(model.parameters(),lr=.002)
            gen = torch.Generator().manual_seed(seed+801)
            labels = choices[shuffle] if method == "shuffled_choices" else choices
            for _ in range(STEPS):
                ids = torch.randint(len(x),(256,),generator=gen)
                raw = model(x[ids,:8] if metered else x[ids])
                net = raw-spend[ids] if metered else raw
                loss = (net-y[ids]).square().mean() if method == "net_values" else F.cross_entropy(net/.03,labels[ids])
                opt.zero_grad(set_to_none=True)
                loss.backward()
                opt.step()
            torch.save(model.state_dict(),args.cache/f"tariffs-{seed}-{method}.pt")
            score = evaluate(atlas.affines(model),method,test)
            pick = score.argmax(1)
            regret = truth.max(1)-truth[np.arange(len(pick)),pick]
            out.append(dict(seed=seed,method=method,accuracy=float(np.mean(regret<1e-9)),
                            regret=float(regret.mean()),maximum_regret=float(regret.max()),
                            action_frequency=(np.bincount(pick,minlength=3)/len(pick)).tolist()))
            print(seed,method,out[-1]["regret"],flush=True)
    args.output.write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8",newline="\n")


if __name__ == "__main__":
    main()
