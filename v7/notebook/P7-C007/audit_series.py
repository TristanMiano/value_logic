"""Read only the portable data. Independent interval and sensitivity reconstruction."""
import argparse
import csv
from pathlib import Path
import numpy as np
from scipy.stats import binomtest,t

HOME=Path(__file__).resolve().parent/'tables'


def read(f):
    with open(f,newline='',encoding='utf-8') as stream:
        return list(csv.DictReader(stream))


def interval(x,k,method):
    n=len(x)
    if method=='binomial':
        assert set(x)<={0.,1.}
        return binomtest(int(sum(x)),n).proportion_ci(confidence_level=1.-.05/k,method='exact')
    assert method=='paired'
    mu=sum(x)/n
    spread=np.sqrt(sum((a-mu)**2 for a in x)/(n*(n-1)))
    width=spread*t.ppf(1.-.025/k,n-1)
    return mu-width,mu+width


def run():
    panels=[]
    for path in sorted(HOME.glob('*_units.csv')):
        family=path.stem.removesuffix('_units')
        data=read(HOME/(family+'.csv'))
        if 'cleared' not in data[0]:
            continue
        panel=read(path)
        assert set(panel[0])=={'index',*(row['test'] for row in data)}
        assert len(set(row['index'] for row in panel))==len(panel)
        panels.append((family,data,panel))
    assert len(panels)==27
    total=sum(len(a) for _,a,_ in panels)
    hist=[]
    for family,data,panel in panels:
        for r in data:
            tag=r['test']
            x=np.asarray([float({'True':1,'False':0}.get(u[tag],u[tag])) for u in panel])
            assert len(x)==int(r['n']) and np.isfinite(x).all()
            a,b=interval(x,len(data),r['method'])
            np.testing.assert_allclose([x.mean(),a,b],[float(r[k]) for k in
                ('mean','lower','upper')],atol=2.e-8,rtol=2.e-8,err_msg=family+' '+tag)
            def clears(lo,hi):
                return int(lo>float(r['target']) if r['direction']=='>' else hi<float(r['target']))
            assert clears(a,b)==int(r['cleared']),(family,tag)
            lo,hi=interval(x,total,r['method'])
            fixed=int(r['method']=='paired' and np.ptp(x)<1.e-10)
            oriented=(1 if r['direction']=='>' else -1)*(x-float(r['target']))
            # Sensitivity for the probability that the paired observation
            # itself clears the target. A new estimand, distinct from its mean.
            hit=oriented>0
            gl,gu=interval(hit.astype(float),total,'binomial')
            hist.append(dict(family=family,test=tag,original=clears(a,b),flat=fixed,
                             n=len(x),count=sum(map(int,hit)),fraction=np.mean(hit),
                             frac_low=gl,frac_high=gu,median=np.median(x),
                             wide_low=lo,wide_high=hi,wide=clears(lo,hi)))
    print('Recomputed',total,'contrasts from',len(panels),'families')
    print('Constant paired tests',[(r['family'],r['test']) for r in hist if r['flat']])
    assert total==1064
    return hist


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--write',type=Path)
    a=p.parse_args()
    rows=run()
    if a.write:
        with open(a.write,'w',encoding='utf-8',newline='') as f:
            out=csv.DictWriter(f,list(rows[0]),lineterminator='\n')
            out.writeheader()
            for row in rows:
                out.writerow({k:format(x,'.10g') if isinstance(x,(float,np.floating)) else x
                              for k,x in row.items()})
    else:
        saved=read(HOME/'sensitivity.csv')
        assert len(saved)==len(rows)
        for calc,stored in zip(rows,saved):
            for key,val in calc.items():
                if key in ('family','test'):
                    assert stored[key]==val
                else:
                    np.testing.assert_allclose(float(stored[key]),val,atol=1.e-7,rtol=1.e-7)
        print('Verified sensitivity table')
