"""Explanatory: distinguish missing lists from other failures on prior draws."""
from pathlib import Path
import numpy as np
from rotate import N,TS,triple,write
import csv
import sys


def main(dest):
    rows=[]
    with (dest/'study.csv').open() as f:
        for x in csv.DictReader(f):
            if float(x['noise'])==0:
                rows.append([int(x[a]) for a in ('k','j','cyclic','t','hits','exact')])
    d=np.array(rows)
    out=[]
    for k in [4,6]:
        m=2**k
        actual=np.zeros((2,len(TS),2))
        for j in range(N):
            wells=d[(d[:,0]==k)&(d[:,1]==j)].reshape(2,len(TS),6)
            rng=np.random.default_rng([713574,k,j])
            rng.permutation(m)
            n=0
            prev=0
            for t,l in zip(TS,wells[0,:,4]):
                n+=rng.binomial(2*(t-prev)*m**3,(m**-2+m**-12)/2)
                assert n==l
                prev=t
            a,b,_=rng.integers(m,size=(3,n))
            rng.random(n)
            assert np.all(rng.random(n)>=1/(1+m**10))
            c=triple(a,b)
            for i,l in enumerate(wells[0,:,4]):
                parts=[set(x[:l]) for x in (a,b,c)]
                actual[0,i,0]+=all(len(x)==m for x in parts)
                actual[1,i,0]+=len(set.union(*parts))==m
                actual[:,i,1]+=wells[:,i,-1]
        for h in (0,1):
            for i,t in enumerate(TS):
                mul=3 if h else 1
                out.append([k,h,t,*actual[h,i].astype(int),
                            np.exp(-(3/mul)*m*np.exp(-t*mul))])
    write(dest/'coverage.csv','k cyclic t complete recovered limit_curve'.split(),out)


if __name__=='__main__':main(Path(sys.argv[1]))
