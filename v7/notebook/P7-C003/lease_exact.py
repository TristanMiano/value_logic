"""A strictly preferred return to the same state at a positive price.
Codex (GPT-6), P7-C003."""
from fractions import Fraction as F
from pathlib import Path
import sys
from window import GOAL,STUCK,WEIGHTS,R,dist2,affine,plus,sub
from rigidity import system
from measure import table


def settle(law,t):
    options=set()
    for rule in law+[None]:
        v=affine(rule,t,(F(0),)*8)
        if v:
            options.add(v[0])
    loss=min(dist2(x,t) for x in options)
    y,=[x for x in options if dist2(x,t)==loss]
    return y


def run(work):
    law=system(WEIGHTS)
    assert sum(WEIGHTS)==600
    rate=F(4,81*600)
    fee=F(8,1000000)
    delta=sub(GOAL,STUCK)
    t=plus(STUCK,delta,1-R)
    assert settle(law,t)==STUCK
    rows=[]
    gross=[]
    long=[]
    for i in range(9):
        x=plus(STUCK,delta,F(i,40))
        z=settle(law,plus(GOAL,sub(x,GOAL),R))
        now=rate*(dist2(STUCK,t)-dist2(x,t))
        later=rate*(dist2(STUCK,t)-dist2(z,t))
        bill=fee if i else 0
        gross.append(now-bill)
        long.append(now+later-bill)
        rows.append(dict(step=i/40,returns=int(z==STUCK),now=float(now),next=float(later),
                    net=float(now+later-bill),exact=str(now+later-bill)))
    assert all(gross[8]>g for g in gross[:-1])
    assert all(long[4]>g for i,g in enumerate(long) if i!=4)
    assert rows[4]['returns'] and long[4]>0 and long[8]<0
    table(work,'lease_exact',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
