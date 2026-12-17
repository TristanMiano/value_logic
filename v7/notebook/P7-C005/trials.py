"""Prospective screening with no labels for the screen. One fit sells and another serves."""
from pathlib import Path
import sys
import numpy as np
import torch
from tutors import NAMES,WIDTHS
from audit_net import (N,DEV,ANCHOR,START,C,user_data,path,diff,ridge,compare,
                       moments,cka,save)
from scarce import restore

ALLOWED=tuple(i for i,x in enumerate(NAMES) if x not in ('dual','joint','shuffled'))
assert len(ALLOWED)==30


def run(work,n,i,w):
    folder=path(work,n,i)
    dest=folder/f'trials{w}.npz'
    if dest.exists():
        return
    p=user_data(work,n,i)
    t=p['t']
    a=slice(ANCHOR,START)
    records=[]
    for role in ('a','b'):
        _,h=restore(work,n,i,w,role)(p['features'])
        z=diff(h)
        pred=ridge(z[:,:N],t[:N],z[:,DEV:START])
        sale=.5*pred[:,:N].sign()*t[DEV:ANCHOR]
        records.append((moments(h[:,a,0]),moments(z[:,a]),pred[:,N:],sale))
    (aa,ab,ac,asale),(ba,bb,bc,bsale)=records
    score=torch.stack([cka(aa,ba),cka(ab,bb),compare(ac,bc).mean((1,2))],1)
    results=dict(screen=score)
    combined=torch.stack((asale,bsale),1)
    for j in [16,80,256]:
        results[f'paid{j}']=combined[:,:,:j].mean(2)
    with np.load(folder/f'profile{w}_b.npz') as m:
        full=m['2048_usual_trial'][2]
        assert np.max(np.abs(results['paid256'].cpu().numpy()-full))<.001
    save(dest,results)
    print(n,i,w,flush=True)


def decide(work,n,i,w):
    d=path(work,n,i)
    rng=np.random.default_rng([5421,n,i,w])
    with np.load(d/f'trials{w}.npz') as p:
        score=p['screen'].mean(1)
        all_ids=rng.permutation(ALLOWED)
        best=all_ids[np.argsort(-score[all_ids],kind='stable')[:6]]
        random=rng.permutation(all_ids)[:6]
        full=p['paid256'][:,0]
        jobs=np.arange(full.shape[1])
        priority=np.argsort(rng.random((C,len(jobs))),axis=0)
        def choose(listed,gain):
            good=np.zeros(C,bool)
            good[listed]=True
            y=np.where(good[:,None],gain,-np.inf)
            picked=np.argmax(y[priority,jobs],axis=0)
            return priority[picked,jobs]
        def trials(candidates,k):
            return choose(candidates,p[f'paid{k}'][:,0])
        selected=dict(stable=trials(best,80),broad=trials(all_ids,16),
            random=trials(random,80),stable_all=trials(best,256),broad_all=trials(all_ids,256),
            random_all=trials(random,256),stable_only=np.full(len(jobs),best[0]),
            alternating=np.full(len(jobs),NAMES.index('one_of_two')),
            rotating=np.full(len(jobs),NAMES.index('one_of_many')),
            count=np.full(len(jobs),NAMES.index('count')))
    with np.load(d/f'profile{w}_b.npz') as p:
        g=p['2048_usual_task'][2]
        f=p['2048_further_task'][2]
        a=p['2048_usual_by_goal'][2]
        selected['perfect_a']=choose(all_ids,g[:,0])
        selected['perfect_b']=choose(all_ids,g[:,1])
        stats={name:dict(id=z,sale=g[z,0,jobs],replay=g[z,1,jobs],
                         match=a[z,jobs],further=f[z,1,jobs]) for name,z in selected.items()}
    return score,best,stats


if __name__=='__main__':
    work=Path(sys.argv[1])
    for x in map(int,sys.argv[2:]):
        for width in WIDTHS:
            run(work,8 if x<1000 else 12,x%1000,width)
