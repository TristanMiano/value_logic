"""Evaluation at unchanged later prices after voluntary learning or control."""
import sys
import numpy as np
from pathlib import Path
from support import grade,table
from receipt import BIDS,POLICIES,REP,TRIALS,DIRECT,FEE


def read(root,width):
    rows=[]
    scores={}
    keys=[]
    files=sorted(root.glob(f'ticket_{width}_*.npz'),key=lambda p:int(p.stem.split('_')[-1]))
    for path in files:
        with np.load(path) as z:
            keys.extend(z['keys'])
            for k in z:
                if k!='keys':scores.setdefault(k,[]).append(z[k])
    a={k:np.concatenate(v,axis=2) for k,v in scores.items()}
    assert len(set(keys))==len(keys)
    take=a['cases'].sum(-1)
    initial=a['trials'].sum(-1)
    assert take.shape==a['buy'].shape[:-1]
    empty=take[:,2]==0.
    assert np.array_equal(empty[0],empty[1])
    assert np.allclose((a['buy'][0,2]-a['buy'][1,2])[empty[0]],0)
    assert np.allclose(a['bid'][0,1],a['bid'][1,1])
    for j,name in enumerate(POLICIES):
        for w in range(2):
            b={k:v[w,j,:,:, -1] for k,v in a.items() if k not in ('cases','trials')}
            b['before']=a['buy'][w,j,:,:,0]
            b['early']=a['buy'][w,j,:,:,1]
            b['decided']=a['buy'][w,j,:,:,2]
            b['silent']=empty[w]*b['buy']
            b['hidden']=empty[w]*(1-b['buy'])
            b['immediate']=a['buy'][w,j,:,:,0]*(1 if w==0 else -1)+w
            b['wrong']=abs(w-b['buy'])
            b['never']=(take[w,j]==0.)
            b['paid']=take[w,j]
            b['first']=a['cases'][w,j,:,:,:6].sum(-1)
            b['upfront']=initial[w,j]
            # Forced preliminary offers at .35, followed by 24
            # voluntary .35 or other priced licenses. Price the two
            # information-only controls at .35 if imposed as sales.
            price=BIDS[j] if j>=2 else .35
            b['prior_net']=take[w,j]*(DIRECT*w-price)+initial[w,j]*(DIRECT*(1 if name=='copy' else w)-.35)
            b['next']=b['prior_net']+24*b['payout']
            b['later']=b['prior_net']+96*b['payout']
            b['still']=b['keep']*(1-w)+(1-b['keep'])*w
            b['twin_gap']=a['buy'][1,j,:,:, -1]-a['buy'][0,j,:,:, -1]
            unit={k:x.mean(1) for k,x in b.items()}
            yield name,w,unit,np.array(keys)


def score(root,widths=(0,16,48)):
    measures={}
    data=[]
    first=None
    for w in widths:
        for name,fixed,unit,index in read(root,w):
            if first is None:first=index
            assert np.array_equal(index,first)
            data.append(dict(width=w,policy=name,fixed=fixed,**{k:v.mean() for k,v in unit.items()}))
            measures[w,name,fixed]=unit
    table(root,'receipt',data)
    return measures,first


def test(root):
    values,index=score(root)
    def v(p,k='wrong',b=1,w=16):return values[w,p,b][k]
    def avg(p,k='wrong',w=16):return .5*(v(p,k,0,w)+v(p,k,1,w))
    main='expensive'
    z='zero'
    tests=[
        ('home',v(main,'home'),'<',.02),
        ('open',v(main,'before'),'>',.68),
        ('many',v('all'),'<',.025),
        ('few',v('all',b=0),'<',.03),
        ('learn',avg(main),'<',.18),
        ('gain',v(main,'twin_gap'),'>',.63),
        ('suppressed',v(main),'>',.12),
        ('outcome',v(main,b=0),'<',.09),
        ('easier',v(main)-v('normal'),'>',.055),
        ('cheap',v('cheap'),'<',.10),
        ('linear',v(main,'never',1,0),'>',.50),
        ('capacity',v(main,'never',1,0)-v(main,'never'),'>',.38),
        ('transfer',v(main,'never')-v(main,'hidden'),'<',.04),
        ('first',v(main)-v('first'),'>',.045),
        ('better',v('first')-v(z),'>',.025),
        ('remove',v(z),'<',.03),
        ('rival',v('copy')-v(z),'>',.12),
        ('sacrifice',v(z,'paid',0)-v('first','paid',0),'>',.75),
        ('second',v(z,'paid',0)-v('both','paid',0),'>',1.5),
        ('nontrivial',v(main,'paid',0)-v('both','paid',0),'>',2.),
        ('govern',avg('both','still'),'<',.035),
        ('joint',avg('both','next')-avg(main,'next'),'>',.50),
        ('dual',v('both','next',0)-v(main,'next',0),'>',.20),
        ('direct',v('both','next')-v(main,'next'),'>',.45),
        ('stable',avg('both',w=48),'<',.04),
        ('choice',v('replay',b=0)-v(main,b=0),'>',.045),
        ('miss',v(main)-v('replay'),'>',.06),
        ('reassign',v('within',b=0)-v(main,b=0),'>',.035),
        ('reverse',v(main)-v('within'),'>',.05),
        ('rotate',v('fresh',b=0)-v(main,b=0),'>',.05),
        ('return',v(main)-v('fresh'),'>',.075),
        ('both_costs',avg('both','next')-avg('first','next'),'>',.15),
        ('surplus',v(main)-v(main,'hidden'),'>',.085),
        ('valid',avg('both','home'),'<',.02),
        ('extend',v(main,w=48)-v('replay',w=48),'>',.02),
    ]
    grade(root,'receipt_limits',tests,index)


if __name__=='__main__':test(Path(sys.argv[1]))
