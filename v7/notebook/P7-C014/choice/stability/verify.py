"""Independent arithmetic checks. Run python -B verify.py OUT."""
import csv
from itertools import product
from pathlib import Path
import sys
import numpy as np
from scipy.stats import t
import paired as p
from paired import c

def read(folder,name):
    with (folder/name).open(encoding='utf-8',newline='') as f:
        return list(csv.DictReader(f))

def check(folder):
    g=np.random.default_rng(51231)
    for _ in range(64):
        q=g.integers(0,2,(1,128,len(c.FIELDS)),dtype=np.int8)
        for s,second in product(range(2),(False,True)):
            a,b,j,v=p.simplified(q,s,second)
            f=q[0,:,1]
            y=q[0,:,8+s]
            z=c.ask(q,'advice')[0]
            if second:
                z=z[:,1:2]
            best=max((u[f]==y).mean() for u in map(np.array,product([0,1],repeat=2)))
            want=max(((col^d)==y).mean() for col in z.T for d in [0,1])
            assert np.isclose(want-best,v.item())
            model=c.check((a,b,j,v),q,s,'advice')[1].ravel()
            assert np.isclose((model==y).mean(),want if v.item()>c.COST else best)
    x,y=[g.normal(size=(256,32)) for _ in range(2)]
    x-=x.mean(0)
    y-=y.mean(0)
    X,Y=x@x.T,y@y.T
    a=np.sum(X*Y)/(np.linalg.norm(X)*np.linalg.norm(Y))
    b=np.linalg.norm(x.T@y)**2/(np.linalg.norm(x.T@x)*np.linalg.norm(y.T@y))
    assert abs(a-b)<1e-12
    tests=read(folder,'tests.csv')
    cases=read(folder,'units.csv')
    assert len(tests)==14 and len(cases)==96
    for row in tests:
        u=np.array([float(v[row['name']]) for v in cases])
        lo,hi=t.interval(1-.05/14,len(u)-1,loc=u.mean(),scale=u.std(ddof=1)/len(u)**.5)
        low=float(row['above'] or '-inf')
        high=float(row['below'] or 'inf')
        assert (low<lo and hi<high)==bool(int(row['pass']))
        assert abs(lo-float(row['lo']))<1e-8 and abs(hi-float(row['hi']))<1e-8
    print('Passed rule search, similarity identity and 14 district comparisons.')

if __name__=='__main__':
    check(Path(sys.argv[1]))
