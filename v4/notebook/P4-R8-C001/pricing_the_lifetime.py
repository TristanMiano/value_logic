"""How much is evidence that an inherited forecast keeps its value over time?"""

from math import ceil

import numpy as np
from scipy.optimize import brentq

from funding_a_test import TestMarket


DISC=.99
SLOW,FAST=.99,.96


def horizon(p):
    return (p*p/(1-DISC*SLOW*SLOW)+2*p*(1-p)/(1-DISC*SLOW*FAST)
            +(1-p)**2/(1-DISC*FAST*FAST))


def scores(m,h,x):
    e=m.e[h,x];v=m.v[h,x];mass=m.mass[h,0]
    values=np.r_[0, v/e,-v/(1-e)]
    probs=np.r_[.5, mass*e/2,mass*(1-e)/2]
    # Equal scores may come from different signed reports; their likelihood
    # ratio for the relation is identical. Keep original probabilities in aggregation.
    tags,inv=np.unique(values,return_inverse=True)
    weights=np.bincount(inv,weights=probs)
    assert abs(weights.sum()-1)<1e-12 and abs(weights@tags)<1e-12
    return tags,weights


def study():
    m=TestMarket()
    h,x,g,f=m.first(0,19)
    cost=m.blind_best-g
    def project(p):
        return np.maximum(f*horizon(p)-cost,0)
    critical=brentq(lambda p:f*horizon(p)-cost,0,1)
    v,w=scores(m,h,x)
    product=(v[:,None]*v).ravel()
    ordinary=(w[:,None]*w).ravel()
    print("launch condition prior slow",critical,"one-shot net at .25/.50/.75",
          project(np.array([.25,.5,.75])).tolist())
    for p in (.1,.25,critical,.5,.75):
        records=[]
        for lag in range(1,401):
            slow=1+SLOW**lag*product
            fast=1+FAST**lag*product
            mix=p*slow+(1-p)*fast
            post=p*slow/mix
            value=float(np.sum(ordinary*mix*project(post))-project(p))
            income=DISC**lag*value
            fee=cost*(1+DISC**lag)
            records.append((income/fee,lag,value,income,fee))
        ratio,lag,value,income,fee=max(records)
        print("prior, best lag / value / current worth / cost of two pilots / minimum projects",
              round(p,5),lag,round(value,9),round(income,9),round(fee,8),
              ceil(1/ratio) if ratio>1e-12 else None)
    # Two disjoint uses of the same old observation can value opposite time orientations.
    I=np.sum(m.mass*m.v**2/(m.e*(1-m.e)),axis=2).mean()
    single=np.mean(m.g2)*I
    third=np.mean(m.g2)*I*I/9
    print("future share: known constant sign vs deterministic alternating; average single lag",
          single, "one round randomized after purchasing",single,0)
    print("3-block succession versus iid; two prior signed lamps, next-user edge",third)
    return critical


if __name__=="__main__":
    study()
