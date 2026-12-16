"""Post-test diagnostics. Compare matched training budget, accuracy and output channel."""
import sys
from pathlib import Path

import numpy as np
from scipy.special import softmax

from script_reader import samples,reader


def paths(work,source,seed):
    (x,y),(u,v)=samples(work,source)
    tr,archive=np.array_split(np.random.default_rng(seed).permutation(len(y)),2)
    hold,archive=np.split(archive,[len(archive)//3])
    mu=x[tr].mean(0)
    sd=np.maximum(x[tr].std(0),.1)
    xt=(x[tr]-mu)/sd
    xh=(x[hold]-mu)/sd
    xa=(x[archive]-mu)/sd
    test=(u-mu)/sd
    steps=(len(tr)+63)//64
    def run(w,target):
        points={}
        def observe(i,params):
            if i<=80 or (i<=220 and i%5==0) or i%steps==0:
                a,b,c,d=params
                correct=np.sum((np.tanh(xh@a+b)@c+d).argmax(1)==y[hold])
                if i%steps==0 or (target is not None and
                       all(abs(correct-target)<abs(z[0]-target) for z in points.values())):
                    points[i]=(correct,[p.copy() for p in params])
        reader(xt,y[tr],w,16,np.random.default_rng(10000+seed),observe)
        idx=[('trained',16*steps)]
        if target is not None:
            idx.extend([('compute',steps),('skill',min(points,key=lambda i:abs(points[i][0]-target)))])
        for name,tick in idx:
            right,params=points[tick]
            a,b,c,d=params
            f=lambda z:np.tanh(z@a+b)@c+d
            # Approximate forward MAC, same multiplier for the two learned layers.
            n=(tick//steps)*len(tr)+(tick%steps)*64
            mac=(x.shape[1]+10)*w*n
            yield dict(width=w,method=name,correct=right/len(hold),mac=mac,tick=tick,
                       z=right,y=y[archive],a=f(xa),v=v,b=f(test))
    small=list(run(4,None))[0]
    yield small
    yield from run(64,small['z'])


def save_paths(work,source,seed):
    for f in paths(work,source,seed):
        np.savez(work/f"control_{source}_{seed}_{f['width']}_{f['method']}.npz",**f)


def panel(work,source,seed):
    from confusions import confusion, open_panel, complete, pred, purchase, GOALS
    for w,method in ((4,'trained'),(64,'trained'),(64,'compute'),(64,'skill')):
        with np.load(work/f'control_{source}_{seed}_{w}_{method}.npz') as d:
            a,b=d['a'],d['b']
            y,v=d['y'],d['v']
            old,test=confusion(y,a),confusion(v,b)
            f=old+.1
            q=pred(complete(*open_panel(f)))
            z=purchase(old,test)
            gain=z['personal']
            pay=z['personal_price']>2.e-5
            # Mean regret vs label-perfect play under all balanced goals is
            # (5/36) times mean squared vector error.
            def loss(p,x):
                return (5/36)*np.mean(1+(p*p).sum(1)-2*p[np.arange(len(x)),x])
            scale=np.geomspace(.25,4.,41)
            t=min(scale,key=lambda t:loss(softmax(a/t,axis=1),y))
            regret=loss(q[:,b.argmax(1)].T,v)
            direct=loss(pred(f)[:,b.argmax(1)].T,v)
            assert abs(regret-direct-z['direct'].mean())<1e-12
            yield dict(source=source,seed=seed,width=w,method=method,
                       held=float(d['correct']),test=test.trace()/test.sum(),
                       mac=int(d['mac']),step=int(d['tick']),base=regret,
                       full=regret-direct,personal=pay.mean(),net=np.mean(pay*(gain-2e-5)),
                       raw=regret-loss(softmax(b,axis=1),v),
                       temp=t,soft=regret-loss(softmax(b/t,axis=1),v))


def aggregate(work,out):
    from school import save
    import pandas as pd
    rows=[]
    gaps=[]
    for source in ['opt','pen']:
        for seed in range(300,348):
            s,*others=panel(work,source,seed)
            rows.extend([s]+others)
            for a in others:
                if a['method']=='compute':
                    assert a['mac']==s['mac']
                gaps.append(dict(source=source,method=a['method'],seed=seed,
                         val_gap=abs(s['held']-a['held']),test_gap=abs(s['test']-a['test']),
                         step=a['step'],ratio=a['mac']/s['mac'],
                         **{k:a[k]-s[k] for k in ['test','full','personal','net','soft']}))
    save(out/'writer_match.csv',rows)
    df=pd.DataFrame(gaps)
    save(out/'writer_gap.csv',df.groupby(['source','method']).mean().reset_index()
                .drop(columns=['seed']).to_dict('records'))


if __name__=='__main__':
    if len(sys.argv)>3:
        for n in range(*map(int,sys.argv[3:])):
            save_paths(Path(sys.argv[1]),sys.argv[2],n)
    else:
        aggregate(*map(Path,sys.argv[1:]))
