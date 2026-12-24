"""Independently check installed adviser, learner and trial prices. Codex (GPT-6)."""
from fractions import Fraction as F
from math import comb
import numpy as np

def choose(p,n):
    if not n:return F(0)
    # The first action with receipt versus waiting and trying later.
    attempt=p*F(3,20)*n-(1-p)*F(1,4)
    return max(attempt,choose(p,n-1))

def verify():
    p=F(1,2)
    def price(n,s,t):
        y=s*p+t*(1-p)
        return y*choose(s*p/y,n)+(1-y)*choose((1-s)*p/(1-y),n)-choose(p,n)
    for n in range(2,39):
        assert price(n,F(9999,10000),F(1,2))==max(0,F(1,16)-n*F(75,10000000))
        assert price(n,F(86,100),F(14,100))==max(0,F(1075,10000)-n*F(105,10000))
    values=[float(price(n,F(7,8),F(1,8))) for n in range(13)]
    assert np.allclose(values[:3],[0,.05,.090625])
    rows=[]
    for k in range(1,13):
        r=F(1,2**k)
        gain=sum(comb(256,n)*r**n*(1-r)**(256-n)*price(n,F(7,8),F(1,8))
                 for n in range(1,12))
        rows.append((k,float(gain)))
    assert [k for k,t in rows if t>.055]==[6,7]
    print(rows)
if __name__=='__main__':
    verify()
