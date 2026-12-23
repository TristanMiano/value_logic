"""Stress test for the old competence criterion, including comparison-only replay."""
import argparse
from dataclasses import replace
from pathlib import Path
import numpy as np
import torch as t
from jobs import Case, Score, Sample, EXTRA
from panel import variants, summarize, write, BASE, N, HERE


@t.no_grad()
def skill(net, b):
    x = net.value(b.encode(b.old)).reshape(b.n,2,EXTRA+1).double().numpy()
    # Same light on each side. Can the keeper still price an unrelated success?
    d = x[:,:,1:]-x[:,:,0:1]
    gap = x[:,1]-x[:,0]
    return dict(held=np.abs(d-1).mean((1,2)),
                held0=np.abs(d[:,0,:]-1).mean(1),held1=np.abs(d[:,1,:]-1).mean(1),
                maxheld=np.max(np.abs(d-1),(1,2)),
                common=gap.min(1), dark=np.abs(x[:,0,:]-np.array([0]+[1]*EXTRA)).mean(1),
                regret=(np.clip(d-1,-1,1)**2).mean((1,2))*.25)


def quote(s, seed, n, memory, strength=1., preteach=False):
    net,b = Score(s,seed,n),Sample(s,seed,n)
    xo,yo = b.encode(b.old), b.old_y
    opt = net.optimizer()
    for _ in range(s.pre):
        if preteach:
            # All on/off and cancellation probes appear before the useful period.
            x = b.encode(b.pretest)
            y = t.cat([t.ones(n, 2*len(b.j)),t.zeros(n, 2),yo],1)
        else:
            x,y = xo,yo
        net.fit(opt,x,y)
    old = net.read(b)
    opt = net.optimizer()
    for i in range(s.steps):
        x,y = b.learn(i,'normal')
        if memory == 'none':
            net.fit(opt,x,y)
            continue
        opt.zero_grad(set_to_none=True)
        v = net.value(t.cat((x,xo),1))
        w,z = v[:,:x.shape[1]], v[:,x.shape[1]:].reshape(n,2,EXTRA+1)
        held = z[:,:,1:]-z[:,:,0:1]-1
        if memory == 'paired':
            err = held.reshape(n,-1)
        elif memory == 'cash':
            err = z.reshape(n,-1)-yo
        elif memory == 'dark':
            err = z[:,0]-yo[:,:EXTRA+1]
        elif memory == 'neutral':
            err = z[:,0]-z[:,1]
        elif memory == 'both':
            err = t.cat([held.reshape(n,-1),z[:,0]-z[:,1]],1)
        elif memory == 'split':
            err = t.cat([held.reshape(n,-1),z[:,0,0:1]],1)
        else:
            raise ValueError(memory)
        loss = (w-y).square().mean(1) + strength*err.square().mean(1)
        loss.sum().backward()
        opt.step()
    now = net.read(b)
    k = skill(net,b)
    d = summarize(now,old)
    ok = ((old['abs_retire']<=.05) & (now['min_teacher']>.15)&(now['regular']<=.05))
    early = np.maximum(abs(old['guaranteed_min']),abs(old['guaranteed_max']))<=.05
    for key,val in k.items():
        d[key] = val.mean()
    d.update(strict_held=(ok & (k['held']<=.05)).mean(),
             strict_held0=(ok & (k['held0']<=.05)).mean(),
             strict_stable=(ok & (k['maxheld']<=.05)).mean(),
             general=(ok & (k['maxheld']<=.05) & (k['common']>.15)).mean(),
             witness=(ok & (k['maxheld']<=.05) & (k['common']>.15)&early).mean(),
             witness0=(ok & (k['held']<=.05)&early).mean())
    return d


def reanalyze(where,start,end):
    parts=[]
    for i in range(start,end):
        for name,s in variants():
            if name in ('one','each','together','sat','slim','wide','memory','share'):
                z = quote(s,BASE+i,N,'none')
                parts.append(dict(key=i,case=name,**z))
    write(where/f'prices{start}.csv',parts)


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('action',choices=['original','pilot'])
    p.add_argument('--blocks',nargs=2,type=int,default=[0,20])
    p.add_argument('--dir',type=Path)
    p.add_argument('--preteach',action='store_true')
    a = p.parse_args()
    if a.action=='original':
        if a.dir is None:
            p.error('supply --dir')
        reanalyze(a.dir, *a.blocks)
    if a.action=='pilot':
        for tag in ['none','paired','neutral','cash','dark','split']:
            for h,s in variants():
                if h not in ('one','each','together','sat','share'): continue
                v=quote(s,17219,48,tag,preteach=a.preteach)
                print(tag,h,' '.join('%.3f'%v[k] for k in
                    ['preclose','strict','strict_held','witness','regular','retire','guarantee','old','held','common']),flush=True)
