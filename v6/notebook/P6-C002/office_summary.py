"""Summarize the prospective price-only planner test."""
from pathlib import Path
from office_run import START,END,ARMS,output
import csv,sys
import numpy as np
from scipy.stats import t,beta

COUNT=10


def load(path):
    with path.open(encoding='utf-8') as f:
        return [{k:(v if k=='arm' else int(v) if k=='seed' else float(v)) for k,v in row.items() if v!=''}
                for row in csv.DictReader(f)]


def interval(v,tests=1,prop=False):
    n=len(v)
    if prop:
        assert set(v)<={0,1}
        a=int(sum(v))
        return np.mean(v),0 if not a else beta.ppf(.025/tests,a,n+1-a),1 if a==n else beta.ppf(1-.025/tests,a+1,n-a)
    y=np.mean(v)
    d=t.ppf(1-.025/tests,n-1)*np.std(v,ddof=1)/np.sqrt(n)
    return y,y-d,y+d


def report(rows):
    data={}
    for name in ARMS:
        group=[r for r in rows if r['arm']==name]
        assert [r['seed'] for r in group]==list(range(START,END))
        data[name]={k:np.array([r[k] for r in group]) for k in group[0] if k not in ('seed','arm')}
    p,f,s,m,d=[data[name] for name in ARMS]
    checks=[
        ('earn',p['profit'],.009,False),
        ('access',p['acq'],.0015,False),
        ('use',p['use'],.001,False),
        ('flat',f['profit'],.006,False),
        ('truth',p['total']==0,.7,True),
        ('depth',p['depth3'],.07,False),
        ('control',p['swap']-p['control'],.035,False),
        ('constant',p['swap_fixed'],.030,False),
        ('many',m['swap']-m['base_swap'],.020,False),
        ('dependent',p['depend_fix']-p['depend_blind'],.060,False)]
    assert len(checks)==COUNT
    for label,v,limit,exact in checks:
        a,l,h=interval(v,COUNT,exact)
        good=h<limit if label in ('access','use','depth','constant') else l>limit
        print(label,*(round(x,7) for x in [a,l,h]),'PASS' if good else 'MISS')
    print(*ARMS)
    for key in p.keys():
        print(key,*(round(np.mean(vals[key]),6) if key in vals else '-' for vals in data.values()))
    for k,v in [('vs direct',p['profit']-d['profit']),('vs many',p['profit']-m['profit']),
                ('vs external',p['profit']-p['plan_ext']),('vs flat',p['profit']-f['profit'])]:
        print(k,*interval(v))
    for k,v in data.items():
        print(k,'all right',sum(v['total']==0),'worst %.5f'%max(v['worst']),
              'minimum gain %.6f'%min(v['profit']))


if __name__=='__main__':
    folder=Path(sys.argv[1])
    rows=[]
    for j in range(START,END):
        rows.extend(load(folder/f'office{j}.csv'))
    assert len(rows)==(END-START)*len(ARMS)
    output(Path('office.csv'),rows)
    report(rows)
