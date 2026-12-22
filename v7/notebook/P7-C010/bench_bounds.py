"""P7-C010. Dependence-robust marginal checks of the fifteen forecasts."""
import sys,csv
from pathlib import Path
from scipy.stats import beta,t
from base import table


def bounds(s,n):
    tail=.05/60
    return (beta.ppf(tail,s,n+1-s) if s else 0.,
            beta.ppf(1-tail,s+1,n-s) if s<n else 1.)


def export(out):
    with (out/'tables'/'bench.csv').open() as f:
        rows={(int(r['m']),int(r['width']),r['mode']):r for r in csv.DictReader(f)
              if int(r['updates'])!=128}
    def count(m=13,w=24,s='cash',k='joint'):
        n=256 if k=='pair' else 512
        r=round(float(rows[m,w,s][k])*n)
        return bounds(r,n)
    a=count()
    b=count(31)
    tests=dict(joint=(a,),short=(a,count(5)),long=(a,b),pair=(count(k='pair'),),
               narrow=(a,count(w=1)),linear=(a,count(w=-1)),capacity=(count(31,4),b),
               endowment=(count(31,s='start'),b),large=(a,count(s='large')),
               small=(count(s='small'),),interrupt=(a,count(s='interrupt')),
               force=(count(31,s='force',k='act'),))
    tests0=[]
    with (out/'tables'/'bench_tests.csv').open() as f:
        for r in csv.DictReader(f):
            name=r['test']
            if name in tests:
                groups=tests[name]
                lo=groups[0][0]-(groups[1][1] if len(groups)==2 else 0.)
                kind='marginal'
            else:
                assert name in ('value','skill4','skill1')
                delta=float(r['mean'])-float(r['lower'])
                df=int(r['n'])-1
                lo=float(r['mean'])-delta*(t.ppf(1-.05/60,df)/t.ppf(1-.05/30,df))
                kind='paired'
            target=float(r['target'])
            tests0.append(dict(test=name,method=kind,lower=lo,target=target,
                               cleared=int(lo>target)))
    table(out,'bench_bounds',tests0)


if __name__=='__main__':
    export(Path(sys.argv[1]))
