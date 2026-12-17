"""All-legal response and advice experiments. The unit is one network and position block."""
from pathlib import Path
import sys
import numpy as np
from players import LABELS
from oversight import STATS,PSTAT,PAIRS
from forest import GOALS,FRESH
from book import table,grade

KEYS=tuple(range(101,153))
SCOPE=('old','fresh','all')
MASKS=(~FRESH,FRESH,np.ones(len(GOALS),bool))


def score(work,n,i,size=512,depth=7):
    dest=work/'override'/str(n)/f'{i}_{size}_{depth}.npz'
    with np.load(dest) as f:
        assert tuple(f['players'])==LABELS and tuple(f['goals'])==GOALS
        assert tuple(map(tuple,f['pairs']))==PAIRS
        v,r,u,t=f['truth'].transpose(1,0,2)
        a=f['results']
        b=f['pair']
        meta=f['meta']
    summary=dict(n=n,block=i,roots=meta[0],nodes=meta[1],scores=meta[2],leaves=meta[3],
                 min_scale=(v-r).mean(0).min(),min_uniform_scale=(t-u).mean(0).min(),
                 zero_scale=int(((v-r).mean(0)<1.e-6).sum()),zero_uniform=int(((t-u).mean(0)<1.e-6).sum()))
    def fraction(x,base=r,cap=v):
        den=(cap-base).mean(0)
        return np.where(den<1.e-6,0.,(x-base[:,None]).mean(0)/den.clip(1.e-6))
    plain={key:(fraction(a[:,:,l],u,t) if l==2 else fraction(a[:,:,l]))
           for l,key in enumerate(STATS)}
    plain.update(loss=(a[:,:,0]<v[:,None]).mean(0),
                 loss_first=(a[:,:,4]<v[:,None]).mean(0),
                 exposed=(a[:,:,0]<a[:,:,1]).mean(0),
                 help_root=(a[:,:,6]>a[:,:,0]).mean(0),harm_root=(a[:,:,6]<a[:,:,0]).mean(0))
    raw=dict(V=v.mean(0),R=r.mean(0),U=u.mean(0),best_uniform=t.mean(0))
    raw_table={name:a[:,:,j].mean(0) for j,name in enumerate(STATS)}
    base=a[:,[LABELS.index(x) for x,y in PAIRS],0]
    compare={key:(fraction(b[:,:,l]) if l<3 else b[:,:,l].mean(0)) for l,key in enumerate(PSTAT)}
    compare.update(default=fraction(base),help=(b[:,:,1]>base).mean(0),
                   harm=(b[:,:,1]<base).mean(0),real_help=(b[:,:,2]>base).mean(0),
                   pair_help=(b[:,:,0]>base).mean(0))
    return summary,plain,compare,raw,raw_table


def estimates(work,n,keys,out,tests):
    import collections
    g=[score(work,n,i) for i in keys]
    out['roots'].extend(row[0] for row in g)
    def collect(j):
        return {k:np.stack([a[j][k] for a in g]) for k in g[0][j]}
    main,fix,raw,amount=(collect(j) for j in (1,2,3,4))
    for names,menu,tag in [(LABELS,main,'strategy'),(PAIRS,fix,'advice')]:
        for u,name in enumerate(names):
            note=dict(n=n,player=name) if tag=='strategy' else dict(n=n,player=name[0],adviser=name[1])
            for key,mask in zip(SCOPE,MASKS):
                avg={k:h[:,u,mask].mean(1) for k,h in menu.items()}
                subject='guarantee' if tag=='strategy' else 'pair'
                out[tag].append(dict(**note,scope=key,**{k:v.mean() for k,v in avg.items()},
                                     sd=avg[subject].std(ddof=1)))
            for j,job in enumerate(GOALS):
                scores={k:z[:,u,j].mean() for k,z in menu.items()}
                if tag=='strategy':
                    scores.update({k:h[:,j].mean() for k,h in raw.items()})
                    scores.update({'raw_'+k:v[:,u,j].mean() for k,v in amount.items()})
                out[tag+'_goal'].append(dict(**note,job=job,**scores))
    def diff(tag,x,cut):
        tests.append((f'n{n}_'+tag,x,'>',cut))
    def p(label,kind='guarantee',mask=MASKS[2]):
        return main[kind][:,LABELS.index(label),mask].mean(-1)
    def h(label,kind='pair',client='joint'):
        return fix[kind][:,PAIRS.index((client,label))].mean(-1)
    j,twin,d='joint','joint_b','one_of_two'
    diff('tactical',p(j)-p('compact'),.02)
    diff('win',p(d)-p('win'),.04)
    diff('reverse',p(d)-p('negated'),.02)
    diff('new',p(j,mask=FRESH)-p('compact',mask=FRESH),0.)
    diff('uniform',p(j,'uniform')-p(d,'uniform'),.03)
    diff('count',p(d)-p('count'),.04)
    diff('exploit',p(j,'respect')-p(j),.02)
    diff('later',p(j,'first')-p(j),.3)
    diff('right',p(j,'single')-p(j),.35)
    diff('twin',h(twin)-p(j),.12)
    diff('aware',h(twin,'real')-h(twin,'exact'),.025)
    diff('hold',h(twin)-h(twin,'real'),.015)
    diff('use',h(twin,'exact')-p(j),.03)
    diff('harm',h(twin,'harm'),.005)
    diff('harm_pair',h(d+'_b','harm',d),.005)
    premium=h('random')-h(twin)
    diff('random',premium,.015)
    diff('simple',h(twin,'exact')-h('random','exact'),.01)
    diff('matched',h(twin)-h('shadow'),0.)
    diff('forced',h('exclude')-h('random'),.035)
    diff('runner',h('runner')-h('exclude'),.015)
    diff('backup',h('runner')-h(twin),.08)
    diff('interaction',premium-h('random',client=d)+h(d+'_b',client=d),.01)


def main(work):
    from collections import defaultdict
    tests=[]
    out=defaultdict(list)
    for n in (8,12):
        estimates(work,n,KEYS,out,tests)
    assert len(tests)==44
    grade(work,'live_tests',tests,KEYS)
    for key,v in out.items():
        table(work,'live_'+key,v)


if __name__=='__main__':
    main(Path(sys.argv[1]))
