"""Decision values under changed costs and priors. Descriptive reuses of probe.py."""
from pathlib import Path
import math
import sys

import numpy as np
import pandas as pd
from residents import constants


def prob(p,k):
    return np.array([math.comb(k,i)*(p**i)*((1-p)**(k-i)) for i in range(k+1)])


def results(tab):
    S,U=constants()
    x,u=.05,.09
    cases=np.array([.12,.60])
    mass=(17+S)*(1-u)*x/(17+U*u*x+S*(1-u)*x)
    # Probability of signal in a separate copy of the initial state.
    view=dict(empty=[0.,0.],observer=[1.,0.],installed=(u/cases-u*x)/(1-x),
              ancestry=cases*(1-mass),enrollment=cases)
    out=[]
    for n,g in tab.groupby("n"):
        group=g.groupby("t")[["win","full"]].mean().sort_index()
        assert np.allclose(cases,group.index)
        for prior,cost in [(p,c) for p in [.2,.5,.8] for c in [.10,.40,.70]]:
            weight=np.array([prior,1-prior])
            for kind,signal in view.items():
                for k in ([1] if kind in ('empty','observer') else [1,2,4,8]):
                    law=np.stack([prob(s,k) for s in signal],axis=1)
                    joint=law*weight[None,:]
                    a=joint@(group.full.to_numpy()-cost)
                    b=joint@group.win.to_numpy()
                    policy=a>b
                    opts="".join('Y' if on else 'N' for on in policy)
                    value=np.maximum(a,b).sum()
                    out.append(dict(n=n,prior=prior,cost=cost,kind=kind,k=k,
                                    yes_by_count=opts,value=value,
                                    additional=value-max(a.sum(),b.sum())))
    return pd.DataFrame(out)


if __name__=='__main__':
    root=Path(sys.argv[1])
    res=results(pd.read_csv(root/'responses.csv'))
    res.to_csv(root/'signals.csv',index=False,float_format='%.10g',lineterminator='\n')
    print(res[(res.n==32000)&(res.prior==.5)&(res.cost==.4)].round(5).to_string(index=False))
