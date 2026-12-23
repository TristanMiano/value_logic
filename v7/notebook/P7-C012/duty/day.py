"""Second panel: exact price differences after comparison rehearsal."""
import argparse
import csv
from pathlib import Path
import numpy as np
from scipy.stats import t
from panel import write
from repair import Change,run,measure,HERE

B0 = 478900


def cases():
    for mem in ('within','cross','gate','island','mixed'):
        yield mem,Change(balance=True,after='carry',memory=mem)
    for name,update in [
        ('one',dict(job='one')),('together',dict(job='together')),
        ('share',dict(job='together',scaling='share')),
        ('independent',dict(stage='both')),
        ('delay',dict(late=64)),('early',dict(middle=64)),
        ('lateboth',dict(late=64,middle=64)),('stable',dict(oldprice=1.)),
        ('middle',dict(oldprice=.5)),('tanh',dict(init='tanh')),
        ('reset',dict(after='reset')),('startzero',dict(oldprice=0.)),
        ('slim',dict(width=8)),('wide',dict(width=64)),
        ('weakgate',dict(memory='gate',mixed=.01)),
        ('history',dict(job='together',scaling='unit'))
    ]:
        yield name, Change(**(dict(balance=True,after='carry')|update))


def analyze(s,early,post):
    m = measure(s,early,post)
    m['before'] = early['retire'].mean()
    m['before_guarantee'] = early['guarantee'].mean()
    m['earlier_gap'] = (post['later']-post['first']).mean()
    m['regular_sd'] = post['regular'].std()
    m['retire_sd'] = post['retire'].std()
    return m


def single(seed,n):
    out={}
    for case,s in cases():
        net,b,p,z,path=run(s,seed,n,details=(case in ['within','gate','delay','early','lateboth']))
        out[case] = analyze(s,p,z)
        for at,state in path:
            out[case+str(at)] = analyze(s,p,state)
    return out


def predictions(x):
    y=x['within']
    d=y['retire']
    one,together=x['one']['retire'],x['together']['retire']
    return [
        ('all',y['pass_all'],.80),
        ('each-one',d-one,.15),
        ('one-together',one-together,.15),
        ('contribution-presence',x['share']['retire']-together,.25),
        ('within-cross at service',y['retained']-x['cross']['retained'],.60),
        ('opposite',x['cross']['loss'],.40),
        ('gate room',.02-x['gate']['abs_retire'],0),
        ('gate service',x['gate']['guarantee'],.08),
        ('island gap',x['island']['earlier_gap'],.40),
        ('link-independent',d-x['independent']['retire'],.45),
        ('late price-early high',x['delay']['retire']-x['early']['retire'],.40),
        ('change-stable',d-x['stable']['retire'],.40),
    ]


def aggregate(folder):
    rows=[]
    for i in range(24):
        with (folder/f'day{i}.csv').open(encoding='utf8') as f:
            rows.append({z['case']:{k:float(v) for k,v in z.items() if k!='case'}
                        for z in csv.DictReader(f)})
    assert len(set(str(row) for row in rows))==len(rows)
    means = [dict(case=name,**{k:np.mean([z[name][k] for z in rows]) for k in r}) for name,r in rows[0].items()]
    write(HERE/'tables'/'memory.csv',means)
    pred = [predictions(z) for z in rows]
    write(HERE/'tables'/'day_blocks.csv',
          [dict(block=i,**{k:v for k,v,_ in pts}) for i,pts in enumerate(pred)])
    n = len(rows)
    m = t.ppf(1-.025/len(pred[0]),df=n-1)/np.sqrt(n)
    results=[]
    for c in zip(*pred):
        name,_,margin = c[0]
        y = np.array([r[1] for r in c])
        low,high=y.mean()+m*y.std(ddof=1)*np.array([-1,1])
        results.append(dict(comparison=name, mean=y.mean(), lower=low, upper=high,
                            margin=margin, cleared=int(low>margin)))
    write(HERE/'tables'/'day.csv',results)
    print(sum(r['cleared'] for r in results),'out of',len(results))


if __name__ == '__main__':
    p=argparse.ArgumentParser()
    p.add_argument('action',choices=['study','assemble','development'])
    p.add_argument('--dir',type=Path,required=True)
    p.add_argument('--blocks',nargs=2,type=int,default=[0,24])
    a=p.parse_args()
    if a.action=='assemble':
        aggregate(a.dir)
    elif a.action=='development':
        print(predictions(single(1737,6)))
    else:
        for i in range(*a.blocks):
            x=single(B0+i,32)
            write(a.dir/f'day{i}.csv',[dict(case=c,**v) for c,v in x.items()])
            print(i,flush=True)
