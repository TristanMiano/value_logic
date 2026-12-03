"""Lawful curved price paths, local coordinates and the price of a revoked pilot."""

import argparse
from pathlib import Path

from successor_critic import Direct, Local, SEEDS, Docket
from successor_trades import DISABLED

import numpy as np
import torch


def restored(cls, path, target, seed):
    m=cls()
    m.load_state_dict(torch.load(path/f"critic-{cls.__name__}-{target}-{seed}.pt",
                                 map_location="cpu",weights_only=True))
    return m.eval()


@torch.no_grad()
def coordinates(model,x):
    W=model.first[0].weight.numpy().astype(float)
    b=model.first[0].bias.numpy().astype(float)
    h=model.first(torch.as_tensor(x).flatten(1)).numpy()
    forms=x.reshape(len(x),-1)
    errors=[]
    ranks=[]
    for a,v in zip(h,forms):
        use=a>0
        y,_,rank,_=np.linalg.lstsq(W[use],a[use]-b[use],rcond=None)
        ranks.append(rank)
        if rank==len(v):
            errors.append(np.max(np.abs(y-v)))
    return (float(np.mean(np.array(ranks)==forms.shape[1])),
        float(np.quantile(errors,.99)) if errors else float("nan"),min(ranks))


@torch.no_grad()
def local_backup(model,data):
    estimates=model.values(torch.as_tensor(data.files)).numpy()
    true=data.surplus.copy()
    best=true.argmax(axis=1)
    amount=true.max(axis=1)
    idx=np.arange(len(true))
    estimates[idx,best]=-np.inf
    true[idx,best]=-np.inf
    surv=(amount>0)&(true.max(axis=1)>0)
    chosen=estimates.argmax(axis=1)
    got=np.where(estimates.max(axis=1)>0,true[idx,chosen],0)
    lost=(true.max(axis=1)-got)[surv]
    return len(lost),float(np.mean(lost<1e-8)),float(lost.mean())


@torch.no_grad()
def dilution(bench,model,test,n=768):
    score=bench.information(test.files[:,:,:3])
    cases,jobs=np.where((score>.65)&(score<1.1))
    take=np.random.default_rng(202).choice(len(cases),size=n,replace=False)
    cases,jobs=cases[take],jobs[take]
    x=test.files[cases].copy()
    seq=np.arange(n)
    odds=x[seq,jobs,:3].copy()
    mean=odds.mean(axis=1,keepdims=True)
    x[:,:,3]=DISABLED
    alpha=np.linspace(.35,1,27)
    gain=score[cases,jobs]
    fixed=[]
    compensated=[]
    branch=[]
    for r in alpha:
        x[seq,jobs,:3]=mean+r*(odds-mean)
        x[seq,jobs,3]=0
        t=torch.as_tensor(x.copy())
        fixed.append(model(t).numpy())
        if isinstance(model,Local):
            branch.append(model.price(t[seq,jobs,:3]).flatten().numpy())
        x[seq,jobs,3]=r*r*gain-.06
        assert np.all(x[seq,jobs,3]>0)
        compensated.append(model(torch.as_tensor(x.copy())).numpy())
    fixed=np.array(fixed); comp=np.array(compensated)
    truth=alpha[:,None]**2*gain[None,:]
    prices=np.array(branch) if branch else fixed
    return (float(abs(prices-truth).mean()),float(abs(comp-.06).mean()),
            float(np.ptp(comp,axis=0).mean()),float(np.mean(np.diff(prices,axis=0)>=-1e-5)))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("weights",type=Path)
    args=parser.parse_args()
    torch.set_num_threads(1)
    bench=Docket()
    held=bench.sample(24_576,811,held=True,settle=False)
    for target in ("expected","actual"):
        for seed in SEEDS:
            for cls in (Direct,Local):
                m=restored(cls,args.weights,target,seed)
                print("file",target,seed,cls.__name__,"free price MAE, matched-surplus MAE and range,"
                      " monotone fraction",np.round(dilution(bench,m,held),5).tolist())
                if cls is Direct:
                    print("full first-layer rank fraction, 99%-ile decoding error, least rank",
                          coordinates(m,held.files[:1536]))
                else:
                    print("native backup: cases, optimal, regret",local_backup(m,held))


if __name__=="__main__":
    main()
