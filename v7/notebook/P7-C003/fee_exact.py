"""Exact finite certificates of fee pressure. P7-C003 · Codex (GPT-6)."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import sys
from measure import table

UNIT=400
L,C=804,120
S=20
LESSONS=list(product([-1,1],repeat=4))
KEY=(1,1,-1,-1)
A=LESSONS.index(KEY)
B=LESSONS.index(tuple(-u for u in KEY))
CLOSED=[20*sum(x) for x in LESSONS]
OPEN=[r+80*sum(a*b for a,b in zip(x,KEY)) for r,x in zip(CLOSED,LESSONS)]
BIDS=CLOSED.copy()
BIDS[A]+=S//2
BIDS[B]-=S//2


def loss(x,d):
    def at(lo,hi):
        z=lambda k:min(hi,max(lo,k))
        return (z(x)-d)**2-(z(d)-d)**2
    return at(-L,-C)+at(C,L)


def run(work):
    rows=[]
    def dif(v):
        return [a-b for a,b in product(v,v)]
    p,q,r=map(dif,[CLOSED,BIDS,OPEN])
    assert all(loss(x,d)==0 for x,d in zip(q,p))
    like=[]
    mix=[]
    for i,j in product(range(256),repeat=2):
        for z in [p[i]+p[j],q[i]+q[j],q[i]+r[j],p[i]+r[j]]:
            assert z%2==0
        like.append(loss((q[i]+q[j])//2,(p[i]+p[j])//2))
        mix.append(loss((q[i]+r[j])//2,(p[i]+r[j])//2))
    assert sorted(x for x in like if x)==[25]*8
    # All entries are twice a lower bound on squared distance in ticks.
    counts={}
    bound=0
    sets=[(-j,10) for i,j in enumerate(CLOSED) if i not in (A,B)]
    sets+= [(-a,b) for a,b in sets]+[(0,20)]
    assert len(sets)==29
    for z,dist in sets:
        for t in r:
            e=abs(z+t)//2
            margin=max(0,min(e-C,L-e))
            v=min(dist**2,2*margin**2)
            counts[v]=counts.get(v,0)+1
            bound+=v
    assert bound==1156*sum(like)
    for name,value in [('like',sum(like)),('lower',bound),('mixed',2*sum(mix))]:
        y=Q(value,2*(16**4)*4*(L-C)*UNIT)
        rows.append(dict(name=name,units=value,base=sum(like),ratio=Q(value,sum(like)),
                 exact=str(y),decimal=float(y),first=counts[100],second=counts[400]))
    table(work,'fee_exact',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
