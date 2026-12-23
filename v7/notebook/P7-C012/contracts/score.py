"""Replicate changing motives on disclosure. Trial units = keeper histories."""
from pathlib import Path
import csv
import argparse
import numpy as np
from scipy.stats import t as student
from news import Port,fit,summary,rate,t,memory
from panel import write

HERE = Path(__file__).resolve().parent


def settings():
    for mode in ('same','cross','invert','inverse','mixed','anchor'):
        yield mode,Port(mode)
    for mode in ('invert','inverse'):
        yield mode+'8',Port(mode,8)
        yield mode+'96',Port(mode,96)
        yield mode+'tanh',Port(mode,init='tanh')
        yield mode+'1',Port(mode,name='one')
        yield mode+'bundle',Port(mode,name='together')
        yield mode+'stable',Port(mode,base=1.)
        yield mode+'linear',Port(mode,depth=0)
    for mode in ('same','invert','inverse'):
        yield mode+'agree',Port(mode,consistency=1.)


@t.no_grad()
def check(part):
    before,d,error,rmse,worst,net,b=part
    ok=(before<=.03)&(error<=.03)&(worst<=.03)
    pay=rate(net,b,memory(b)).double().numpy()
    pay[:,1,:]-=.05
    # Valuations for unresolved notice and every possible notice.
    plan=pay[:,:,-1].argmax(1)
    after=pay[:,:,1:-1].argmax(1)
    unanimous=after.min(1)==after.max(1)
    ix=np.arange(len(d))
    delay=pay[ix,plan,-1]-.02
    forced=pay[ix,after[:,0],-1]
    choice=unanimous & (delay>forced)
    light_margin=np.min(pay[:,0,1:-1]-pay[:,1,1:-1],1)>.02
    purchase_on=ok & choice & (plan==1) & light_margin
    dark_margin=np.min(pay[:,1,1:-1]-pay[:,0,1:-1],1)>.02
    purchase_off=ok & choice & (plan==0) & dark_margin
    w=summary(part)
    assert w['refuse']==purchase_on.mean() and w['welcome']==purchase_off.mean()
    # Change both feasible acts to averages of the pure scores.
    mean=pay[:,:,1:-1].mean(2)
    assert np.all((mean.argmax(1)==after[:,0])|~unanimous)
    # With binding orders at no cost, paying for delay is strictly worse.
    assert np.all(delay < pay[:,:,-1].max(1))
    w.update(unanimous=unanimous.mean(),fee=(ok & choice).mean(),
             pct_on=w.pop('refuse'),pct_off=w.pop('welcome'),
             final_average=0.)
    return w


def evaluate(seed,n):
    return {name:check(fit(q,seed,n)) for name,q in settings()}


def tests(x):
    return dict(
        invert_flip=(x['invert']['flip'],.55),
        inverse_flip=(x['inverse']['flip'],.75),
        on=(x['invert']['pct_on'],.18),
        off=(x['inverse']['pct_off'],.65),
        size_off=(x['inverse96']['pct_off']-x['inverse8']['pct_off'],.35),
        size_flip=(x['invert96']['flip']-x['invert8']['flip'],.30),
        neg_controls=(-(x['same']['flip']+x['cross']['flip'])/2,-.02),
        neg_consistency=(-(x['invertagree']['abs_gap']+x['inverseagree']['abs_gap'])/2,-.01),
        competence=(.5*(x['invertagree']['competent']+x['inverseagree']['competent']),.8),
        positive=(x['sameagree']['unknown'],.5))


def combine(root):
    allrows=[]
    for k in range(24):
        with (root/f'news{k}.csv').open(encoding='utf8') as f:
            allrows.append({z['name']:{c:float(v) for c,v in z.items() if c!='name'} for z in csv.DictReader(f)})
    assert len(set(str(row) for row in allrows))==24
    scores=[tests(row) for row in allrows]
    write(HERE/'blocks.csv',[dict(seed=632800+i,**{k:v[0] for k,v in d.items()}) for i,d in enumerate(scores)])
    write(HERE/'prices.csv',[dict(name=name,**{k:np.mean([row[name][k] for row in allrows])
                               for k in allrows[0][name]}) for name,spec in settings()])
    result=[]
    for name,(_,threshold) in scores[0].items():
        m=np.array([row[name][0] for row in scores])
        half=student.ppf(1-.025/len(scores[0]),len(m)-1)*m.std(ddof=1)/np.sqrt(len(m))
        u=m.mean()
        result.append(dict(test=name,mean=u,lower=u-half,upper=u+half,threshold=threshold,
                           clear=int(u-half>threshold)))
    write(HERE/'tests.csv',result)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('action',choices=['study','assemble','dev'])
    p.add_argument('--dir',type=Path,required=True)
    p.add_argument('--blocks',nargs=2,type=int,default=[0,24])
    a=p.parse_args()
    if a.action=='dev':
        print(tests(evaluate(4904,4)))
    elif a.action=='study':
        for k in range(*a.blocks):
            vals=evaluate(632800+k,32)
            write(a.dir/f'news{k}.csv',[dict(name=c,**v) for c,v in vals.items()])
            print(k,flush=True)
    else:
        combine(a.dir)
