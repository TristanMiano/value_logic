"""Small evidence tables. P7-C005. Numeric fields rounded only for export."""
import csv
from pathlib import Path
import numpy as np
from scipy.stats import t,beta


def table(work,name,rows):
    dest=Path(work)/'tables'
    dest.mkdir(parents=True,exist_ok=True)
    def out(x):
        if isinstance(x,(float,np.floating)):
            assert np.isfinite(x)
            return format(x,'.10g')
        return x
    with (dest/(name+'.csv')).open('w',encoding='utf-8',newline='') as f:
        writer=csv.DictWriter(f,list(rows[0]),lineterminator='\n')
        writer.writeheader()
        for row in rows:
            assert row.keys()==rows[0].keys()
            writer.writerow({k:out(x) for k,x in row.items()})


def interval(x,family=1,exact=False):
    x=np.asarray(x,float)
    n=len(x)
    assert n>1 and x.ndim==1 and np.isfinite(x).all()
    p=.025/family
    mean=x.mean()
    if exact:
        assert np.isin(x,[0,1]).all()
        k=int(x.sum())
        lo=0 if k==0 else beta.ppf(p,k,n-k+1)
        hi=1 if k==n else beta.isf(p,k+1,n-k)
    else:
        hw=t.isf(p,n-1)*x.std(ddof=1)/np.sqrt(n)
        lo,hi=mean-hw,mean+hw
    return dict(n=n,mean=mean,lower=lo,upper=hi)


def grade(work,name,tests,keys=None):
    rows=[]
    for label,x,direction,margin,*flag in tests:
        exact=flag[0] if flag else False
        iv=interval(x,len(tests),exact)
        assert direction in ('>','<')
        success=iv['lower']>margin if direction=='>' else iv['upper']<margin
        rows.append(dict(test=label,**iv,method='binomial' if exact else 'paired',
                         direction=direction,target=margin,cleared=int(success)))
    assert len(set(r['test'] for r in rows))==len(rows)
    table(work,name,rows)
    if keys is not None:
        assert all(len(z[1])==len(keys) for z in tests)
        table(work,name+'_units',[dict(index=k,**{tag:v[i] for tag,v,*_ in tests})
                                  for i,k in enumerate(keys)])
    print(name,sum(r['cleared'] for r in rows),'/',len(rows))
    return rows
