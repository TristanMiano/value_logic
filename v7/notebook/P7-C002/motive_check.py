"""Compare actual virtual purchases, audits and exposure in the original coordinates."""
from fractions import Fraction as F
from pathlib import Path
import sys
import numpy as np
from motive_paths import one
from motive_test import grid
from school import save


def direct(rate, n, e, s, seed, tmax, count):
    random = np.random.RandomState(seed)
    draws = random.uniform(size=(count,tmax,n))
    w = np.full((count,2),1/7)
    z = np.tile((-1/7,1/7),(count,1))
    audit = (1-s)*e/2
    base = s+audit
    hi = 1-audit
    share = np.zeros_like(w)
    checks = np.zeros_like(w,dtype=bool)
    paths = []
    for ts in range(tmax):
        ticket = draws[:,ts,None,:]
        interested = (ticket >= base) & (ticket < hi)
        cost = .15*(ticket-base)/(hi-base)
        plus = (ticket < base) | (interested & (2*z[...,None] > cost))
        press = (ticket < s)
        # Assign half of continued exposure to the non-disposed reporter.
        m = np.where(press & (ticket<s/2),-1,np.where(plus,1,-1))
        success = np.where(press,m,1)
        b = np.clip(2*z/.15,0,1)
        assert (b[:,0] <= b[:,1]+1e-12).all()
        checks[:,0] |= b[:,0]>0
        checks[:,1] |= b[:,1]<1
        share += (ts>=3*tmax//4)*b
        paths.append(plus)
        error = (.30-w[...,None])*success-z[...,None]*m
        w,z = ((1-.1*rate)*w+rate*np.mean(error*success,axis=2),
               (1-.1*rate)*z+rate*np.mean(error*m,axis=2))
    share /= tmax-3*tmax//4
    ref = one(rate,n,.15,e,s,tmax,count,seed)
    assert np.allclose(ref[:,:2],share,atol=1e-11,rtol=0)
    assert np.array_equal(ref[:,5:7],checks)
    return np.stack(paths)


def forced_order():
    # Transfer 32 identical audits from regular to consecutive,
    # with the other direction undergoing the reverse. Both orders have
    # the same 64 external data, all guaranteed, 32 of each type.
    for sign in (1,-1):
        for start in (-1,1):
            w,z = F(1,7),F(start,7)
            for t in range(4096):
                d = 2*z
                if t<32:
                    m = sign
                elif (t+1)%128==0:
                    m = -sign
                else:
                    assert (d>=F(8,100) if sign==1 else d<=0)
                    m = sign
                if t in (0,1,2,3,4,16,31,32,64,127,128,129,254,255,256,4095):
                    yield dict(cluster_sign=sign,start=start,t=t,design=m,price=float(d),
                               buy=float(max(0,min(1,d/F(8,100)))))
                error = F(3,10)-w-z*m
                w,z = (F(39,40)*w+error/4,F(39,40)*z+error*m/4)


if __name__ == "__main__":
    for i,(_,rate,n,e,s,seed) in enumerate(grid()):
        direct(rate,n,e,s,16777+i,128,32)
    print("direct replay ok")
    save(Path(sys.argv[1])/"motive_order.csv",forced_order())
