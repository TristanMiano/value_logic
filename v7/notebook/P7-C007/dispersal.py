"""Exploratory. Does the price average near zero because different agents disagree?"""
from pathlib import Path
import sys
import numpy as np
from support import table


def run(src):
    v=dict(np.load(src/'scratch'/'offspring.npz'))
    rows=[]
    for task in ('thin','absent','school','full','loss','remedy'):
        for name in ('taught','none','whole','flood','bonus','cost'):
            for g in (0,25,120,600):
                for d in (1,64):
                    pick=(v['origin']==name)&(v['market']==task)&(v['age']==g)&(v['day']==d)
                    assert len(np.unique(v['seed'][pick]))==pick.sum()==128
                    a=v['premium'][pick]
                    b=v['reversal'][pick]
                    x=v['value'][pick]
                    z=v['food'][pick]
                    rows.append(dict(origin=name,task=task,age=g,day=d,
                                high=a.mean(),low=b.mean(),either=(a+b).mean(),
                                both=np.mean((a>0)&(b>0)),neither=np.mean(a+b==0),
                                always_high=np.mean(a==1),always_low=np.mean(b==1),
                                mean=x.mean(),mean_abs=np.abs(x).mean(),food=z.mean()))
    table(src,'signs',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
