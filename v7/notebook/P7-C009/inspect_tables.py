"""Independent calculations on released C009 aggregate tables (no scratch needed)."""
from pathlib import Path
import csv
import numpy as np
from scipy.stats import t, beta

HERE=Path(__file__).resolve().parent


def read(p):
    with p.open(encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))


def rebuild(x,row,size):
    p=.025/size
    n=len(x)
    assert int(row['n'])==n
    if row['method']=='paired':
        m=x.mean()
        r=np.sqrt(np.sum((x-m)**2)/(n*(n-1)))*t.ppf(1-p,n-1)
        z=m,m-r,m+r
    else:
        assert row['method']=='binomial' and np.isin(x,[0,1]).all()
        k=x.sum()
        z=(k/n,beta.ppf(p,k,n-k+1) if k else 0.,beta.ppf(1-p,k+1,n-k) if k<n else 1.)
    np.testing.assert_allclose(z,[float(row[k]) for k in ('mean','lower','upper')],
                               atol=3.e-9,rtol=1.e-8)
    ok=z[1]>float(row['target']) if row['direction']=='>' else z[2]<float(row['target'])
    assert ok==bool(int(row['cleared']))


def run():
    n=0
    constant=[]
    for folder in (HERE/'tables',HERE/'arena/tables',HERE/'towns/tables'):
        for f in sorted(folder.glob('*.csv')):
            with f.open(encoding='utf8') as g:
                if not {'cleared','test','method'}.issubset(next(csv.reader(g))):
                    continue
            rs=read(f)
            detail=f.with_stem(f.stem+'_units')
            units=read(detail) if detail.exists() else []
            if units:
                assert len({r['index'] for r in units})==len(units)
            for r in rs:
                key=r['test']
                if units:
                    rebuild(np.array([float(z[key]) for z in units]),r,len(rs))
                    n+=1
                if r['lower']!=r['upper']:
                    continue
                # Width of a one-sided shift possible when no adverse
                # events occur. Applies to independent bounded unit means.
                factor={'decouple':2.,'baseline':2.,'late_value':.25}.get(key,1.)
                w=-np.expm1(np.log(.025/len(rs))/int(r['n']))*factor
                s=1 if r['direction']=='<' else -1
                endpoint=float(r['mean'])+s*w
                ok=s*(float(r['target'])-endpoint)>0
                constant.append((f.stem,key,endpoint,ok))
    from common import child
    ids=[child(k,715,16384,t,b) for k in range(353000,353256)
         for t in range(25) for b in range(3)]
    assert len(set(ids))==len(ids)
    print('no duplicate license streams',len(ids),'individual sensitivity',1-(.025/24)**(1/8192))
    print('rebuilt',n,'paired or exact results')
    for family,key,v,ok in constant:
        print(family,key,round(v,6),'supported' if ok else 'uncertain')


if __name__=='__main__':
    run()
