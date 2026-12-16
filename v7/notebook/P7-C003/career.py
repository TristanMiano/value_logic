"""Entrant experiment with decisions that outlast the market.
P7-C003 · Codex (GPT-6)."""
from pathlib import Path
import sys
import numpy as np
import torch
from bundle import N,News,EXTRA
from reports import reward
from retire import step

SEED=5343930
TERMS=['like','mixed','single']
SETS=[(16,1),(16,-1),(5,1),(40,1)]
CASES=[(w,t,term) for w,t in SETS for term in TERMS]


def fit(work,index):
    w,pressure,contract=CASES[index]
    rng=np.random.default_rng([806935,SEED])
    m=News(2*N,w,SEED)
    account=reward(N,pressure)
    for i in range(-576,1024):
        if i in (-576,-192):
            opt=torch.optim.Adam(m.parameters(),lr=.006)
        if i in (0,768):
            opt.param_groups[0]['lr']*=.35
        slots=rng.integers(16,size=(2*N,32,2))
        if i>=0:
            slots[:,16:]+=16
        elif i>=-192:
            slots+=16
        step(m,opt,'single' if i<0 else contract,0. if i<0 else .30,slots,account)
    with torch.no_grad():
        np.savez(work/f'career_{index}.npz',
              old=m().numpy().astype(float).reshape(2*N,2,16,2),
              new=m(EXTRA).numpy()[:,:len(EXTRA)].astype(float))
    print(index,flush=True)


if __name__=='__main__':
    for j in list(map(int,sys.argv[2:])) or range(len(CASES)):
        fit(Path(sys.argv[1]),j)
