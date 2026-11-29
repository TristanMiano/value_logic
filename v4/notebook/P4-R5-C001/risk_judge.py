"""Reprice eight legal holdings in a utility network and recover a new conjunction claim."""

import argparse
from itertools import product
import json
from pathlib import Path

import atlas
import numpy as np
from power_options import MENUS, contexts, paired_blocks, strikes
from power_source import observed
from scipy.spatial.distance import cdist
import torch
from torch import nn


BITS=np.array(list(product((0,1), repeat=3)))
UTILITY=1-np.exp(-(BITS@BITS.T))
# Rows F(B) = sum_{A subset B} coefficient_A * moment_A; invert by subset differences.
INV=np.array([[(-1.)**(sum(a)-sum(b)) if all(b<=a) else 0. for b in BITS]
              for a in BITS])
FACTOR=np.array([1. if not a.any() else (-1.)**(sum(a)+1)*(-np.expm1(-1.))**sum(a)
                 for a in BITS])
MOMENTS=INV/FACTOR[:,None]


class UtilityJudge(nn.Module):
    def __init__(self,kind):
        super().__init__()
        self.kind=kind
        self.register_buffer("masks",atlas.tensor(BITS))
        self.register_buffer("ticket_payoffs",atlas.tensor(UTILITY))
        if kind=="scenarios":
            self.net=nn.Sequential(nn.Linear(9,64),nn.ReLU(),nn.Linear(64,32),nn.ReLU(),nn.Linear(32,8))
        else:
            self.net=nn.Sequential(nn.Linear(12,64),nn.ReLU(),nn.Linear(64,32),nn.ReLU())
            self.head=nn.Linear(32,1)

    def contributions(self,x):
        if self.kind=="scenarios":
            return self.net(x).softmax(1)[:,None,:]*self.ticket_payoffs[None,:,:]
        values=x[:,None,:].expand(-1,8,-1)
        z=self.net(torch.cat((values,self.masks.expand(len(x),-1,-1)),dim=-1))
        return z*self.head.weight

    def forward(self,x):
        return self.contributions(x).sum(2)+(0. if self.kind=="scenarios" else self.head.bias)


def one_training_panel(ctx,prices,seed):
    rng=np.random.default_rng(seed+7292)
    while True:
        idx=rng.integers(len(ctx),size=144)
        k=strikes(ctx[idx],rng)
        hit=(prices[idx]>k).astype(float)
        masks=1-np.exp(-(hit@BITS.T))
        yield atlas.tensor(np.column_stack((ctx[idx],k/6-1))),atlas.tensor(masks)


def trial(ctx,prices,test,k,seed,kind,steps):
    torch.manual_seed(seed)
    model=UtilityJudge(kind)
    opt=torch.optim.Adam(model.parameters(),lr=.002)
    panels=one_training_panel(ctx,prices,seed)
    inv=atlas.tensor(MOMENTS[1:])
    for _ in range(steps):
        x,y=next(panels)
        err=model(x)-y
        loss=err.square().mean()
        if kind=="paired":
            loss=loss+.08*(err@inv.T).square().mean()
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()
    cases=atlas.tensor(np.column_stack((test,k/6-1)))
    quotes=[]
    native=[]
    direct=[]
    with torch.no_grad():
        for x in cases.split(512):
            h=model.contributions(x)
            quotes.append(model(x).numpy())
            native.append(torch.einsum("ijk,j->ik",h,inv[-1]).numpy())
            if kind=="scenarios":
                direct.append(model.net(x).softmax(1)[:,-1].numpy())
    q=np.concatenate(quotes)
    p=q@MOMENTS[-1]
    h=np.concatenate(native)
    assert np.max(abs(h.sum(1)-p))<6e-6
    if direct:
        assert np.max(abs(np.concatenate(direct)-p))<3e-6
    return q,p,h


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--cache",type=Path,required=True)
    ap.add_argument("--output",type=Path,default=Path("risk_judge.json"))
    args=ap.parse_args()
    days,tick,_=observed(args.cache)
    train,prices,test,real=contexts(days,tick)
    torch.set_num_threads(1)
    testx=np.repeat(test,MENUS,axis=0)
    k=strikes(testx,np.random.default_rng(9310))
    hit=np.repeat(real,MENUS,axis=0)>k
    exact=hit.all(1).astype(float)
    realized=1-np.exp(-(hit.astype(float)@BITS.T))
    assert np.max(abs(realized@MOMENTS[-1]-exact))<1e-12
    idx=np.argsort(cdist(test,train),axis=1)[:,:32]
    hist=np.repeat(prices[idx],MENUS,axis=0)>k[:,None]
    analog=hist.all(axis=2).mean(axis=1)
    def daily(q):
        return ((np.clip(q,0,1)-exact)**2).reshape(-1,MENUS).mean(1)
    ref=daily(analog)
    rng=np.random.default_rng(73891)
    rows=[]
    for seed in atlas.SEEDS:
        for kind,steps in (("ordinary",1800),("paired",1800),("scenarios",1800),("ordinary",0)):
            q,p,h=trial(train,prices,testx,k,seed,kind,steps)
            b=daily(p)
            rows.append(dict(seed=seed,kind=kind,updates=steps,utility_rmse=float(np.mean((q-realized)**2)**.5),
                             brier=float(b.mean()),outside=float(np.mean((p< -1e-6)|(p>1+1e-6))),
                             negative_interaction=float(np.maximum(-h,0).sum(1).mean()),
                             gap_vs_analog=paired_blocks(b,ref,rng)))
    args.output.write_text(json.dumps(dict(test_days=len(test),event_rate=float(exact.mean()),
                                           joint_analog=float(ref.mean()),
                                           product_analog=float(daily(hist.mean(axis=1).prod(axis=1)).mean()),
                                           physical_inverse_tolerance=1e-12,rows=rows),indent=2)+"\n",
                           encoding="utf-8",newline="\n")


if __name__=="__main__":
    main()
