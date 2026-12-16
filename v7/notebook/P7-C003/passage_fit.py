"""Fresh appointment and revision cohorts. P7-C003. Codex (GPT-6)."""
from pathlib import Path
import sys
import torch
import numpy as np
from gardens import train,world,Max

IDS={2:(2041506,160),5:(5874650,80)}


def fit(work,d):
    seed,n=IDS[d]
    for i,u,m in train(seed,n,d,'max',d+1,0.,1024):
        if i==1024:
            np.savez(work/f'passage_{d}.npz',w=m.w.detach().numpy())


def load(work,d):
    seed,n=IDS[d]
    model=Max(np.random.default_rng(0),n*2,d,d+1)
    with np.load(work/f'passage_{d}.npz') as a:
        model.load_state_dict(dict(w=torch.from_numpy(a['w'])))
    return world(n,d,seed),model


if __name__=='__main__':
    for d in list(map(int,sys.argv[2:])) or list(IDS):
        fit(Path(sys.argv[1]),d)
