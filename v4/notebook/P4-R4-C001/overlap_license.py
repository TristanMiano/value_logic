"""Sharp judge-comparison receipts from interval-valued co-rating agreements."""
from itertools import combinations

import numpy as np
from scipy.optimize import linprog


def closure(n,edges,lower=None,upper=None):
    inf=float("inf")
    dist=np.full((2*n,2*n),inf)
    np.fill_diagonal(dist,0.)
    def edge(i,j,value):
        dist[i,j]=min(dist[i,j],value)
    for i,j,lo,hi in edges:
        edge(n+i,j,hi)
        edge(n+j,i,hi)
        edge(j,n+i,-lo)
        edge(i,n+j,-lo)
    for i in range(n):
        if lower is not None:
            edge(i,n+i,-2.*lower[i])
        if upper is not None:
            edge(n+i,i,2.*upper[i])
    for k in range(2*n):
        dist=np.minimum(dist,dist[:,k,None]+dist[k,None,:])
    if dist.diagonal().min() < -1e-8:
        raise ValueError("incompatible simultaneous intervals")
    return dist


def bound(d,a,b):
    n=len(d)//2
    return min(d[a,b],.5*(d[a,n+a]+d[n+b,b]))


def direct(n,edges,a,b,box):
    rows=[]
    rhs=[]
    for i,j,lo,hi in edges:
        r=np.zeros(n)
        r[[i,j]]=1.
        rows.extend([r,-r])
        rhs.extend([hi,-lo])
    c=np.zeros(n)
    c[a],c[b]=1.,-1.
    res=linprog(c,A_ub=np.array(rows) if rows else None,b_ub=rhs if rhs else None,
                bounds=box,method="highs")
    if res.status==3:
        return float("inf")
    assert res.success
    return -res.fun


def check():
    rng=np.random.default_rng(25577)
    nonpath=0
    for n in (4,6):
        for _ in range(40):
            x=-rng.uniform(.1,2.,size=n)
            edges=[]
            for i,j in combinations(range(n),2):
                if rng.random()<.4:
                    z=x[i]+x[j]
                    edges.append((i,j,z-rng.random()*.2,z+rng.random()*.2))
            lower,upper=np.full(n,-3.),np.zeros(n)
            for box in (True,False):
                d=closure(n,edges,lower if box else None,upper if box else None)
                limits=list(zip(lower,upper)) if box else [(None,None)]*n
                for a,b in combinations(range(n),2):
                    val=bound(d,a,b)
                    actual=direct(n,edges,a,b,limits)
                    assert (np.isinf(val) and np.isinf(actual)) or np.isclose(val,actual)
                    nonpath+=val+1e-10<d[a,b]
    print("80 sparse graphs, with and without physical scales; two separate walks improve",nonpath,"comparisons")


def examples():
    s=np.array([.8,.6,.5,.6,.9,.45])
    edges=[]
    for i,j in ((0,1),(1,2),(2,0),(3,4),(4,5),(5,3)):
        z=np.log(s[i]*s[j])
        edges.append((i,j,z-.02,z+.02))
    d=closure(6,edges)
    assert np.isinf(d[3,0])
    print("disconnected triangles, sharp odds-free skill ratio bounds",
          np.exp(-bound(d,0,3)),np.exp(bound(d,3,0)))
    # Common witness, followed by an informative odd closing edge.
    one=.8*.7
    two=.6*.7
    print("expected accuracy gain before and after closing the overlap triangle",
          .5*(one-two),.5*(one-two)/max(one,two),.5*(one-two)/np.sqrt(one*two/(.8*.6)))
    # Agnostic common-mode inversion leaves every pair agreement unchanged.
    for common in (1.,.8,.5,.3):
        print("probability of ordinary orientation, true gains for .8 and .6 readers",
              common,(2*common-1)*(.8-.6)/2)


if __name__=="__main__":
    check()
    examples()
