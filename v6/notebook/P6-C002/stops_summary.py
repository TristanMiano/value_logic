"""Independent-seed readout of prespecified longer stops."""
from stops import START,END,RULES,output
from office_summary import load,interval
from pathlib import Path
import numpy as np
import sys
ARMS=['one','both','many','back','linear','exact']


def organize(rows):
    g={}
    for key in ARMS:
        a=[u for u in rows if u['arm']==key]
        assert [u['seed'] for u in a]==list(range(START,END))
        g[key]={v:np.array([r[v] for r in a]) for v in a[0] if v not in ('arm','seed')}
    return g


def report(g):
    a,t,w,b,l,e=[g[n] for n in ARMS]
    trials=[
        ('gain',a['start_gain'],.006,1),
        ('later',a['start_gain']-a['single_gain'],.0005,1),
        ('tilt',a['mae6']-t['mae6'],.01,1),
        ('wide',w['raw_gain']-w['start_gain'],.01,1),
        ('back',b['start_gain']-w['start_gain'],.015,1),
        ('deep',w['mae6']-b['mae6'],.06,1),
        ('baseline',e['opt']-l['start_gain'],.0002,-1),
        ('blind',w['start_blind_buy']-b['start_blind_buy'],.20,1),
        ('oraclelaw',w['raw_accurate']-w['start_accurate'],.008,1)]
    for name,v,cut,sign in trials:
        y,lo,hi=interval(v,len(trials))
        print(name,round(y,7),round(lo,7),round(hi,7),
              'PASS' if (lo>cut if sign==1 else hi<cut) else 'MISS')
    print(*ARMS)
    for k in a.keys():
        print(k,*(round(v[k].mean(),7) for v in g.values()))
    for k in ARMS:
        print(k,'10/50/90',*np.quantile(g[k]['start_gain'],[.1,.5,.9]))


if __name__=='__main__':
    rows=[]
    for j in range(START,END):
        rows.extend(load(Path(sys.argv[1])/f'stops{j}.csv'))
    g=organize(rows)
    output(Path('stops.csv'),rows)
    report(g)
