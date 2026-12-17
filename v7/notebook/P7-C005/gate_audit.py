"""Enumerate the ten-day severance null, both constituencies on the same days."""
from pathlib import Path
import sys
import numpy as np
import pandas as pd

from book import table
from beacon import (WEEK, CAL, STUDY, AUDIT, setup, trial, data, city_id, teach_y, instructions, cash)
from beacon_grade import N,FRESH
from switch import FEE,SLOTS,options


def market(y,key):
    raw,panels,states=setup(y,key)
    env=trial(raw,states['branch'],'branch')
    # enumerate every candidate daily sign in little-endian order
    w=(np.arange(1024)[:,None]>>np.arange(10))&1
    signs=np.random.default_rng([*key,3347]).choice([-1,1],len(WEEK))[AUDIT]
    chosen=int((signs>0)@(1<<np.arange(10)))
    seen=[]
    for i in range(2):
        x,t=[teach_y(env[:,slot,panels[2]],i) for slot in (0,1)]
        home=instructions(x,t,STUDY,[*key,2233,i])[1][:,SLOTS]
        j=1-i
        a,b=[teach_y(env[:,slot,panels[j]],j) for slot in (0,1)]
        other=instructions(a,b,STUDY&(WEEK%2==j),[*key,491,j])[1][:,SLOTS]
        orders,_=options(t,other,home)
        diff=orders[1:5,AUDIT]-orders[:1,AUDIT]
        base=raw[:,1,panels[2]][AUDIT]
        keep=cash(diff,teach_y(base,i))
        swap=cash(diff,teach_y(-base,i))
        sums=np.max(w@keep.T+(1-w)@swap.T,axis=1)
        prefix=np.searchsorted(np.sort(sums),sums-1e-8)
        ok=(prefix>=1024-51)&(sums>10*FEE+1e-9)
        assert ok.sum()<=51
        seen.append(ok)
    count=np.sum(seen,axis=0)
    return np.bincount(count,minlength=3),count[chosen]


def report(work):
    totals=np.array([1.])
    rows=[]
    checks=0
    expected=0
    for city in FRESH:
        compare=pd.read_csv(work/'tables'/f'{city}_switch.csv')
        obs=compare[(compare.days==10)&(compare['shift']=='sever')].groupby('index').verified.sum()
        y=data(work,city).y
        for ix in range(N):
            law,count=market(y,[905112,city_id(city),ix])
            assert count==obs.loc[ix]
            rows.append(dict(city=city,index=ix,neither=law[0],one=law[1],both=law[2],purchases=count))
            totals=np.convolve(totals,law/1024)
            checks+=count
            expected+=(law[1]+2*law[2])/1024
    assert np.isclose(totals.sum(),1)
    report=dict(pairs=len(rows),purchases=checks,observed=checks/(2*len(rows)),
                expected=expected,rate=expected/(2*len(rows)),tail=totals[checks:].sum())
    table(work,'gate_audit',[report])
    table(work,'gate_support',rows)
    print(report)


if __name__=='__main__':
    report(Path(sys.argv[1]))
