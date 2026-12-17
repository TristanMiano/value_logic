"""Selection by local tests or by complete play. Independent school blocks."""
import sys
from pathlib import Path
from collections import defaultdict
import numpy as np
from depart import D,R,T,TASKS,LABELS,OPPONENTS,scale
from book import grade,table

KEYS=tuple(range(101,197))


def load(work,n,i,out):
    with np.load(work/'depart'/str(n)/f'{i}_8.npz') as f:
        assert tuple(f['labels'])==LABELS and tuple(f['tasks'])==TASKS
        assert tuple(f['opponents'])==OPPONENTS
        assert len(np.unique(f['starts']))==8
        a=f['whole']
        b=f['final']
        r,s,t=f['traces'].sum(0)
        assert a.shape==(D,R,T,8) and b.shape==(D,T)
        out['inputs'].append(dict(size=n,index=i,games=a.size,overlap=int(r),
                                  repeat=int(s),leaves=int(t)))
    return a,b


def score(work,n,out,tests):
    raw,local=[np.stack(v) for v in zip(*(load(work,n,i,out) for i in KEYS))]
    scaled=raw/scale(n)[None,None,None,:,None]
    y=scaled.mean(-1)
    last=scaled[...,4:].mean((2,4))
    a=y.mean(2)
    costs=scale(n)
    tie=np.stack([np.random.default_rng([52168,n,i]).permutation(D) for i in KEYS])
    ix=np.arange(len(KEYS))
    sources=dict(end=local,opening=scaled[...,:4].mean((2,4)))
    choices={}
    for mode,z in sources.items():
        for topics,g in [('all',slice(None)),('shared',slice(6)),('new',slice(8,None))]:
            signal=z[:,:,g].mean(2)
            ranking=np.take_along_axis(signal,tie,1).argmax(1)
            pick=tie[ix,ranking]
            earned=last[ix,pick]
            if topics=='all':
                choices[mode]=earned.mean(1)
            for k,name in enumerate(LABELS):
                out['sales'].append(dict(size=n,method=mode,topics=topics,
                                         school=name,blocks=int((pick==k).sum())))
            out['selection'].append(dict(size=n,method=mode,topics=topics,
                mean=earned.mean(),shared=earned[:,:6].mean(),extra=earned[:,6:8].mean(),
                new=earned[:,8:].mean(),sd=earned.mean(1).std(ddof=1)))
    for j,name in enumerate(LABELS):
        avg=a[:,j].mean(1)
        out['schools'].append(dict(size=n,school=name,mean=avg.mean(),sd=avg.std(ddof=1),
            shared=a[:,j,:6].mean(),extra=a[:,j,6:8].mean(),new=a[:,j,8:].mean(),
            increasing=a[:,j,::2].mean(),decreasing=a[:,j,1::2].mean(),late=local[:,j].mean(),
            trial=last[:,j].mean(),**{s:y[:,j,k].mean() for k,s in enumerate(OPPONENTS)}))
        for l,task in enumerate(TASKS):
            out['tasks'].append(dict(size=n,school=name,job=task,late=local[:,j,l].mean(),
                scale=costs[l],raw=raw[:,j,:,l].mean(),mean=a[:,j,l].mean(),
                **{s:y[:,j,k,l].mean() for k,s in enumerate(OPPONENTS)}))
    def v(key,g=slice(None),r=None):
        z=a if r is None else y[:,:,OPPONENTS.index(r)]
        return z[:,LABELS.index(key),g].mean(1)
    def add(tag,delta,margin=0.):
        tests.append((f'n{n}_'+tag,delta,'>',margin))
    for name,h in [('without_corner',.05),('without_margin',0.),('without_edge',0.),
                   ('other',.06),('rotate',0.),('positive',.05),('neutral',0.)]:
        add('six_'+name,v('related')-v(name),h)
    pair='corner'
    joint='joint'
    for name,h in [('rotate',.03),(joint,.03),('related',.015),('tactical',.08),
                   ('raw',.04),('career',.06),('margin',.10)]:
        add('pair_'+name,v(pair)-v(name),h)
    add('rival',v(pair,r=joint)-v(joint,r=joint),.04)
    for i in (0,1):
        add(('up','down')[i],v(pair,slice(i,None,2),joint))
    for group,g,cut in [('nocorner',[0,1,2,3,*range(6,T)],0.),('novel',slice(8,None),0.),
                        ('border',[2,3],.08),('danger',[10,11],.08),
                        ('center',[8,9],0.),('lead',[0,1],0.)]:
        add(group,v(pair,g)-v(joint,g),cut)
    add('penalty',v(joint,[6,7])-v(pair,[6,7]),.04)
    for control in LABELS[-7:]:
        add('control_'+control,v(pair)-v(control))
    j=LABELS.index(joint)
    p=LABELS.index(pair)
    add('late',local[:,j].mean(1)-local[:,p].mean(1),.05)
    add('choice',choices['opening']-choices['end'],.015)
    add('adequate',choices['opening']-last[:,p].mean(1),-.025)


def main(work):
    tests=[]
    out=defaultdict(list)
    for n in (8,12):
        score(work,n,out,tests)
    assert len(tests)==68
    for key,values in out.items():
        table(work,'dept_'+key,values)
    grade(work,'dept_tests',tests,KEYS)


if __name__=='__main__':
    main(Path(sys.argv[1]))
