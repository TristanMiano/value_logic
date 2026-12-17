"""Public goal assignment comparisons and per-block records."""
import sys
from collections import defaultdict
from pathlib import Path
import numpy as np
from announce import PRIORS,SKILLS,DELAYS,STRATEGIES
from lottery import MAPS
from book import grade,table

KEYS=tuple(range(101,153))
SOURCES=('structured','history')


def load(work,n,i,size):
    with np.load(work/'draws'/str(n)/f'{i}_{size}_7.npz') as z:
        assert tuple(z['priors'])==PRIORS and tuple(z['skills'])==SKILLS
        assert tuple(z['delays'])==DELAYS and tuple(z['names'])==STRATEGIES
        a=z['study']
        d=z['credits']
        j=z['arbit']
        c=z['mapped']
        v=z['program']
        w=z['blind']
        stats=z['meta']
    assert len(a)==len(v)==len(w)==len(c)==len(j)==size
    assert (stats[2]>=stats[3]>=stats[4])
    effects=np.diff(a,axis=2)*(-1.)**np.arange(1,a.shape[2])[None,None,:,None]
    assert effects.min()>=-1.e-9
    results=np.stack((v,w))
    best=np.stack((a[:,-1,DELAYS,-1],j[:,DELAYS]))
    raw=results.mean(1)
    base=raw[:,:,0]
    scale=best.mean(1)-base
    value=(raw-base[...,None])/scale.clip(1.e-6)[...,None]
    value[scale<1.e-6]=0.
    a4=j[:,4]-j[:,0]
    middle=effects[:,1]-np.maximum(effects[:,0],effects[:,2])
    large=.005
    return dict(meta=stats,scale=scale,normalized=value,raw=raw,
          structured=a.mean(0),history=j.mean(0),finite=c.mean(0),
          sign=(a4>=.01).mean(),back=(a4<=-.01).mean(),middle=(middle>large).mean(0),
          flat=(effects<1.e-9).mean(0),q0=d.mean(0),effects=effects.mean(0),
          ahead=(c[:,4]>c[:,0]+.009999999).mean(0),
          drift=abs(c-j[:,:7,None]).mean(0))


def analyze(work,n,keys,size,out,tests):
    pieces=[load(work,n,i,size) for i in keys]
    g={k:np.stack([z[k] for z in pieces]) for k in pieces[0]}
    for i,p in zip(keys,pieces):
        a,b,c,d,e=p['meta']
        out['volume'].append(dict(n=n,block=i,roots=size,nodes=a,scores=b,histories=c,
                 boards=d,margins=e,min_scale=p['scale'].min(),zero=(p['scale']<1.e-6).sum()))
    for k,label in enumerate(PRIORS):
        for q,skill in enumerate(SKILLS):
            for h in range(g['effects'].shape[2]):
                e=g['effects'][:,q,h,k]
                out['timing'].append(dict(n=n,prior=label,q=skill,turn=h,
                    value=g['structured'][:,q,h,k].mean(),gap=e.mean(),sd=e.std(ddof=1),
                    flat=g['flat'][:,q,h,k].mean(),derivative=g['q0'][:,h,k].mean(),
                    middle=g['middle'][:,h,k].mean()))
    for i,label in enumerate(MAPS):
        for t in range(7):
            out['ties'].append(dict(n=n,prior=label,turn=t,value=g['finite'][:,t,i].mean(),
                unlimited=g['history'][:,t].mean(),mean_abs=g['drift'][:,t,i].mean(),
                gain4=g['ahead'][:,i].mean(),unlimited_gain4=g['sign'].mean(),
                unlimited_harm4=g['back'].mean()))
    for i,source in enumerate(SOURCES):
        for t,h in enumerate(DELAYS):
            num=g['normalized'][:,i,t]
            r=g['raw'][:,i,t]
            for j,teacher in enumerate(STRATEGIES):
                out['control'].append(dict(n=n,prior=source,delay=h,rule=teacher,
                    gain=num[:,j].mean(),sd=num[:,j].std(ddof=1),value=r[:,j].mean(),
                    uniform=r[:,0].mean(),available=g['scale'][:,i,t].mean()))
    def add(tag,v,cut=0.):
        tests.append((f'n{n}_'+tag,v,'>',cut))
    j=g['history']
    add('wait',j[:,4]-j[:,0],.03)
    add('ahead',g['sign'],.30)
    for i,key in enumerate(MAPS):
        add('change_'+key,g['finite'][:,4,i]-g['finite'][:,0,i])
    y=g['structured'][:,-1,:,-1]
    add('early',y[:,0]-y[:,4])
    add('compare',g['finite'][:,4,2]-g['finite'][:,0,2]-y[:,4]+y[:,0])
    add('reply',y[:,2]-y[:,1],.005)
    add('middle',g['middle'][:,:6,-1].mean(1),.25)
    for i,source in enumerate(SOURCES):
        def s(tag,d=1):
            return g['normalized'][:,i,DELAYS.index(d),STRATEGIES.index(tag)]
        add(source+'_early',s('prior'),.70)
        add(source+'_late',s('prior',6),.60)
        add(source+'_delay',s('prior',6)-s('instant',6),.06)
        add(source+'_victory',s('prior',4)-s('victory',4),.20)
        add(source+'_learn',s('count'),.48 if not i else .75)
        add(source+'_compact',s('count')-s('compact'))
        if i:
            add('count',s('count_exact')-s('derivative'),.05)
            add('structural',s('count_exact'),.90)
            add('future',s('count_exact',4)-s('derivative',4),.06)
        else:
            add('derivative',s('derivative')-s('count_exact'),.035)
            add('future_spread',s('derivative',4)-s('count_exact',4))


def main(work,pilot):
    out=defaultdict(list)
    tests=[]
    size=128 if pilot else 512
    keys=tuple(range(4)) if pilot else KEYS
    prefix='pilot_d_' if pilot else 'draw_'
    for n in (8,12):
        analyze(work,n,keys,size,out,tests)
    assert len(tests)==52
    for k,v in out.items():
        table(work,prefix+k,v)
    grade(work,prefix+'tests',tests,keys)


if __name__=='__main__':
    main(Path(sys.argv[1]),'pilot' in sys.argv)
