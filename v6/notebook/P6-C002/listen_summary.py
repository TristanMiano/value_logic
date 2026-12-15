"""Study of trusting a judgment. Differences are in unscaled units."""
import csv
from sys import argv
import numpy as np
from scipy.stats import t


def cells(path):
    with open(path) as data:
        rows=list(csv.DictReader(data))
    arms=list(dict.fromkeys(r['arm'] for r in rows))
    d={}
    for a in arms:
        part=[r for r in rows if r["arm"]==a]
        assert [int(r['seed']) for r in part]==list(range(210501,210565))
        d[a]={k:np.array([float(r[k]) for r in part]) for k in part[0] if k!='arm'}
    return d


def contrasts(d):
    p,i,m,s=(d[a] for a in ('protect','mean','open','open_mean'))
    return {'old guarantee':p['guard']-i['guard'],
            'new guarantee':p['new_guard']-i['new_guard'],
            'clean reversal':i['new_clean']-p['new_clean'],
            'recover':p['decode']-i['decode'],
            'open recover':m['decode']-s['decode'],
            'signed turn':p['at_raw']-p['between_raw'],
            'erase':p['guard']-p['tied_erased'],
            'open guarantee':m['new_guard']-s['new_guard']}


def summary(path):
    d=cells(path)
    for k in list(d)[0:1]:
        print(*d)
        for col in d[k]:
            if col in ['seed','scale','offset','orientation']: continue
            print(col,*[round(v[col].mean(),6) for v in d.values()])
        print('above .90 of optimum',*[sum(v['optimal']>=.90) for v in d.values()])
    c=contrasts(d)
    for key,arr in c.items():
        r=arr.mean()
        s=arr.std(ddof=1)
        h=s*t.isf(.025/len(c),63)/8
        p=min(1.,2*len(c)*t.sf(abs(8*r/s),63))
        print(key,'mean sd lower upper adj_p wins',r,s,r-h,r+h,p,int(sum(arr>0)))


if __name__=='__main__': summary(argv[1])
