"""One binding purchase in the private room. Reuse stored ears, no fitting."""
from pathlib import Path
import sys
import numpy as np
import pandas as pd

HERE = Path(__file__).parent
CHARGE = .001
RIGHT = .0006
SPECIAL = .0034
LOUD = (1+np.sqrt(2))/2


def scores(e, price):
    # e = probability that the expensive, amplifying instrument follows.
    A = (1-e)*1.4+e*(1.2+.8*LOUD**2)
    D = A+(1-e)*.2+e*32
    d = .2*(1-2*e)
    h = d/D
    gain = d*d/(16*D)
    prevent = D*max(0.,h-4*CHARGE)**2/16
    old = gain-min(CHARGE,prevent)
    special = d*d/(16*(D-1))-price
    lock = gain-RIGHT
    before = special > old
    after = lock > max(old,special)
    incumbent = h if prevent>CHARGE else min(h,4*CHARGE)
    return dict(before=special if before else old, after=max(old,special,lock),
                start=before and after, buy=after, block=before,
                paid=not before and prevent>CHARGE, cap=not before and 0<prevent<=CHARGE,
                private=(0. if before else incumbent)/4,
                changed=(h if after else (0. if before else incumbent))/4)


def check():
    # Optimize physical deviations on a grid covering all three optima and
    # include the successor's exact cutoff. Reject the private order on ties.
    delta = np.unique(np.r_[np.arange(-40000,40001)/1.e5,.004])
    y = 1+delta
    for e in (0.,.001,.002,.01,.02,.04,.25,.4,.5,.75,1.):
        work = 0.
        for a,k,p in [(.5,.2,1-e),(LOUD,32,e)]:
            w = (1-a)*y/5
            work += p*((a*y+w-1)**2+4*w*w+k*delta**2)
        start = work[delta==0.][0]
        whole = (start-work-delta**2)/16
        special = (start-work)/16-SPECIAL
        base = max(np.max(whole-CHARGE*(delta>.004)),special.max())
        best = max(base,whole.max()-RIGHT)
        t = scores(e,SPECIAL)
        assert abs(base-t['before'])<1.e-10 and abs(best-t['after'])<1.e-10
        print(e, round(base*1.e6,3), round(best*1.e6,3), t['start'])


def replay():
    panel = pd.read_csv(HERE/'lessons'/'teachers.csv')
    for (w,name),schools in panel.groupby(['width','teacher']):
        for price in (0.,SPECIAL,.004):
            rows = []
            for record in schools.itertuples():
                for a,b in [(record.dark,record.light),(1-record.dark,1-record.light)]:
                    if a+b>0:
                        law = scores(b/(a+b),price)
                        rows.append({k:(a+b)*v/2 for k,v in law.items()})
            yield dict(width=w,teacher=name,license=price,
                       **(pd.DataFrame(rows).sum()/len(schools)).to_dict())


if __name__=='__main__':
    check()
    out = pd.DataFrame(replay())
    print(out[out.license==SPECIAL].to_string(index=False))
    out.to_csv(sys.argv[1],index=False,lineterminator='\n')
