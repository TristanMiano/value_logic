"""Differences after long runs and after breaking an inheritance channel."""
from pathlib import Path
import numpy as np
from dormant import BLOCKS,BIRTH,BRANCHES,PAST,HOLD,NAMES
from summary import table,interval


def score(work):
    packs = [np.load(work/'introduce'/f'time{k}.npz') for k in range(100,196)]
    long,short = [np.stack([f[key] for f in packs]) for key in ('long','result')]
    rows,late,delta = [],[],[]
    j = NAMES.index('flip')
    for code,branch in enumerate(BRANCHES):
        for m,start in enumerate(BIRTH):
            for i,d in enumerate(HOLD):
                a = short[:,code,m,i]
                diff = a[:,j]-short[:,code,0,i,j]
                rows.append(dict(channel=branch,start=start,day=d,
                                 fraction=a[:,j].mean(),**interval(diff)))
    for m,start in enumerate(PAST):
        were = long[:,m,0,-1,j]>.5
        for i in range(BLOCKS):
            a = long[:,m,i,-1]
            diff = a[:,j]-long[:,0,i,-1,j]
            p = a[:,j]>.5
            receipt = long[:,m,i,:,0]@np.array([300,600,900,1800])/3600
            late.append(dict(start=start,day=(i+1)*3600,high=p.sum(),
                             entered=(p&~were).sum(),left=(~p&were).sum(),
                             always=(long[:,m,:i+1,-1,j]>.5).all(1).sum(),
                             depth=a[:,NAMES.index('depth')].mean(),
                             net=receipt.mean(),fraction=a[:,j].mean(),**interval(diff)))
        for code in range(len(long)):
            paths = long[code,m,:,-1,j]
            delta.append(dict(world=100+code,condition=start,
                              **{'pass'+str(i+1):v for i,v in enumerate(paths)}))
    table(work,'dormant',rows)
    table(work,'long_horizon',late)
    table(work,'long_draws',delta)


if __name__=='__main__':
    import sys
    score(Path(sys.argv[1]))
