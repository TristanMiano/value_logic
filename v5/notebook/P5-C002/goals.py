"""Goal queries and opportunity sets (68–70). P5-C002, Codex (GPT-6)."""
from itertools import product, combinations
from fractions import Fraction as F
from math import exp
import numpy as np
from scipy.linalg import hadamard


def reflected():
    a, b, c, d = [(2,0,2),(1,3,0),(2,1,1),(1,2,1)]
    def value(points, x):
        return max(sum(F(p*r, 4) for p,r in zip(row,x)) for row in points)
    def j(points, x,y):
        return (value(points,x)+value(points,y)-value(points,[i+k for i,k in zip(x,y)]))/2
    A,B = (a,b,c),(a,b,d)
    for r in product(range(3),repeat=3):
        assert value(A,r)==value(B,r)
    for r in product(range(7), repeat=3):
        s = [6-x for x in r]
        assert j(A,r,s)==j(B,r,s)
    r,s = (1,0,0),(1,F(1,2),0)
    assert j(A,r,s)==0 and j(B,r,s)==F(1,16)
    print("Reflection: 27 tested supports, 343 opposed pairs, graded separation",j(B,r,s))


def recover(n, oracle):
    H = hadamard(1<<(n-1).bit_length()).astype(float)
    a = 4*oracle((1+H[:,:n])/2)
    j = np.argmax(a)
    b = 8*oracle((2+H[:,:n]+H[j,:n])/4) - a[j]
    b[j] = a[j]
    return (H.T @ b)[:n]/len(H)


def test_segments():
    rng = np.random.default_rng(702512)
    ratios = []
    for n,eta in product([2,3,5,8,15,18,32,63,70], [0, .0001, .002, .01, .05]):
        for i in range(100):
            def probs():
                return rng.dirichlet(np.ones(n))
            u,v = probs(),probs()
            if i % 20 == 0:
                v = u
            def price(X):
                return np.abs(X@(u-v))/2 + eta*rng.choice([-1,1],size=len(X))
            d = recover(n,price)
            dist = min(np.abs(d-(u-v)).sum(),np.abs(d+(u-v)).sum())
            assert dist <= 28*np.sqrt(2*n)*eta+1e-12
            if eta:
                ratios.append(dist/(eta*np.sqrt(n)))
    print("4500 segments. Maximum observed direction error / (eta sqrt(n))",max(ratios))


def hidden():
    def exposed(r, n):
        return np.sort(r)[n//4:].sum()/n + .25*np.max(r)
    # Compare the deterministic implication in the tail argument and the
    # two prices using all halves for n=8. The asymptotic tail bound is
    # intentionally loose and non-informative at small n.
    n = 8
    halves = np.array(list(combinations(range(n), n//2)))
    for reward in product(range(3),repeat=n):
        r = np.asarray(reward)
        d = r.max()-r
        bound = np.sort(d)[::-1][n//4]
        b = np.minimum(d,bound)
        win = r[halves].mean(axis=1) > exposed(r,n)
        assert np.all(2*b[halves[win]].sum(axis=1) < b.sum()-n*bound/4)
    for S in halves:
        r = np.zeros(n)
        r[S]=1
        assert (exposed(r,n)+exposed(1-r,n)-1)/2==.25
        assert (1+exposed(1-r,n)-1)/2==.375
    n = 1024
    print("6561 rewards, 70 hidden halves. Upper bound per exact query at 1024",3*(n+1)*exp(-n/32))


if __name__=="__main__":
    reflected()
    test_segments()
    hidden()
