"""Detect the tie-mass term with high-mean nonmonotone programs.
Codex (GPT-6), P7-C003."""
from pathlib import Path
from numba import njit
import sys
import numpy as np
from cards import literal,G,rank_weights
from random_rules import score,compare
from measure import table


def main(work):
    rng=np.random.default_rng(368474)
    result=[]
    for k in range(32):
        # Both tend to help, with different private costs.
        P=np.zeros((2,17))
        P[1,:]=1.
        P[:,rng.integers(0,17)]=1.-P[:,rng.integers(0,17)]
        Q=np.zeros_like(P)
        Q[1,5:]=1.
        Q[0,12:]=1.
        j=rng.integers(0,17)
        Q[:,j]=1.-Q[:,j]
        u,w=score(P)
        t,v=score(Q)
        n=300000
        duel,seen=compare(6234+k,P,Q,n)
        expected=.5+(w-v)*.5+(.5+2*w*v)*(u-t)
        wrong=.5+(w-v+u-t)*.5
        local=.5+(u-w-t+v)*.5
        z=lambda a,b:(a-b)/np.sqrt(b*(1.-b)/n)
        assert max(abs(z(seen,expected)),abs(z(duel,local)))<5.
        result.append(dict(job=k,expected=expected,obs=seen,additive=wrong,
            corrected=z(seen,expected),previous=z(seen,wrong),local=z(duel,local)))
    table(work,'rank_check',result)
    samples=[]
    for j in range(32):
        y=rng.uniform(-.15,1.,(12,4))
        p=rng.random()
        n=500000
        oracle=2.*rank_weights(y,G,p)/len(y)
        u=(1.-y*y)/4
        w=.5*(G*y+(1.-G)*y.mean(axis=0))
        m=.5+(w[:,None,:]-w[None,:,:])*.5+(
            .5+2*w[:,None,:]*w[None,:,:])*(u[:,None,:]-u[None,:,:])
        prob=m.mean(axis=1)@np.array([(1.-p)/3.]*3+[p])*2./len(y)
        assert np.allclose(oracle,prob,atol=1.e-13,rtol=0.)
        observed=count(852419+j,y,p,n)/n
        dev=(observed-prob)/np.sqrt(prob*(1.-prob)/n)
        assert np.max(np.abs(dev))<5.5
        samples.append(dict(k=j,largest=abs(dev).max(),rms=np.sqrt((dev**2).mean())))
    table(work,'seat_check',samples)


@njit
def count(seed,y,p,n):
    np.random.seed(seed)
    z=np.zeros(len(y))
    for i in range(n):
        z[literal(y,G,p,1.)]+=1.
    return z


if __name__=='__main__':
    main(Path(sys.argv[1]))
