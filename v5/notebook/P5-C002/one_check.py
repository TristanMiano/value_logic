"""Compare choices of a single verification in finite markets. Codex (GPT-6)."""
import os
for key in ["OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"]:
    os.environ[key] = "1"
import math
from functools import lru_cache
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components,shortest_path
from scipy.optimize import brentq
from scipy.stats import poisson


def economics(t,c):
    b=brentq(lambda s: s+math.exp(-t*s)-1,1e-5,1.)
    g=2*b*math.log(2)/c
    q=brentq(lambda x: math.atanh(x)/x-g,1e-5,1.-1e-12) if g>1 else 0.
    j=((1+q)*math.log(1+q)+(1-q)*math.log(1-q))/(2*math.log(2))
    print("t, B, B^2, cost/bit, bias, bits, gross, net, disagreement",
          np.round([t,b,b*b,c,q,j,b*q*q,b*q*q-c*j,b*q],7))


@lru_cache(None)
def states(n):
    # Remove the global reversal.
    return 1-2*((np.arange(1<<(n-1))[:,None]>>np.arange(n))&1).astype(float)


def posterior(i,j,y,w,n):
    x=states(n)
    W=np.zeros((n,n))
    np.add.at(W,(i,j),y)
    score=np.sum((x@W)*x,axis=1)*math.atanh(w)
    p=np.exp(score-score.max())
    p/=p.sum()
    return x.T@(p[:,None]*x)


def capped_graph(i,j,keep,n,cap):
    # Buy all internal comparisons in the small group, refuse every crossing,
    # cap traffic in the rest, otherwise use balanced optimal purchasing.
    s=math.floor(n/math.log(n))
    small=(i<s)&(j<s)
    large=(i>=s)&(j>=s)
    active=small|(large&keep)
    degree=[0]*n
    for k in np.flatnonzero(active&large):
        a,b=int(i[k]),int(j[k])
        if degree[a]>=cap or degree[b]>=cap:
            active[k]=False
        else:
            degree[a]+=1
            degree[b]+=1
    assert max(degree)<=cap
    return active


def sample(n,t,w,b,cap=None):
    rng=np.random.default_rng([9205,n,int(100*t),int(100*w),b])
    l=int(t*n)
    i=rng.integers(n,size=l)
    j=rng.integers(n-1,size=l)
    j+=j>=i
    # Integrate the independent clients and fees. Exact optimal purchasing
    # gives a half-probability even conditional on signs and earlier contacts.
    base=rng.integers(2,size=l).astype(bool)
    keep=base if cap is None else capped_graph(i,j,base,n,cap)
    i,j=i[keep],j[keep]
    deg=np.bincount(np.r_[i,j],minlength=n)
    edges=csr_matrix((np.ones(len(i)),(i,j)),shape=(n,n))
    if w==1:
        _,cc=connected_components(edges,directed=False)
        count=np.bincount(cc)
        benefit=count[cc]/n
        path=benefit.copy()
    else:
        # Gauge transformation: the posterior R changes by diagonal signs
        # when the planted file is made all +, preserving squared entries.
        y=np.where(rng.random(len(i))<(1+w)/2,1,-1)
        R=posterior(i,j,y,w,n)
        assert np.max(np.abs(R.diagonal()-1))<1e-10
        benefit=(R**2).mean(1)
        dist=shortest_path(edges,directed=False,unweighted=True)
        path=np.mean(w**(2*dist),axis=1)
    pool=deg>=4
    return [benefit.mean(),benefit[pool].mean() if pool.any() else benefit.mean(),
            benefit[deg==deg.max()].mean(),benefit[np.isclose(path,path.max(),
            rtol=0,atol=1e-13)].mean(),path.max(),benefit.max(),
            pool.mean(),(keep!=base).mean(),benefit[deg==deg.max()].max()]


def test(n,t,w,reps,cap=None):
    a=np.array([sample(n,t,w,b,cap) for b in range(reps)])
    print("n,t,w,cap,reps",n,t,w,cap,reps)
    print("random, >=4, max-degree, best path reach, path-only, ideal, pool, changed, best max-degree")
    print("means",np.round(a.mean(0),6))
    gaps=a[:,1:6]-a[:,0:1]
    print("s.e. of gaps to random",np.round(gaps.std(0,ddof=1)/np.sqrt(reps),6))
    print("s.e. path shortfall to ideal",
          round(float((a[:,5]-a[:,3]).std(ddof=1)/np.sqrt(reps)),6))


if __name__=="__main__":
    for t in (1.1,1.5,2.):
        economics(t,.8)
    print("paid degree 10 or above",poisson.sf(9,4),
          "affinity upper",(.61)**5)
    for t in (1.1,1.5,2.):
        test(20000,t,1,32)
    for cap in (3,4):
        test(20000,2.,1,32,cap=cap)
    test(200000,2.,1,16,cap=4)
    for t in (2.,4.):
        test(16,t,.8,160)
