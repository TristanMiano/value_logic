"""Whole games for both repeated fits. A pair is one independent unit."""
from pathlib import Path
from collections import defaultdict
import sys
import numpy as np
from exchange import T,D,LABELS,LEADERS,GUESTS,TASKS,scale
from book import grade,table

KEYS=tuple(range(301,353))


def block(work,n,i):
    with np.load(work/'exchange'/str(n)/f'{i}_6.npz') as z:
        assert tuple(z['labels'])==LABELS and tuple(z['tasks'])==TASKS
        assert tuple(z['guests'])==GUESTS and len(np.unique(z['seeds']))==12
        games=z['games']
        assert games.shape==(2,D,len(GUESTS),T,6)
        return games,z['trial']


def analyze(work,n,out,tests):
    g,q=[np.stack(v) for v in zip(*(block(work,n,i) for i in KEYS))]
    r=g.mean(-1)/scale(n)[None,None,None,None,:]
    z=r.mean((1,3))
    for j,key in enumerate(LABELS):
        returns=r[:,:,j].mean((2,3))
        out['games'].append(dict(n=n,policy=key,games=g[:,:,j].size,mean=z[:,j].mean(),
            sd=z[:,j].mean(1).std(ddof=1),same=z[:,j,:6].mean(),tax=z[:,j,6:8].mean(),
            six=z[:,j,8:].mean(),a=returns[:,0].mean(),b=returns[:,1].mean(),
            difference=np.abs(returns[:,0]-returns[:,1]).mean(),
            **{s:r[:,:,j,l].mean() for l,s in enumerate(GUESTS)}))
        for k,name in enumerate(TASKS):
            out['jobs'].append(dict(n=n,policy=key,goal=name,mean=z[:,j,k].mean(),
                scaled_by=scale(n)[k],a=r[:,0,j,:,k].mean(),b=r[:,1,j,:,k].mean(),
                **{s:r[:,:,j,l,k].mean() for l,s in enumerate(GUESTS)}))
            if j<len(LEADERS):
                out['choices'].append(dict(n=n,policy=key,goal=name,agreement=q[:,2,j,k].mean(),
                    late_a=q[:,0,j,k].mean(),late_b=q[:,1,j,k].mean(),
                    different=np.abs(q[:,0,j,k]-q[:,1,j,k]).mean()))
    def v(key,group=slice(None)):
        return z[:,LABELS.index(key),group].mean(1)
    def add(tag,x,h=0.):
        tests.append((f'n{n}_'+tag,x,'>',h))
    c='corner'
    j='joint'
    a='smooth_corner'
    b='smooth_joint'
    unseen=slice(8,None)
    penalty=slice(6,8)
    for t,h in [(j,.03),('wpc',0.),('given',0.)]:
        add('direct_'+t,v(c)-v(t),h)
    add('new',v(c,unseen)-v(j,unseen))
    add('penalty',v(j,penalty)-v(c,penalty),.04)
    for t,h in [('usual_corner',.07),('smooth_one_of_two',.07),('smooth_win',.10),
                ('smooth_one_of_many',.025),('smooth_copy_corner',.015),(b,0.),
                ('wpc',0.),('given',0.)]:
        add('hidden_'+t,v(a)-v(t),h)
    add('hidden_new',v(a,unseen)-v(b,unseen))
    for m in (a,'small_linear_corner'):
        add('close_'+m,v(m)-v(c),-.025)
    add('agreement',q[:,2,LEADERS.index(a)].mean(1),.8)
    for name,one,two in [('linear',c,j),('network',a,b)]:
        f=one+'_'+two+'_last'
        back=two+'_'+one+'_last'
        for target in [one,two,back]:
            add(name+'_'+target,v(f)-v(target))
    add('earlier',v('corner_joint_third')-v('corner_joint_last'))
    for t in ('given_joint_last','given_tactical_last'):
        add(t,v(t)-v('given'))
    add('rival',v('smooth_corner_smooth_joint_last')-v('given_joint_last'))


def main(work):
    tests=[]
    out=defaultdict(list)
    for n in (8,12):
        analyze(work,n,out,tests)
    assert len(tests)==54
    grade(work,'expert_tests',tests,KEYS)
    for key,rows in out.items():
        table(work,'expert_'+key,rows)


if __name__=='__main__':
    main(Path(sys.argv[1]))
