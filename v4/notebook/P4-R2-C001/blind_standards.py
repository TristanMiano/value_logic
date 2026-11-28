"""Four ordinary decisions recover a common threshold without a common judge."""
from fractions import Fraction as F
from itertools import product
from math import ceil, log

import numpy as np
from scipy.stats import binom


def full_law(x,d,threshold):
    law={}
    for bits in product((0,1),repeat=4):
        total=F(0)
        for sign in (-1,1):
            ps=[F(1,2)+sign*d*(v-F(1,2)) for v in (1,0,x,threshold)]
            value=F(1)
            for y,p in zip(bits,ps):
                value*=p if y else 1-p
            total+=value/2
        law[bits]=total
    assert sum(law.values())==1
    return law


def tests():
    threshold=F(1,2)
    margin=F(1,4)
    d=F(7,10)
    plus,minus=(full_law(threshold+s*margin,d,threshold) for s in (1,-1))
    bit=lambda y:(y[0]-y[1])*(y[2]-y[3])
    k=d**2*margin
    for sign,row in ((1,plus),(-1,minus)):
        mean=sum(p*bit(y) for y,p in row.items())
        assert mean==sign*k
        print("world",sign,"ternary probabilities",
              [sum(p for y,p in row.items() if bit(y)==b) for b in (-1,0,1)])
    gain=margin**2*k**2/2
    rawgain=margin**2/4*sum((plus[y]-minus[y])**2/(plus[y]+minus[y]) for y in plus)
    print("robust one-bit/private-policy-free gain",float(gain),"full known policy gain",float(rawgain),
          "uses at .01/each of four",ceil(F(4,100)/gain),ceil(F(4,100)/rawgain))
    for label,prob,cost in (("one bit",(1+float(k))/2,4),("known slope, direct",.675,1)):
        ns=np.arange(1,20001,2)
        n=int(ns[np.flatnonzero(binom.cdf(ns//2,ns,prob)<=.05)[0]])
        print(label,n,"cohorts;",n*cost,"workpieces at 5% error")
    # Hidden random signs remove all first-order information in the four
    # outcomes, even for a reader retaining the whole vector.
    for d in (F(1,4),F(1,8),F(1,16)):
        a,b=(full_law(threshold+s*margin,d,threshold) for s in (1,-1))
        kl=sum(float(a[y])*log(float(a[y]/b[y])) for y in a)
        print("d",float(d),"raw KL/d^4",kl/float(d**4))


def license():
    # No standardized report probabilities are supplied to the judge. The
    # nonnegative product remains valid for arbitrary individual offsets and
    # slopes; the simulation deliberately changes signs and endpoints.
    rng=np.random.default_rng(38711)
    cohorts=8192
    for target in (.25,.5,.75):
        log_m=np.zeros(512)
        first=np.full(len(log_m),cohorts+1)
        richer=np.zeros_like(log_m)
        first_richer=np.full(len(log_m),cohorts+1)
        for t in range(1,cohorts+1):
            scale=rng.uniform(.35,.85,size=len(log_m))
            slopes=scale*rng.choice((-1,1),size=len(scale))
            mid=.5+(1-scale)*rng.uniform(-.4,.4,size=len(scale))
            ps=mid[None,:]+slopes[None,:]*(np.array([1.,0.,target,.5])[:,None]-.5)
            jobs=(rng.random(ps.shape)<ps).astype(int)
            h=(jobs[0]-jobs[1])*(jobs[2]-jobs[3])
            receipt=np.where(h==0,rng.choice((-1,1),size=len(h)),h)
            log_m+=np.log1p(.08*receipt)
            richer+=np.log1p(.16*h)
            first[(log_m>=log(20))&(first>cohorts)]=t
            first_richer[(richer>=log(20))&(first_richer>cohorts)]=t
        print("target",target,"receipt / ternary crossing fractions",
              np.mean(first<=cohorts),np.mean(first_richer<=cohorts),
              "median date (horizon+1 for censoring)",np.median(first),np.median(first_richer))


if __name__=="__main__":
    tests()
    license()
