"""Sharp joint construction on finite odds ladders."""
from itertools import product
from math import log2

def trial(l):
    levels=range(-l,l+1)
    v=[(p,q) for p,q in product(levels,repeat=2) if (p-q)%2==0]
    index={x:i for i,x in enumerate(v)}
    n=len(v)
    assert n==2*l*l+2*l+1
    c=[p for p,q in v]
    f=[index[q,p] for p,q in v]
    r=[index[-q,-p] for p,q in v]
    for extra in range(n+1):
        assert len(c)==n+extra
        assert all(c[f[i]]==q and c[r[i]]==-q and c[f[f[i]]]==p and c[r[r[i]]]==p
                   for i,(p,q) in enumerate(v))
        assert sum(c[r[f[i]]]!=-p for i,(p,q) in enumerate(v))==extra
        assert sum(c[f[r[i]]]!=-p for i,(p,q) in enumerate(v))==extra
        if extra==n:
            return n+1
        p,q=v[extra]
        col=[j for j in levels if (j-p)%2==0]
        j=col[(col.index(q)+1)%len(col)]
        c.append(p)
        f.append(index[q,q])
        r.append(index[-j,-j])
        f[index[q,p]]=n+extra
        r[index[-j,-p]]=n+extra

def h(x):
    return -x*log2(x)-(1-x)*log2(1-x) if 0<x<1 else 0.

def info():
    for i,j in product(range(101),repeat=2):
        a,b=i/100,j/100
        table=[[.5-a/2,a/2],[.5-b/2,b/2]]
        direct=sum(p*log2(p/(.5*sum(row[k] for row in table)))
                   for row in table for k,p in enumerate(row) if p>0)
        assert abs(direct-(h((a+b)/2)-.5*(h(a)+h(b))))<1e-12
        if a==0:
            assert direct+1e-12>=b/2
    return 101**2

if __name__=='__main__':
    print(sum(trial(l) for l in range(2,18)),'joint machines')
    print(info(),'binary channels')
