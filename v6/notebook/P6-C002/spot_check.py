"""Finite decision costs of learning an unknown local convention from rewards."""
import numpy as np
from scipy.stats import binom
from functools import lru_cache
from itertools import product
THETA=.8
CONTEXTS=100


def table(m=6):
    for mode in ('parity','and','one'):
        cells={0:[],1:[]}
        for x in product([-1,1],repeat=m):
            c=int(np.prod(x))
            y={'and':min(x)>0,'parity':c>0,'one':x[0]>0}[mode]
            cells[int(y)].append(c)
        w=[np.mean(cells[t]) for t in (0,1)]
        freq=[len(cells[t])/2**m for t in (0,1)]
        I=np.dot(freq,np.square(w))
        assert np.isclose(I,{'parity':1,'and':1/(2**m-1),'one':0}[mode])
        print(mode,'reward frequencies',freq,'posterior means',w,'I',round(I,8))


@lru_cache(None)
def dist(n,p):
    y=np.arange(n+1)
    return 2*y-n,binom.pmf(y,n,p)


def fixed(n,m,chosen):
    # Grade tag T and sign code. Given recorded reward Y, the count of
    # positive tags for that outcome is binomial. Code + assumed true by
    # symmetry. Compare with likelihood ratio computed directly under code -.
    reward=.5 if chosen=='parity' else 1/2**m
    sign1=THETA
    sign0=-THETA*reward/(1-reward)
    n_yes,pr=dist(n,reward)
    residual=denom=0.
    for i,w in enumerate(pr):
        if w<1.e-19:
            continue
        e,a=dist(i,(1+sign1)/2)
        f,b=dist(n-i,(1+sign0)/2)
        post=np.tanh(e[:,None]*np.arctanh(sign1)+f[None,:]*np.arctanh(sign0))
        mass=a[:,None]*b[None,:]
        residual+=w*np.sum(mass*(1-post**2))
        denom+=w*np.sum(mass*(1-post)**2)
    # Under either true code, mean squared error with the posterior mean
    # equals posterior variance averaged over the symmetric experiment.
    assert abs(residual-denom)<2.e-11
    return residual


def passive(r,n):
    return float(binom.pmf(np.arange(len(r)),n,1/CONTEXTS)@r)


def threshold(r):
    lo=0
    hi=CONTEXTS
    while passive(r,hi)>.5:
        hi*=2
    while hi-lo>1:
        mid=(lo+hi)//2
        if passive(r,mid)>.5:
            lo=mid
        else:
            hi=mid
    tail=binom.sf(len(r)-1,hi,1/CONTEXTS)
    assert tail<1.e-12 and passive(r,hi)+tail<.5<passive(r,lo)
    return hi


def main():
    table()
    for name,nmax in [('parity',70),('and',218)]:
        r=np.array([fixed(j,6,name) for j in range(nmax+1)])
        assert np.all(np.diff(r)<1.e-12)
        j=np.where(r<.5)[0][0]
        assert r[j-1]>.5
        n=threshold(r)
        print(name,'per context',j,'residual before and at crossing',r[j-1:j+1])
        print(name,'passive',n,'before and at',passive(r,n-1),passive(r,n),
              'tail',binom.sf(nmax,n,1/CONTEXTS))
        print(name,'residual at 100, 1000',passive(r,100),passive(r,1000))


if __name__=='__main__':
    main()
