"""Exact costs of paid teaching choices reconstructed from outcome strings."""
from fractions import Fraction as F
from itertools import product
from collections import defaultdict
from functools import lru_cache
import math


def likelihood(s,mode):
    law=defaultdict(F)
    for z in product([-1,1],repeat=3):
        c=math.prod(z)
        t=s*c
        for w in [-1,1]:
            y=int(min(z)==1) if mode=='B' else int(c*w==1)
            law[t,y]+=F(1,8)*(F(3,4) if w==1 else F(1,4))
    assert sum(law.values())==1
    return law


@lru_cache(None)
def branch(x,mode):
    a,b=likelihood(1,mode),likelihood(-1,mode)
    p=(1+x)/2
    out=defaultdict(F)
    for pair in set(a)|set(b):
        mass=p*a[pair]+(1-p)*b[pair]
        if mass:
            out[abs(2*p*a[pair]/mass-1)]+=mass
    assert sum(out.values())==1
    return out


def posterior(x):
    # Evaluate two future contracts, independent fee uniform on [0,1].
    # Baseline includes all opportunities even before using the tag.
    total=F(0)
    for sign in (-1,1):
        for gate in ('parity','all'):
            p=F(0)
            for z in product([-1,1],repeat=3):
                y=int(math.prod(z)==1) if gate=='parity' else int(min(z)==1)
                p+=F(y,8)*(1+x*sign*math.prod(z))
            total+=p**2/8
    return total


@lru_cache(None)
def bids(x,c,n):
    V={'stop':posterior(x)}
    if n>0:
        for a in 'AB':
            V[a]=sum(m*max(bids(y,c,n-1).values()) for y,m in branch(x,a).items())-c
    return V


def run():
    W=F(17,256)
    for j in range(101):
        x=F(j,100)
        assert posterior(x)-posterior(F(0))==W*x*x
        a={k:sum(w*y*y for y,w in branch(x,k).items())-x*x for k in 'AB'}
        b={k:sum(w*y for y,w in branch(x,k).items())-x for k in 'AB'}
        if x<1:
            assert (a['A']>a['B'])==(x*x<F(7,13))
            assert (b['A']>b['B'])==(x<F(3,7))
            assert a['A']==(1-x*x)**2/(4-x*x)
            assert a['B']==(1-x*x)*(7-x*x)/(49-x*x)
        if j in [0,50,80,100]:
            print('prior',x,'gain uniform',*[round(float(W*d),7) for d in a.values()],
                 'gain guess',*[round(float(d/2),7) for d in b.values()])
    c=F(1,100)
    for x in [F(1,2),F(0),F(4,5)]:
        for horizon in [1,2]:
            values=bids(x,c,horizon)
            print(x,horizon,max(values,key=values.get),
                  {k:(str(v-values['stop']),round(float(v-values['stop']),7)) for k,v in values.items()})
    print('new beliefs',branch(F(1,2),'A'))


if __name__=='__main__':
    run()
