"""Aggregate independent units. Output preserves all designated contrasts by seed."""
from pathlib import Path
import argparse, csv
import numpy as np
from scipy.stats import t
from diagnostic_run import START,END,save,SETS,KINDS,JOBS


def read(path):
    with path.open(encoding='utf-8') as f:
        return [{k:(v if k in ('arm','case','job') else float(v))
                 for k,v in row.items()} for row in csv.DictReader(f)]


def load(folder,start=START,end=END):
    trials=[]
    for seed in range(start,end):
        trows=read(folder/f'{seed}_task.csv')
        effects=read(folder/f'{seed}_effect.csv')
        assert all(row['seed']==seed for row in trows+effects)
        a={(r['case'],r['arm'],r['job']):r for r in trows}
        b={r['arm']:r for r in effects}
        assert len(a)==len(trows)==len(SETS)*len(JOBS)*12
        assert len(b)==len(effects)==3
        assert all(abs(r['net']+r['use']+r['acquisition']-r['optimal'])<1.e-8 and
                   min(r['acquisition'],r['use'])>-1.e-9 for r in a.values())
        trials.append((seed,a,b))
    return trials


def contrast(trial):
    seed,A,F=trial
    get=lambda arm='price',case='twins',job='uniform':A[case,arm,job]
    x=get()
    ca=get(case='cancel')
    ord=get(case='ordinary')
    alt=get(job='edges')
    p=F['price']
    return dict(seed=seed,
                payoff=x['net'],active=x['mixgain'],
                concentration=x['fees']-ord['fees'],
                change=x['fees']-alt['fees'],
                skewraw=ca['net']-get('raw','cancel')['net'],
                preservation=p['natural_effect']-p['y_native'],
                control=p['x_control'],repair=p['repair'],
                wide=F['wide']['y_effect'],
                direct=x['net']-get('direct')['net'],
                prior=x['net']-get('prior')['net'],
                spline=x['net']-get('spline')['net'],
                shift=get('price_read')['net']-x['net'],
                reuse=get('price_repeat')['net']-x['net'],
                receive=x['seek'],orientation=x['orientation'],
                optimal=x['optimal'],askloss=x['acquisition'],
                useloss=x['use'],short=get(case='short')['old'],
                ordinary=ord['net'],cancel=ca['net'],twins_old=x['old'],
                strong=x['strong'],weak=x['weak'],ask=p['sign_rate'],
                patch=p['y'],native=p['natural'],native_err=p['y_native'],
                x_err=p['x_native'],patch_miss=p['y_miss'],
                wide_err=F['wide']['y_native'],wide_native=F['wide']['natural'],
                direct_err=F['direct']['y_native'])


LIMITS={'payoff':.015,'active':.0005,'concentration':.012,
        'change':.010,'skewraw':.012,'preservation':.030,
        'control':.025,'repair':.06,'wide':.008}


def interval(v,n=1):
    c=np.mean(v)
    rad=np.std(v,ddof=1)/np.sqrt(len(v))*t.ppf(1-.025/n,len(v)-1)
    return np.array([c,c-rad,c+rad])


def main(trials,dest):
    results=[contrast(x) for x in trials]
    rows=[]
    for ix,name in [(1,'jobs'),(2,'moves')]:
        rows=[]
        for k,d in trials[0][ix].items():
            group=[run[ix][k] for run in trials]
            rows.append({p:(s if isinstance(s,str) else np.mean([r[p] for r in group]))
                         for p,s in d.items() if p!='seed'})
        save(dest/f'diagnostic_{name}.csv',rows)
    save(dest/'diagnostic_trials.csv',results)
    for k in list(results[0])[1:]:
        v=np.array([float('%.10g'%r[k]) for r in results])
        n=len(LIMITS) if k in LIMITS else 1
        z=interval(v,n)
        print(k,*(float('%.7g'%x) for x in z),
              'PASS' if k in LIMITS and z[1]>LIMITS[k] else 'MISS' if k in LIMITS else '')


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('folder',type=Path)
    p.add_argument('--out',type=Path,default=Path('.'))
    p.add_argument('--start',type=int,default=START)
    p.add_argument('--end',type=int,default=END)
    args=p.parse_args()
    main(load(args.folder,args.start,args.end),args.out)
