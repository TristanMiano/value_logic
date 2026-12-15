"""Check the switch scale, independent statistics and cyclic ambiguity."""
from calibrate import GRID, switches
import csv
import math
from fractions import Fraction as Q
import numpy as np
from scipy.stats import t
from pathlib import Path
from statistics import mean,stdev

class Ideal:
    def __init__(self,rotation):
        self.Q=rotation
        self.calls=0
    def merge(self,a,b):
        def inverse(v):
            v=v@self.Q.T
            center=(v[:,0]+v[:,1])*.5
            d=np.sinh((v[:,0]-v[:,1])*.5)
            return np.column_stack((center+d,center-d))
        return inverse(a)+inverse(b)
    def answer(self,v):
        self.calls+=len(v)
        prob=1./(1+np.exp(v).sum(1))
        return (prob>.25)&(prob<.75)

def check():
    angle=.738
    rot=np.array([[np.cos(angle),np.sin(angle)],[-np.sin(angle),np.cos(angle)]])
    for b in (0.,.8):
        m=Ideal(rot)
        vals,miss=switches(m,rot,b)
        err=max(abs(vals-np.sinh(GRID)))
        print("ideal",b,m.calls,miss,err)
        assert not miss and m.calls==3686
        a=math.sinh(b)
        bound=2./128/math.tanh(a/2) if a else math.acosh(math.exp(1./128))
        assert err<bound
    with Path(__file__).with_name("calibrate.csv").open() as f:
        rows=list(csv.DictReader(f))
    assert len(rows)==64
    for field in ("five_ref","five_cdf","skew_cdf"):
        assert all(float(x[field])==0 and float(x[field+"_ok"])==1. for x in rows)
    # Every test pair puts the same monetary value on the two errors.
    for a in ("five","skew"):
        for b in ("native","zero","raw","ref","known","cdf"):
            for row in rows:
                tag=a+"_"+b
                err=1.-float(row[tag+"_ok"])
                assert abs(err*768-round(err*768))<1.e-8
                assert .85*.4/1.85*err-1.e-10<=float(row[tag])<=1.15*.8/2.15*err+1.e-10
    for key,other in (("five_native","five_ref"),("skew_native","skew_ref"),
                      ("skew_raw","skew_ref"),("zero_small","ref_small")):
        d=[float(r[key])-float(r[other]) for r in rows]
        radius=t.isf(.05/8.,63)*stdev(d)/8.
        print(key,mean(d),mean(d)-radius,mean(d)+radius,sum(x>0 for x in d))

def cycle():
    def dot(x,y):
        return sum(a*b for a,b in zip(x,y))
    for n in (10,20,100,1000,1000000):
        a=Q(1,n)
        worlds=[]
        for b in (a/2,-a/2):
            p=[1-2*a,a+b,a-b]
            worlds.append([p[k:]+p[:k] for k in (0,2,1)])
        m=[[[dot(x,y) for y in bank] for x in bank] for bank in worlds]
        assert m[0]==m[1]
        odds=[]
        for bank in worlds:
            assert all(sum(v)==1 and min(v)>0 for v in bank)
            h=[x*y/a for x,y in zip(bank[0],bank[1])]
            odds.append(dot(h,bank[0])*Q(2,5))
        if n>=20:
            assert odds[0]<Q(1,3)<odds[1]<3
        print(n,*map(float,odds))
if __name__=="__main__":
    check()
    cycle()
