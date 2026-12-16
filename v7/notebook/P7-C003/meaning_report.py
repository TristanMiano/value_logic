"""Reanalysis of first 64 pairs per setting; all contrasts exploratory."""
from pathlib import Path
import sys
import numpy as np
from meaning import measure,CORNERS,COUNTS
from private_prices import panel_view
from compile_values import chances,shifts
from measure import table

GROUPS = [('raw',96,6),('raw',96,96),('raw',768,6),('sets',96,6),
          ('corners',96,6),('records',96,6)]


def tilted(y,kind,k):
    if kind=='raw':
        return np.zeros(len(y))
    # Everyone succeeds together with probability k/3 versus exactly
    # k of three, identities uniformly random.
    return (y[:,CORNERS[-1]]*k/3+y[:,CORNERS[0]]*(3-k)/3 -
             y[:,CORNERS[COUNTS==k]].mean(axis=1))


def rows_for(work,i):
    base = np.load(work/f'recover_{i}_basic.npz')['Y'][:128,6]
    rows = []
    plain = None
    for kind,budget,n in GROUPS:
        a = np.load(work/f'mean_{kind}_{budget}_{n}_{i}.npz')
        y=a['values'][:,-1,0]
        if kind=='raw' and n==6 and budget==96:
            assert np.allclose(a['values'][:,-1],base)
        truth = np.repeat(a['laws'],2,axis=0)
        f = panel_view(y,truth)
        if plain is None:
            plain = f['tv']
        improve = (plain-f['tv']).reshape(-1,2).mean(axis=1)
        p = f['price'].mean(axis=0)
        err = np.var(y-.48*shifts(truth@chances()),axis=1)
        rows.append(dict(i=i,form=kind,size=budget,reps=n,first=p[0],
                second=p[1],third=p[2],bid=f['bid'].mean(),error=f['tv'].mean(),
                improve=improve.mean(),se=improve.std(ddof=1)/8.,
                deviation=np.sqrt(err.mean()),flip=f['flip'].mean(),
                reverse=f['reverse'].mean(),lower=f['first'].mean(),
                upper=f['last'].mean(),together_half=measure(y,kind).mean(),
                together_1=tilted(y,kind,1).mean(),together_2=tilted(y,kind,2).mean(),
                ifs=a['gates'].sum(axis=1).mean(),
                table=np.mean(['t:' in z for z in a['words']]),
                monotone_fail=f['decrease'].mean()))
    return rows


if __name__=='__main__':
    root = Path(sys.argv[1])
    table(root,'meaning',[row for i in range(6) for row in rows_for(root,i)])
