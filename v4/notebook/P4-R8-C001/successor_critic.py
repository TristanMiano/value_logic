"""Infer a value of verifying a predecessor from an institution's total receipts."""

import argparse
from pathlib import Path

from successor_trades import DISABLED, Docket

import numpy as np
import torch
from torch import nn


SEEDS = (431, 1733, 5119)


class Direct(nn.Module):
    def __init__(self):
        super().__init__()
        self.first=nn.Sequential(nn.Linear(12,64),nn.ReLU())
        self.second=nn.Sequential(nn.Linear(64,32),nn.ReLU())
        self.head=nn.Linear(32,1)

    def levels(self,x):
        a=self.first(x.flatten(1))
        return a,self.second(a)

    def forward(self,x):
        return self.head(self.levels(x)[1]).flatten()

    def resume(self,h,stage):
        return self.head(self.second(h) if stage==0 else h).flatten()


class Local(nn.Module):
    def __init__(self):
        super().__init__()
        self.price=nn.Sequential(nn.Linear(3,32),nn.ReLU(),nn.Linear(32,32),nn.ReLU(),nn.Linear(32,1))
        nn.init.constant_(self.price[-1].bias,.35)

    def values(self,x):
        return self.price(x[:,:,:3]).squeeze(-1)-x[:,:,3]

    def forward(self,x):
        return torch.clamp(self.values(x).max(dim=1).values,min=0.)


def train(cls,files,labels,seed,steps=4000):
    torch.manual_seed(seed)
    model=cls()
    opt=torch.optim.Adam(model.parameters(),lr=.002)
    rng=torch.Generator().manual_seed(seed+71)
    x=torch.as_tensor(files)
    y=torch.as_tensor(labels)
    for step in range(steps):
        idx=torch.randint(len(y),(512,),generator=rng)
        pred=model(x[idx])
        loss=torch.mean((pred-y[idx])**2)
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()
        if step in (2499,3499):
            for group in opt.param_groups:
                group["lr"]*=.4
    return model.eval()


def policy(model,trades):
    x=torch.tensor(trades.files,requires_grad=True)
    y=model(x)
    fee=-torch.autograd.grad(y.sum(),x)[0][:,:,3].numpy()
    act=np.where(fee.max(axis=1)>.5,fee.argmax(axis=1),3)
    actual=np.column_stack([trades.surplus,np.zeros(len(x))])
    best=actual.max(axis=1)
    got=actual[np.arange(len(x)),act]
    return (float(np.mean(np.abs(y.detach().numpy()-best))),
            float(np.mean(abs(best-got)<1e-9)),float(np.mean(best-got)))


@torch.no_grad()
def native_groups(model, base, donor):
    x=torch.as_tensor(base.files)
    y=torch.as_tensor(donor.files)
    old=model.levels(x)
    effects=[[],[]]
    for j in range(3):
        mix=x.clone(); mix[:,j]=y[:,j]
        for stage,new in enumerate(model.levels(mix)):
            effects[stage].append((new-old[stage]).square().mean(dim=0).numpy())
    return [np.argmax(a,axis=0) for a in effects]


@torch.no_grad()
def splice(model,cal,cal_donor,base,donor,seed):
    x=torch.as_tensor(base.files); y=torch.as_tensor(donor.files)
    levels=model.levels(x); offered=model.levels(y)
    native=native_groups(model,cal,cal_donor)
    shuffled=[np.random.default_rng(seed+stage).permutation(g) for stage,g in enumerate(native)]
    names=("base","donor","random first","native first","random last","native last","lawful")
    err={key:[] for key in names}
    same_value=[]; backup=[]
    for j in range(3):
        mix=x.clone(); mix[:,j]=y[:,j]
        truth=base.surplus.copy(); truth[:,j]=donor.surplus[:,j]
        best=np.maximum(truth.max(axis=1),0)
        alternatives=base.surplus.copy(); alternatives[:,j]=-np.inf
        backup.append((base.surplus[:,j]>0)&(base.surplus.argmax(axis=1)==j)
                      &(alternatives.max(axis=1)>0)&(truth.argmax(axis=1)!=j))
        changed=(np.max(np.abs(base.files[:,j,:3]-donor.files[:,j,:3]),axis=1)>.3)
        near=np.abs(base.surplus[:,j]-donor.surplus[:,j])<.025
        active=(np.maximum(base.surplus[:,j],donor.surplus[:,j])>=np.maximum(alternatives.max(axis=1),0)-.025)
        same_value.append(changed & near & active)
        lawful=model(mix).numpy()
        pred={"base":model(x).numpy(),"donor":model(y).numpy(),"lawful":lawful}
        for stage,tag in enumerate(("first","last")):
            for labels,typ in ((native,"native"),(shuffled,"random")):
                mask=labels[stage]==j
                h=levels[stage].clone();h[:,mask]=offered[stage][:,mask]
                pred[typ+" "+tag]=model.resume(h,stage).numpy()
        for key in names:
            err[key].append(np.column_stack([abs(pred[key]-lawful),abs(pred[key]-best)]))
    for event,mask in (("all",np.ones(len(x)*3,dtype=bool)),
                       ("backup",np.concatenate(backup)),("same cash",np.concatenate(same_value))):
        assert mask.sum()>0
        rows={k:np.concatenate(v)[mask].mean(axis=0).round(5).tolist() for k,v in err.items()}
        print("interchange",event,int(mask.sum()),"MAE against lawful network and actual hybrid",rows)
    print("native group widths", [np.bincount(g,minlength=3).tolist() for g in native])


@torch.no_grad()
def backup_policy(model,cal,test):
    def hidden(s):
        x=torch.as_tensor(s.files)
        return model.levels(x)[1].numpy()
    def isolated(s):
        raw=torch.as_tensor(s.files)
        vals=[]
        for j in range(3):
            x=raw.clone(); x[:,:,3]=DISABLED; x[:,j,3]=0
            vals.append(model(x).numpy())
        return np.stack(vals,axis=1)
    h=hidden(cal); scale=h.std(axis=0).clip(.0001); center=h.mean(axis=0)
    a=np.column_stack([np.ones(len(h)),(h-center)/scale])
    target=isolated(cal)
    theta=np.linalg.solve(a.T@a+np.eye(a.shape[1])*.01,a.T@target)
    read=np.column_stack([np.ones(len(test.files)),(hidden(test)-center)/scale])@theta
    true=test.surplus.copy()
    best=true.argmax(axis=1)
    amount=true.max(axis=1)
    true[np.arange(len(true)),best]=-np.inf
    keep=(amount>0)&(true.max(axis=1)>0)
    cand={"hidden":read,"three lawful quotes":isolated(test),
          "mean prices only":np.broadcast_to(target.mean(axis=0),(len(test.files),3))}
    out={}
    for key,z in cand.items():
        surplus=z-test.files[:,:,3]
        surplus[np.arange(len(true)),best]=-np.inf
        act=surplus.argmax(axis=1)
        earned=np.where(surplus.max(axis=1)>0,true[np.arange(len(true)),act],0)
        diff=true.max(axis=1)[keep]-earned[keep]
        out[key]=(round(float(np.mean(diff<1e-8)),5),round(float(diff.mean()),5))
    return int(keep.sum()),out


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--cache",type=Path,help="optional local weight directory")
    args=ap.parse_args()
    torch.set_num_threads(1)
    bench=Docket()
    training=bench.sample(200_000,773)
    cal=bench.sample(8192,808,settle=False)
    cal_donor=bench.sample(8192,810,settle=False)
    held=bench.sample(24_576,811,held=True,settle=False)
    donor=bench.sample(24_576,812,held=True,settle=False)
    print("expected/actual training cash",training.expected.mean(),training.actual.mean(),flush=True)
    for target in ("expected","actual"):
        for seed in SEEDS:
            for cls in (Direct,Local):
                model=train(cls,training.files,getattr(training,target),seed)
                if args.cache:
                    args.cache.mkdir(parents=True,exist_ok=True)
                    torch.save(model.state_dict(),args.cache/f"critic-{cls.__name__}-{target}-{seed}.pt")
                perf=policy(model,held)
                print("test",target,seed,cls.__name__,"cash MAE, best action from fee, regret",
                      np.round(perf,5).tolist(),flush=True)
                if cls is Direct:
                    splice(model,cal,cal_donor,held,donor,seed)
                    print("withdraw prior winner",backup_policy(model,cal,held),flush=True)


if __name__=="__main__":
    main()
