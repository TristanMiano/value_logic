"""Agreement routes. P5-C002, Codex (GPT-6)."""
from fractions import Fraction
from itertools import combinations
from math import comb, exp, expm1, log1p, log
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq


def exact(d,n):
    a = Fraction(0)
    h = Fraction(0)
    for j in range(1,n+1):
        for i in range((j-1)*d+1,j*d+1):
            h += Fraction(1,i)
        a += (-1)**(j+1)*comb(n,j)*h
    return a*n*d


def time(d,n,x):
    """Direct comparison, mean time until the two ends are connected,
    in units normalized to total arrival rate 1 before the purchase filter."""
    a = (1-x)/(d*n)
    def y(z):
        v = -expm1(-z)
        if v>=1.:
            return 0.
        return exp(-x*z/a+n*log1p(-(v**d)))
    return quad(y,0,40,epsabs=1e-12,epsrel=1e-12)[0]/a


def enumeration(d,n,x):
    # Independent check by integrating every disconnected subgraph in time.
    # Suitable only for small graphs. Rate zero for the direct edge is allowed.
    edges = [(0,1)]
    for j in range(n):
        mid = list(range(2+j*(d-1),2+(j+1)*(d-1)))
        edges.extend(zip([0]+mid,mid+[1]))
    m = len(edges)
    p = np.r_[x,np.full(m-1,(1-x)/(d*n))]
    out = np.zeros(m)
    for mask in range(1<<(m-1)):
        occupied = [(mask>>j)&1 for j in range(m-1)]
        r = sum(occupied)
        for central in [0,1]:
            if central and x==0.:
                continue
            S = np.asarray([central]+occupied)
            leaves = np.arange(2+n*(d-1))
            for (u,v),add in zip(edges,S):
                if add:
                    leaves[leaves==leaves[u]] = leaves[v]
            gap = np.array([leaves[u]!=leaves[v] for u,v in edges])
            if not gap.any():
                continue
            integral = sum((-1)**(a+b)*comb(r,a)/
                           ((m-1-r+a)*p[1]+(1-central+b)*p[0])
                           for a in range(r+1) for b in range(central+1))
            out += integral*gap
    expected = time(d,n,x)
    rank = n*(d-1)+1
    np.testing.assert_allclose(out[0],expected,atol=1e-8)
    np.testing.assert_allclose(out[1:],(rank-x*expected)/(1-x),atol=1e-8)


def table(d,n):
    k = n*(d-1)+1
    start = time(d,n,0)
    if d<=16:
        assert abs(float(exact(d,n))-start)<1e-8
    if start>k:
        best = brentq(lambda x: time(d,n,x)-k,0,2/k,xtol=1e-15)
    else:
        best = 0.
    uniform = 1/(d*n+1)
    def ratio(x):
        v = time(d,n,x)/k
        return max(v,(1-v*x)/(1-x))
    assert ratio(best)<1+1e-9
    x = uniform
    for i in range(1,501):
        x = x*time(d,n,x)/k
        if ratio(x)<1+1e-6:
            break
    assert ratio(x)<1.00001
    det = max(0., (1/k-1/d**2)/(1-1/d**2))
    print(d,n,k,"optimal direct %.9g"%best, "uniform %.7f"%ratio(uniform),
          "det %.7f"%ratio(det),"steps",i,"worst optimum",k/4)
    if d*n<=12:
        for t in [0,.1,uniform,best]:
            enumeration(d,n,t)
    if n==d+1:
        print("with attached clique: edges", d*n+1+k*(k+1)//2,
              "uniform vs optimal %.5f"%(ratio(uniform)*(d*n+1+k*(k+1)//2)/(2*(d*n+1))))


def main():
    for d in [2,3,4,8,16,32,64,128,256]:
        table(d,d+1)
    table(2,4)
    for n in [4,10,100]:
        print("tree",n,"mean", (n-1)/4,
              "worst", (n-1)*sum(1/i for i in range(1,n))/4,
              "adaptive tree", n/8,"adaptive complete",(2*n-1)/12)
    # Verify the payment identity for a log-odds-uniform fee directly.
    checks = 0
    for a in [.01,.1,.25]:
        z = 2*log((1-a)/a)
        def income(s):
            return quad(lambda t:(s-t)/(t*(1-t)*z),a,s)[0]
        def h(s):
            return -s*log(s)-(1-s)*log(1-s)
        for u,v in combinations(np.linspace(a,1-a,9),2):
            for q in [.2,.5,.9]:
                x = (1-q)*u+q*v
                gain = (1-q)*income(u)+q*income(v)-income(x)
                assert abs(gain*z-(h(x)-(1-q)*h(u)-q*h(v)))<1e-10
                checks += 1
    print(checks,"fee checks")


if __name__=="__main__":
    main()
