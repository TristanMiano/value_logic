"""Exact lower bound on total optimization error over all seven posted incomes."""
import numpy as np
import pandas as pd
from pathlib import Path
import sys


def lower(g,j):
    order=np.argsort(g)
    v=g[order]
    raw=j[order]
    y=np.sort(raw)
    best=float(v@(y-raw))
    # Build a single utility for the observed quantities attaining that bound.
    b=np.zeros(len(g))
    b[1:]=-np.cumsum(v[:-1]*np.diff(y))
    check=(b[None,:]+v[:,None]*y[None,:]).max(axis=1)
    if not np.allclose(check,b+v*y,atol=1.e-10):
        raise ArithmeticError
    if not np.allclose(best,(check-v*raw).sum()-b.sum(),atol=1.e-10):
        raise ArithmeticError
    return best


def totals(d):
    result=[]
    for (design,key),g in d.groupby(['design','key']):
        row={name:lower(g.g.to_numpy(),g[name].to_numpy()) for name in
             ['fixed','light','half','family','full','founder','universal','reset']}
        result.append(dict(key=key,design=design,**row))
    return pd.DataFrame(result)


if __name__=='__main__':
    path=Path(sys.argv[1])
    t=totals(pd.read_csv(path/'routes.csv'))
    t.to_csv(path/'regret.csv',index=False,lineterminator='\n',float_format='%.11g')
    print(t.drop(columns='key').groupby('design').mean().round(6).to_string())
    print(t.assign(low=(t.full<=0.),zero=(t.light<=0.)).groupby('design')[['low','zero']].mean())
