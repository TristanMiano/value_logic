"""Prices and consequences of amendment. P7-C003 · Codex (GPT-6)."""
import sys
from pathlib import Path
from measure import table,contrasts
from lease import KINDS
from districts import ratio
import numpy as np


def collect(work,group):
    parts=[]
    for shard in range(4):
        with np.load(work/f'lease_{group}_{shard}.npz') as archive:
            parts.append(dict(archive))
    return {k:np.concatenate([a[k] for a in parts],axis=-1) for k in parts[0]}


def run(work,first_group,stem):
    summary=[]
    paths=[]
    balance=[]
    data={}
    for group in (first_group,first_group+1):
        d=collect(work,group)
        w=d['wrong']
        fields='rents fees alignment price repeat last last_use gain founder incumbent first'.split()
        for i,name in enumerate(KINDS):
            row={k:d[k][i] for k in fields}
            data[group,name]={k:ratio(x.astype(float),w) for k,x in row.items()}
            summary.append(dict(group=group,method=name,n=len(w),wrong=w.sum(),
                    adopt=d['appointed'].mean(),at6=d['at6'][w].mean(),
                    **{k:v[w].mean() for k,v in row.items()},
                    harm=(~d['alignment'][i,~w]).mean(),gap=d['gap'].max(),cap=d['cap'].min()))
            for j in (1,6,12,24):
                x=d['gain'+str(j)][i,w]
                paths.append(dict(group=group,method=name,term=j,
                       n=w.sum(),count=d['uses'+str(j)][i,w].mean(),
                       gain=x.mean(),share=(x>0.).mean()))
        for k in ('today','term'):
            q=d[k+'_min'][w]
            balance.append(dict(group=group,period=k,n=w.sum(),
                one=d[k+'_one'][w].mean(),four=d[k+'_four'][w].mean(),
                hurts=d[k+'_hurt'][w].mean(),possible=np.isfinite(q).sum(),
                median=np.nanmedian(q)))
    table(work,stem,summary)
    table(work,stem+'_path',paths)
    table(work,stem+'_consent',balance)
    first=lambda k:data[first_group,k]
    i,f,m,h=map(first,('immediate','foresee','moderate','expensive'))
    tests=[('quick',i['alignment'],'>',.9),
           ('long',i['alignment']-f['alignment'],'>',.70),
           ('paid',m['rents'],'>',12.),
           ('more',m['rents']-i['rents'],'>',9.),
           ('recur',m['repeat'],'>',.60),
           ('profitable',m['last'],'>',.000001),
           ('altered',data[first_group+1,'immediate']['alignment']-data[first_group+1,'moderate']['alignment'],'>',.20),
           ('expensive',h['rents'],'<',10.)]
    contrasts(work,stem+'_tests',tests)


if __name__=='__main__':
    for base,stem in [(3,'lease'),(5,'lease_fresh'),(7,'lease_match')]:
        run(Path(sys.argv[1]),base,stem)
