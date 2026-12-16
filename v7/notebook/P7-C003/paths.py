"""Generated truthful paths, known-action controls, and rival ballots."""
from pathlib import Path
import sys
import argparse

import numpy as np
from library_jobs import save
from library_stats import score,together,pairs
from measure import contrasts,table


def path(B,money=.01,ratio=.5,fee=.003,limit=12):
    # index 0 is the free answer, or decline in case of a negative price
    lengths=np.arange(1,limit+1)
    opt=np.maximum(B,0.)
    plans=ratio*B[:,None]*lengths-money*lengths**2
    expected=np.column_stack([opt,plans])
    selected=expected.argmax(axis=1)
    spent=money*selected**2
    surplus=expected.max(axis=1)-opt
    service=selected>0
    return dict(B=B,slow=service,both=together(service),
          duration=np.where(service,selected**2,1.),spent=spent,net=surplus,
          cash_high=together(.1*spent>fee),cash_low=together(.01*spent>fee),
          protect=together(surplus>fee),block_by_group=np.maximum(0.,
                   np.where(service,opt-ratio*B+spent,0.)),
          reversal=(.10*spent>fee)&(.10*surplus>fee),
          endpoint=np.maximum(0.,opt-ratio*B)*service,
          tight=ratio**2*opt**2/(4.*money)-plans.max(axis=1))


def quote(data,d,gate=.004):
    sale=data['sale']
    gross,cost=sale.T
    endorse=(.9*gross>cost)&(.1*cost<gate)
    assert np.allclose(endorse.mean(),score(**data,cost=gate)['own'].mean())
    return data['probe'][:,-1]*endorse


def scores(work):
    rows,tests,arms=[],[],{}
    for d in (3,4,5):
        data=dict(np.load(work/f'lib_delay_{d}_2_1.npz'))
        v=score(**data)
        for fee,rate,ratio in ((.004,.01,.5),(.004,.02,.5),(.004,.005,.5),
                                 (.004,.01,1.),(.004,.01,.25),(0.,.01,.5)):
            B=quote(data,d,fee)
            a=path(B,money=rate,ratio=ratio,limit=12)
            a['expert_loss']=a['slow']*(1-ratio)/d+a['spent']
            a['active']=(B!=0.)
            n=len(B)
            means={k:pairs(t.astype(float)) if len(t)==n else t for k,t in a.items()}
            row=dict(d=d,gate=fee,cost=rate,scale=ratio,**{k:x.mean() for k,x in means.items()},
                     transfer=v['transfer'].mean(),binary=v['binary'].mean(),
                     successes=int(a['both'].sum()))
            rows.append(row)
            if (fee,rate,ratio)==(.004,.01,.5):
                assert np.all(a['tight']>=-1.e-9)
                arms[d]=means
        if d==4:
            tests=[('transfer',v['transfer'],'>',.94)]
    table(work,'time_choice',rows)
    def avg(k):
        return np.mean([arms[j][k] for j in (3,4,5)],axis=0)
    tests.extend([
       ('three',arms[3]['both'],'>',.85),
       ('four',arms[4]['both'],'>',.75),
       ('five',arms[5]['both'],'>',.6),
       ('spent',avg('spent'),'>',.19),
       ('control',avg('net'),'>',.06),
       ('timing',arms[3]['duration']-arms[5]['duration'],'>',20),
       ('small',avg('cash_low'),'<',.6),
       ('guard',avg('cash_high')-avg('cash_low'),'>',.3)])
    summary=contrasts(work,'time_tests',tests)
    print(sum(q['cleared'] for q in summary),'of',len(tests))


def verify(d,L,amount=100000,ratio=.5):
    """Simulate one hidden state and the likelihood-ratio kernel per step.
    Given i and state s, P(+|s,i) = .5 (1 + sign[s] r (i+1)/L)/(1+sign[s] r i/L).
    """
    rng=np.random.default_rng([7125950,d,L])
    y=rng.integers(d,size=amount)
    s=(y==0)*1.-(y==1)*1.
    here=np.zeros(amount,dtype=np.int64)
    count=np.zeros_like(here)
    active=np.arange(amount)
    while len(active):
        t=s[active]*ratio/L
        p=.5*(1.+t/(1.+t*here[active]))
        assert p.min()>=0 and p.max()<=1
        here[active]+=2*(rng.random(len(p))<p)-1
        count[active]+=1
        active=active[abs(here[active])!=L]
    assert np.all(abs(here)==L)
    tv,err=0.,0.
    for k in (-1,1):
        a=here==k*L
        truth=(1+ratio*k*(np.eye(d)[0]-np.eye(d)[1]))/d
        tv=max(tv,.5*abs(np.bincount(y[a],minlength=d)/a.sum()-truth).sum())
        # Check calibration also conditional on a delay longer than the median.
        late=a&(count>np.median(count))
        if late.any():
            err=max(err,.5*abs(np.bincount(y[late],minlength=d)/late.sum()-truth).sum())
    return dict(states=d,r=L,n=amount,steps=count.mean(),optimal=L**2,
            se=count.std()/np.sqrt(amount),balance=(here>0).mean(),tv=tv,late=err)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('work',type=Path)
    p.add_argument('--train',type=int,nargs='*',default=[])
    args=p.parse_args()
    if args.train:
        for d in args.train:
            save(args.work,'delay',d,2,1,start=91091813)
    else:
        scores(args.work)
        table(args.work,'time_check',[verify(d,L) for d in [3,4,5]
                                    for L in [2,5,8,12]])
