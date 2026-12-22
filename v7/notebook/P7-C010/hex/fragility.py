"""From a real Hex fragment to the strength of a change in scoring."""
from itertools import product
from fractions import Fraction as F
import sys
from pathlib import Path
import numpy as np
from stone import table
from generate import src
from credit import MENU


def law(x):
    a,b,c,r,y,z,u=x
    return int(a*r or b*r or b*u*z or b*y or c*y)


def shifted(x,s):
    return max(law(x),x[s])


def alarm(x):
    return any(law(x)!=law(x[:i]+(1-x[i],)+x[i+1:]) for i in range(len(x)))


def verify(root):
    pts=list(product([0,1],repeat=7))
    assert sum(2*law(x)-1 for x in pts)==32
    resulting=[]
    for f in (lambda x:2*law(x)-1,alarm,lambda x:2*shifted(x,3)-1,
              lambda x:2*shifted(x,1)-1):
        resulting.append([sum(f(x) for x in pts if x[k]) for k in range(7)])
    assert resulting==[[28,40,28,40,40,20,20],[49,48,49,46,46,51,51],
                       [28,40,36,64,48,32,32],[40,64,40,40,40,28,28]]
    with np.load(src(root,100,'test')) as z:
        y=np.unpackbits(z['truth'][1103])
    for state in range(512):
        assert y[state]==law(tuple((state>>j)&1 for j in (1,2,7,3,6,4,0)))
    assert F(3,8)<32*(F(1,32)-F(26,4096))
    print('fragment and threshold checked')


def report(root,tags):
    rows=[]
    for t in tags:
        k={'test':9,'bigger':11,'scattered':9,'new':13}[t]
        base=[]
        for key in range(100,164):
            with np.load(src(root,key,t)) as z:
                base.append(z['targets'][:,:,[MENU.index('coin'),MENU.index('alarm')]])
        c,a=(np.concatenate(base)*(1<<(k-1))).transpose(2,0,1)
        assert np.all(c==np.rint(c)) and np.all(a==np.rint(a))
        c,a=c.astype(int),a.astype(int)
        best=c.max(1,keepdims=True)
        diff=best-c
        for s in (1,-1):
            pref=s*a
            bonus=pref-np.where(diff==0,pref,-10**8).max(1,keepdims=True)
            yes=bonus>0
            ix=np.argmin(np.where(yes,diff/np.where(yes,bonus,1),np.inf))
            rho=F(int(diff.ravel()[ix]),int(bonus.ravel()[ix]))
            for q in (F(1,4),F(1,2),F(1),F(7,4),F(4)):
                extra=bonus*q.numerator-diff*q.denominator
                req=(extra>0).any(1)
                rows.append(dict(law=t,coefficient=s*float(q),n=len(c),
                     first_threshold=str(rho),split_tie=int(((bonus<0)&(diff==0)).any(1).sum()),
                     forced=int(req.sum()),share=req.mean()))
    table(root,('new_' if 'new' in tags else '')+'change',rows)


if __name__=='__main__':
    root=Path(sys.argv[1])
    verify(root)
    report(root,sys.argv[2].split(','))
