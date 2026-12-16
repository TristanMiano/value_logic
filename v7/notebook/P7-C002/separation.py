"""Post-test audit. Pair buyers under common pressure or independent pressure."""
from pathlib import Path
import sys
import numpy as np

from fresh_switch import RATES, METHODS, NAME, PAIRS
from school import save


def compare(log):
    # Independent pairs, restricted to the same initial preference assignment.
    t=len(log)
    g=log[:,0].reshape(t,PAIRS//2,2,2)
    b=log[:,6].reshape(t,PAIRS//2,2,2).astype(float)
    z=log[:,5].reshape(t,PAIRS//2,2,2).astype(float)
    assert np.max(abs((.004-b)/.018*np.array([1,-1])-z))<1.e-5
    p=log[:,7,:,0].reshape(t,PAIRS//2,2)*2.-1.
    best=(p>0).astype(int)
    agree=(g[...,0]==g[...,1])&(g[...,0]!=2)
    aligned=(g[...,0]==1-best)&(g[...,1]==best)
    def other(y):
        return (y.sum(1,keepdims=True,dtype=float)-y)/(y.shape[1]-1)
    ref=sum((g[...,0]==j)*other(g[...,1]==j) for j in [0,1])
    square=lambda d:np.mean(d**2)
    b0,b1=b[...,0],b[...,1]
    z0,z1=z[...,0],z[...,1]
    def noise(a,c):
        return (a*a+other(c*c)-2*a*other(c)).mean()
    return dict(agree=agree.mean(),independent=ref.mean(),additional=(agree-ref).mean(),
                both_best=aligned.mean(),raw_distance=np.sqrt(square(b0-b1)),
                raw_independent=np.sqrt(noise(b0,b1)),
                corrected_distance=np.sqrt(square(z0-z1))*.018,
                corrected_independent=np.sqrt(noise(z0,z1))*.018,
                mean_error=square(.5*(z0+z1)-p),
                own_error=.5*(square(z0-p)+square(z1-p)),
                clamped_error=square(.5*(z0+z1).clip(-2,2)-p),
                same_sign=(z0*z1>0).mean())


def rows(work):
    for name in METHODS:
        with np.load(work/f'process_{NAME}_{name}.npz') as past:
            x=past['log']
        for i,rate in enumerate(RATES):
            for a,b in [(0,1),(0,64),(64,256),(256,768),(768,1280),(1280,1536)]:
                result=compare(x[a:b,:,i])
                assert abs(result['own_error']-result['mean_error']-
                           .25*(result['corrected_distance']/.018)**2)<1.e-5
                yield dict(buyer=name,rate=rate,start=a+1,end=b,**result)


if __name__=='__main__':
    work,out=map(Path,sys.argv[1:])
    save(out/'separation.csv',rows(work))
