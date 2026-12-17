"""Held-out round-robin returns and the response chosen on practice games."""
import sys
from pathlib import Path
from collections import defaultdict
import numpy as np
from tour import D,R,CASES,MENU,TASKS,OPPONENTS,plans,scales
from book import table,grade

KEYS=tuple(range(201,253))
T=len(TASKS)
assert T==8


def read(work,n,i,number):
    with np.load(work/'tour'/str(n)/f'{i}_{number}.npz') as f:
        assert tuple(map(tuple,f['players']))==CASES
        assert tuple(f['tasks'])==TASKS and tuple(f['opponents'])==OPPONENTS
        assert np.array_equal(f['agenda'],plans(n))
        assert len(np.unique(f['seeds']))==number
        z=f['returns']
    assert z.shape==(D,R,T,number,4)
    rng=np.random.default_rng([1162,n,i])
    tie=rng.permutation(R)
    cut=number//2
    practice=z[:,:,:,:cut,0].mean(3)
    picked=tie[np.argmin(practice[:,tie],axis=1)]
    old=practice[np.arange(D)[:,None],picked,np.arange(T)]
    y=z[:,:,:,cut:]
    payout=y[...,0].mean(3)
    trial=payout.mean(1)
    op=payout[np.arange(D)[:,None],picked,np.arange(T)]
    win=(y[...,2]*np.tile([1,-1],T//2)[None,None,:,None]>0).mean(3)
    draw=(y[...,2]==0).mean(3)
    meta=dict(n=n,block=i,games=int(np.prod(z.shape[:-1])),placements=int(z[...,3].sum()),
              early=int((z[...,3]<n*n-4).sum()))
    return dict(teacher=trial,opponent=op,cost=trial-op,practice=old,
                selected=picked,payoff=payout,win=win,draw=draw),meta


def analyze(work,n,keys,number,out,tests):
    tables=[]
    for i in keys:
        result,stats=read(work,n,i,number)
        tables.append(result)
        out['volume'].append(stats)
    g={k:np.stack([d[k] for d in tables]) for k in tables[0]}
    scale=scales(n)
    take=lambda k:g[k]/scale
    for j,(time,label) in enumerate(CASES):
        row=dict(n=n,policy=label,until=time)
        avg={k:take(k)[:,j].mean(1) for k in ('teacher','opponent','cost','practice')}
        out['schools'].append(dict(**row,**{k:v.mean() for k,v in avg.items()},
            sd=avg['teacher'].std(ddof=1),sd_response=avg['opponent'].std(ddof=1)))
        for l,goal in enumerate(TASKS):
            b={k:g[k][:,j,l].mean() for k in ('teacher','opponent','cost','practice')}
            out['tasks'].append(dict(**row,goal=goal,**b,scale=scale[l],
                   oriented=g['win'][:,j,:,l].mean(),tied=g['draw'][:,j,:,l].mean()))
            for r,op in enumerate(OPPONENTS):
                v=g['payoff'][:,j,r,l]
                out['cells'].append(dict(**row,op=op,goal=goal,mean=v.mean(),sd=v.std(ddof=1),
                     selected=(g['selected'][:,j,l]==r).mean(),oriented=g['win'][:,j,r,l].mean(),
                     tied=g['draw'][:,j,r,l].mean()))
    def s(label,time='start',op='teacher',ix=tuple(range(T))):
        u=CASES.index((time,label))
        return take(op)[:,u][:,ix].mean(1)
    def add(tag,v,margin=0.):
        tests.append((f'n{n}_'+tag,v,'>',margin))
    both,one='joint','rotate'
    add('rotate',s(one)-s('opposed'),.10)
    add('small',s(one)-s('small'),.06)
    add('tactical',s(both)-s('tactical'),.035)
    add('raw',s(both)-s('raw'),.025)
    add('uniform',s(both)-s('uniform','all'),.20)
    add('positive',s(both))
    add('labels',s(both)-s(one))
    add('pair',s('opposed')-s('negated'))
    add('nonlinear',s('small')-s('ordinary'))
    for k,jobs in [('outside',(0,1,2,3,6,7)),('rebate',(6,7))]:
        add(k,s(one,ix=jobs)-s('opposed',ix=jobs))
    for m in (both,one):
        add('late_'+m,s(m)-s(m,'late'),.15)
        add('select_'+m,s(m,op='cost'),.065)
    add('middle',s(both)-s(both,'middle'),.04)
    def gap(q):
        return s(both,ix=(q,))-s(both,'late',ix=(q,))
    add('asymmetric',gap(1)-gap(0),.08)
    add('help',s(both,'middle',ix=(0,))-s(both,ix=(0,)))
    def resp(m):
        return s(m,op='opponent')
    add('response',resp(both)-resp('tactical'))
    add('respond',resp(one)-resp('small'),.04)
    add('robust',resp(both))


def main(work,pilot=False):
    out=defaultdict(list)
    tests=[]
    keys=(0,1) if pilot else KEYS
    for n in (8,12):
        analyze(work,n,keys,8 if pilot else 16,out,tests)
    assert len(tests)==42
    prefix='pilot_open_' if pilot else 'open_'
    grade(work,prefix+'tests',tests,keys)
    for k,v in out.items():
        table(work,prefix+k,v)


if __name__=='__main__':
    main(Path(sys.argv[1]),'pilot' in sys.argv)
