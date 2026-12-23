"""Least squares directly with uncentered monomials. No neural code. Codex (GPT-6)."""
from itertools import combinations,product
from math import comb
from pathlib import Path
import numpy as np

def design(n,d):
    x=np.array(list(product([0.,1.],repeat=n)))
    terms=[ix for j in range(d+1) for ix in combinations(range(n),j)]
    a=np.column_stack([x[:,ix].prod(axis=1) for ix in terms])
    return x,a

def score(y,m,w):
    s=np.sqrt(w)
    return m@np.linalg.lstsq(m*s[:,None],y*s,rcond=1e-13)[0]

def verify(n):
    r=np.random.default_rng(134301+n)
    px=r.uniform(.1,.9,size=n)
    groups=[(r.random(n)>.4,r.uniform(.1,.9)) for _ in range(n)]
    for d in range(n+1):
        x,z=design(n,d)
        w=np.where(x,px,1-px).prod(axis=1)
        true=np.full(len(x),.15)
        pred=np.full(n+1,.15)
        marginal=np.zeros(n)
        for mask,a in groups:
            count=x@mask
            true+=a*(count>0)
            pred[0]+=a*(w@(count>d))
            for i in np.flatnonzero(mask):
                marginal[i]+=a*(w@((count-x[:,i])<d))
        fit=score(true,z,w)
        assert abs(fit[0]-pred[0])<1e-7
        assert np.max(abs(fit[2**np.arange(n)[::-1]]-fit[0]-marginal))<1e-7
        if d<n:
            # All uses required, a negative contrast for odd degree.
            assert abs(score(x.prod(axis=1),z,w)[0]-(-1)**d*comb(n-1,d)*px.prod())<1e-7
        p=2**(-n)
        D=z.shape[1]
        y=.8*(x.sum(axis=1)>0)
        w=np.full(len(y),p)
        fit=score(y,z,w)
        force=score(y,z[:,1:],w)
        v=.8*(1-p*D)
        assert abs(fit[0]-v)<1e-7
        assert np.min(force)>-1e-7 and np.max(force)<1.6000001
        delta=(((force-y)**2-(fit-y)**2)@w)
        assert abs(delta-v*v/D)<1e-7
        for b in (0.,.4):
            y[0]=b
            for empty in (p,.01,.0625,.5):
                w=np.where(x.sum(axis=1)==0,empty,(1-empty)/(2**n-1))
                fit=score(y,z,w)
                h=empty/(empty+(1-empty)*(1/D-p)/(1-p))
                assert abs(fit[0]-(.8-(.8-b)*h))<1e-7

if __name__=='__main__':
    for n in range(1,9):
        verify(n)
    print("All 44 roster and degree pairs verified")
