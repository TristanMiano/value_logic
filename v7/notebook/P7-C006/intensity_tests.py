"""Limits for reading messages outside the learned linear use."""
import numpy as np
import pandas as pd
from support import Path,grade
import sys


def main(out,start,n):
    keys=list(range(start,start+n))
    df=pd.concat([pd.read_csv(Path(out)/'reads'/(str(i)+'.csv')) for i in keys])
    def get(s=.01,k=480000,p=.36,t=0.,kind='learned'):
        sub=df[(df.sigma==s)&(df.steps==k)&(df.p==p)&(df.stick==t)&(df.kind==kind)]
        return sub.set_index('index').loc[keys].reset_index()
    a=get()
    b=get(k=2400)
    c=get(p=.5)
    d=get(p=.5,t=.55)
    e=get(p=.64)
    tests=[
        ('exact',get(0.).bayes_gap,'<',1.e-10),
        ('small',get(.001).improve,'>',.08),
        ('variation',a.material,'>',.88),
        ('reverse',e.archive,'>',.88),
        ('normal',get(.1).improve,'<',.01),
        ('early',b.material,'<',.13),
        ('specialize',b.linear_gap-a.linear_gap,'>',.39),
        ('harder',a.material-b.material,'>',.75),
        ('loss',a.bayes_gap-b.bayes_gap,'>',.12),
        ('accuracy',b.identifier-a.identifier,'>',.73),
        ('tie',c.material,'<',.15),
        ('together',d.material,'<',.15),
        ('context',d.improve,'>',.12),
        ('scale',get(.01,0,kind='small').material-get(.01,0,kind='large').material,'>',.80),
        ('cost',get(.01,0,kind='large').linear_gap-a.linear_gap,'>',.09),
        ('noise',get(.1,0,kind='large').material,'>',.50),
        ('compare',get(.1,p=.5,t=.55).improve-get(.1).improve,'>',.075)
    ]
    grade(out,'intensity_tests',tests,keys)


if __name__=='__main__':main(sys.argv[1],*map(int,sys.argv[2:]))
