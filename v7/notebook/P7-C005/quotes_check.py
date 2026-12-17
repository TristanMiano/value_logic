"""Small exhaustive posted-price checks and a direct implementation of the market."""
from itertools import product
from math import isclose

import numpy as np

from quotes import majority, message, PRICES, cdf
from renew import COSTS, evaluate


def distributions():
    q=12
    u=(np.arange(q)+.5)/q
    for x,y in product(np.arange(-q,q+1)/q,repeat=2):
        tally={}
        for regime in PRICES:
            a,b={'common':(u,u),'opposite':(u,1-u),'free':(u*0,u*0),
                 'independent':(np.repeat(u,q),np.tile(u,q))}[regime]
            v=np.sign(x)*(a<abs(x))
            w=np.sign(y)*(b<abs(y))
            agreed=np.mean(v*w)
            m=np.sign(v+w).mean()
            assert abs(m-message(regime,x,y))<1e-10
            assert abs(agreed-np.sign(x*y)*cdf(regime,abs(x),abs(y)))<1e-10
            if regime=='common':
                assert abs(2*agreed-abs(x+y)+abs(x-y))<1e-10
            tally[regime]=m*(x+y)
        assert tally['common']<=tally['independent']+1e-10
        assert tally['independent']<=tally['opposite']+1e-10
    for a,b in [(0,.5),(.12,.45),(.3,.7),(.8,.2),(0,0),(1,0)]:
        p=[b,max(0,1-a-b),a]
        for n in range(1,8):
            s=sum((1+np.sign(sum(t)))/2*np.prod([p[k+1] for k in t])
                  for t in product([-1,0,1],repeat=n))
            assert abs(s-majority(a,b,n))<1e-10
    print('checked 625 pairs at 4 schedules and 42 elections')


def direct(g,j,year,outside,fee,pilot):
    base,options=[0,0],[0,0]
    accepted=[True,True]
    club=np.zeros((2,2))
    forecast=np.zeros((2,2))
    for receiver in (0,1):
        menu=[(None,0)]
        if outside!='coin':
            menu.extend([(0,0),(1,0)])
        if outside in ('bag','free_private'):
            menu.append((2+receiver,0))
        if outside=='free_private':
            menu.append((4+receiver,0))
        menu.append((4+receiver,2*fee))
        def values(index,cost):
            if index is None:
                return 0,0
            v=g[j,index,receiver]
            return abs(v)-cost,(-1 if v<0 else 1)*g[year,index,receiver]-cost
        forecast_base,base[receiver]=max((values(*m) for m in menu),key=lambda z:z[0])
        for r in (0,1):
            bid,y=values(6+r,fee)
            accepted[r]&=bid>forecast_base+1e-10
            forecast[receiver,r]=bid-forecast_base
            club[receiver,r]=y-base[receiver]
    pick=max((r for r in range(2) if accepted[r]),key=lambda r:sum(forecast[:,r]),default=None)
    active=(pick is not None)
    delta=club[:,pick].mean() if active else 0
    one=sum(amt*accepted[r]*club[:,r].mean() for r,amt in enumerate([1-pilot,pilot]))
    return np.array([active,delta,one,delta+sum(base)/2])


def contracts():
    rng=np.random.default_rng(5912)
    for i in range(50):
        g=rng.normal(0,4,(3,8,2))
        if i<3:
            g=np.round(g)
        pilot=rng.random()
        rows=evaluate(g,pilot,i%2)
        for row in rows:
            o,c=row['outside'],row['fee']
            a=direct(g,0,1,o,c,pilot)
            b=direct(g,1,2,o,c,pilot)
            h=direct(g,0,2,o,c,pilot)
            assert abs(row['full_review']-b[3]+h[3])<1e-8
            for k,x in enumerate(('both_votes','net','one_school')):
                assert isclose(row[x],(a[k]+b[k])/2,abs_tol=1e-8)
    print('checked',50*len(rows),'contract histories at',len(COSTS),'fees')


if __name__=='__main__':
    distributions()
    contracts()
