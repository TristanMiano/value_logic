"""Paired histories, no shared parameters. Codex (GPT-6) · P7-C003."""
import numpy as np
from pathlib import Path
import sys
from gardens import train,Max,Sets,world
import torch

ARMS=[(2,h,r) for h in [2,3,8,-16] for r in ([0,2,10,50] if h in (3,8) else [0,50])]
ARMS+=[(5,h,r) for h in [6,16,-16] for r in [0,50]]
SEEDS={2:(6175862,128),5:(560491,64)}
AGES=(0,128,1024)


def file(work,d,h,r,t):
    return work/f'garden_{d}_{h}_{r}_{t}.npz'


def jobs(work,tag):
    d,h,r=ARMS[tag]
    seed,pairs=SEEDS[d]
    for i,_,model in train(seed,pairs,d,'max' if h>0 else 'sets',abs(h),r*.01,max(AGES)):
        if i in AGES:
            np.savez(file(work,d,h,r,i),**{k:v.detach().numpy() for k,v in model.named_parameters()})
    print(tag,d,h,r,flush=True)


def restore(work,d,h,r,t):
    seed,pairs=SEEDS[d]
    m=(Max if h>0 else Sets)(np.random.default_rng(0),2*pairs,d,abs(h))
    with np.load(file(work,d,h,r,t)) as data:
        m.load_state_dict({k:torch.from_numpy(v) for k,v in data.items()})
    return world(pairs,d,seed),m


if __name__=='__main__':
    for tag in list(map(int,sys.argv[2:])) or range(len(ARMS)):
        jobs(Path(sys.argv[1]),tag)
