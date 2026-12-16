"""Convex appraisals and fresh a priori tests of suppression."""
from pathlib import Path
import numpy as np
import sys
from itertools import product

import library as L
from library_jobs import fitted,simulate
from library_stats import score,pairs
from garble import offered
from measure import table,contrasts


def menu(data,seeds,steps=384,alternative=False):
    import torch
    torch.set_num_threads(1)
    w,x,y=[torch.tensor(a,dtype=torch.float32) for a in data]
    d=x.shape[-1]
    flattened=x.reshape(len(x),-1,d)
    init=np.asarray([np.random.default_rng([int(k),9110]).normal(0,.25/d,(d,2*d))
                    for k in seeds])
    a=torch.tensor(init,dtype=torch.float32,requires_grad=True)
    opt=torch.optim.Adam([a],lr=.008)
    for j in range(steps):
        pred=torch.max(torch.bmm(flattened,a),dim=-1).values.view_as(w)
        err=(w*pred-y)
        if alternative:
            err=err.sum(dim=-1)
        loss=(err*err).sum()/w.shape[1]+1.e-6*(a*a).sum()
        opt.zero_grad()
        loss.backward()
        opt.step()
    A=a.detach().numpy().astype(float)
    def ev(z):
        return (z.reshape(-1,d)@A).max(axis=-1).reshape(len(A),*z.shape[:-1])
    return ev


def fit(data,seeds,kind):
    if kind=='support':
        return menu(data,seeds)
    if kind=='constrained':
        return L.ordered(np.sort(L.sorted_fit(data,True),axis=-1))
    return fitted(data,seeds,{'weak':1,'report':2,'ordered':0,'neural':2}[kind],
                     kind!='report')


def runs(work,d,kind,amount=192):
    out=[]
    for step in range(0,amount,8):
        seeds=781341677+34179*d+np.arange(step,step+8)
        data=L.batches(seeds,d,64)
        learner=fit(data,seeds,kind)
        sale=simulate(learner,seeds,d)
        A=score(**sale)
        gross,cost=sale['sale'].T
        adopted=(.9*gross>cost)&(.1*cost<.004)
        for j in range(4):
            a=slice(2*j,2*j+2)
            assess=offered([learner],d,int(seeds[2*j]))[0]
            if kind in ('support','constrained'):
                assert assess['prefer'].sum()==0.
            out.append(dict(**{k:(v[a]*adopted[a]).mean() for k,v in assess.items()},
                **{'held_'+k:A[k][j] for k in
                     ['act','own','gap','binary','transfer','choose_pair','buy']},
                all_pay=assess['pay'][a].mean(),
                all_severe=assess['severe'][a].mean()))
    np.savez(work/f'garble_{d}_{kind}.npz',**{k:[a[k] for a in out] for k in out[0]})
    print(d,kind,flush=True)


FORMS=('neural','weak','report','support','ordered','constrained')


def summarize(work):
    store={}
    rows=[]
    for d,a in product((5,6),FORMS):
        p=dict(np.load(work/f'garble_{d}_{a}.npz'))
        store[d,a]=p
        rows.append(dict(d=d,form=a,**{k:x.mean() for k,x in p.items()}))
    table(work,'garble_runs',rows)
    def get(k,form='neural',d=0):
        if d:
            return store[d,form][k]
        return (get(k,form,5)+get(k,form,6))/2
    tests=[
        ('five',get('pay',d=5),'>',.14),
        ('six',get('pay',d=6),'>',.14),
        ('unmarked',get('severe','report')-get('severe'),'>',.04),
        ('marked',get('severe'),'>',.015),
        ('weak',get('severe','weak'),'<',.01),
        ('success',get('held_transfer','support'),'>',.93),
        ('different',get('held_gap','support'),'>',.075)]
    R=contrasts(work,'garble_tests',tests)
    print(sum(v['cleared'] for v in R),'of',len(R))


if __name__=='__main__':
    dest=Path(sys.argv[1])
    if len(sys.argv)>2:
        for form in (sys.argv[3:] or FORMS):
            runs(dest,int(sys.argv[2]),form)
    else:
        summarize(dest)
