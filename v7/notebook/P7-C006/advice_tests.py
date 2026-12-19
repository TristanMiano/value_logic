"""Predeclared duration and succession contrasts."""
import numpy as np
import pandas as pd
from support import Path,grade
import sys


def run(out,start,n):
    x=pd.read_csv(Path(out)/'duration.csv')
    y=pd.read_csv(Path(out)/'renewal.csv')
    keys=range(start,start+n)
    def at(t):
        return x[x.age==t].set_index('index').loc[keys].reset_index()
    def where(a='single',how='receipt',m=256):
        take=y[(y.method==how)&(y.n==m)]
        z=take[take.case.isin(['first','second'])] if a=='single' else take[take.case==a]
        return z.groupby('index').mean(numeric_only=True).loc[keys].reset_index()
    early,mid,late=map(at,[1,8,128])
    s,b,d=map(where,['single','both','same'])
    tests=[
        ('repeat_payment',early.paid-early.other,'>',.75),
        ('pass',early.paid-mid.paid,'>',.75),
        ('after',late.paid,'<',.02),
        ('data',late.advice,'<',.003),
        ('backup',late.selective-at(4).selective,'>',.09),
        ('fade',early.disagree-late.disagree,'>',.10),
        ('unchanged',d.pay,'<',.06,True),
        ('choose_old',where('same','lesson').wrong-d.wrong,'>',.8),
        ('which',s.match,'>',.92),
        ('long',b['long'],'>',.9,True),
        ('short',s['long'],'<',.08),
        ('early_gain',s.net,'>',.10),
        ('information',s.net-where('single','lesson').net,'>',.10),
        ('mutual',s.joint,'>',.80),
        ('small',where('single','receipt',16).joint,'>',.70),
        ('opposite',b.joint,'>',.9,True),
        ('restore',s.damage,'>',.11),
        ('role',s.renew-s.separate,'>',.8),
        ('decode',s.renew-s.decoded,'>',.8),
        ('price',s.bill,'>',.075),
        ('buy',s.buy,'>',.70),
        ('benefit',s.paidgain,'>',.055),
        ('double',b.paidgain,'>',.18),
        ('adapt',b.twofirst,'>',.48,True),
        ('clamp',s.recover,'>',.115),
        ('clamp_both',b.recover,'>',.27),
    ]
    grade(out,'advice_tests',tests,keys)


if __name__=='__main__':run(sys.argv[1],*map(int,sys.argv[2:]))
