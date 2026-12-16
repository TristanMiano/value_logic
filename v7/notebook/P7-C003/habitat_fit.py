"""Distorted choices and neural cohorts. P7-C003 · Codex (GPT-6)."""
import sys
from pathlib import Path
import numpy as np
from gardens import world,train
from garden_vote import preview,assign

GROUPS=[(881952,.015),(630257,.08),(777431,.12),(804375,.015),(1893552,.08),
        (570617,.015),(6403852,.08),(804375,.015),(1893552,.08)]
PAIRS=96


def district(group):
    seed,s=GROUPS[group]
    rng=np.random.default_rng([17041,seed])
    def raw(offset):
        return world(PAIRS,2,seed+offset)[::2].astype(float)
    def distort(a):
        z=a+rng.normal(0.,s,a.shape)
        z-=z.mean(1,keepdims=True)
        return z/np.linalg.norm(z,axis=2).max(1)[:,None,None]
    z=raw(0)
    mission=distort(z)
    u=np.stack([mission,-mission],axis=1).reshape(-1,3,2)
    site=distort(z if group not in (2,3,4) else raw(1))
    axes=distort(z if group not in (2,3,4) else raw(2))
    old=.5*(np.roll(site,1,axis=1)-np.roll(site,-1,axis=1))
    base=np.concatenate([axes,old],axis=1)
    traffic=rng.lognormal(0.,2*s,(PAIRS,6))
    traffic/=traffic.sum(1,keepdims=True)
    return u,base,site,traffic


def fit(work,group):
    seed,s=GROUPS[group]
    u,base,site,traffic=district(group)
    for i,_,m in train(seed,PAIRS,2,'max',3,0.,1024,users=u.astype(np.float32)):
        if i==1024:
            select,act,own=assign(*preview(u.astype(np.float32),m,0,seed=seed+8))
            w=m.w.detach().numpy().astype(float)
            w=(w-w.mean(2,keepdims=True)).transpose(0,2,1)
            np.savez(work/f'habitat_{group}.npz',u=u,base=base,site=site,
                     traffic=traffic,w=w,selection=select)
            print(group,flush=True)


if __name__=='__main__':
    for group in list(map(int,sys.argv[2:])) or range(3):
        fit(Path(sys.argv[1]),group)
