"""Test simultaneous and adaptive corrections, sales and approximate competition."""
from itertools import product
from math import log, sqrt

import numpy as np
from scipy.integrate import quad


def prices(rng):
    """Each seller can refuse any offered price if a different bundle suffices.
    Use deterministic buyer choices within tolerance against every deviation.
    """
    n = 5
    X = np.array(list(product([0., 1.], repeat=n)))
    # One weighted-max price contribution per use guarantees submodularity.
    gains = rng.random((n, 8)) / 8
    V = (X[:, :, None]*gains[None, :, :]).max(1).sum(1)
    delta = V[-1] - V[-1-(1 << np.arange(n))[::-1]]
    E = rng.uniform(.0001, .006)
    actual = V+rng.uniform(-E, E, len(X))
    p = (delta+rng.normal(0, E, n)).clip(0)
    A = actual-X@p
    B = rng.choice(np.where(A>=A.max()-E)[0])
    rev = p*X[B]
    # Price forcing purchase against every E-best response.
    force = np.array([p[i]+A[X[:, i]==1].max()-A[X[:, i]==0].max()-E
                      for i in range(n)])
    e = max(E, max(force-rev))
    assert V[-1]-V[B] <= 6*n*e + 1e-12
    assert min(rev-delta)>=-4*e-1e-12 and max(rev-delta)<=(6*n+3)*e+1e-12


def missing(rng):
    # A single cut must work simultaneously on all coarsenings in the test.
    n = 32
    t = np.sort(rng.uniform(0,1,n))
    pri = rng.dirichlet(np.ones(n))
    label = rng.integers(0, 8, n)
    cut = np.arange(n)
    def variance(ids):
        q = np.bincount(ids, weights=pri)
        z = np.bincount(ids, weights=pri*t)
        return pri@(t*t)-np.sum(z*z/np.where(q==0, 1, q))
    gains = []
    for i in range(8):
        ids = label & i
        v = variance(ids)
        gains.append([v-variance(ids*2+(cut>j)) for j in cut])
    gains = np.array(gains)
    assert (gains >= -1e-12).all()
    s = sqrt(max(0, variance(label)))
    assert gains[-1]@np.diff(np.r_[t, 1]) >= sqrt(3)*s**3-1e-12
    assert max(gains.min(0)) >= (4/3)*s**3-1e-12


def extremum(m, b):
    d = 1-m
    lo, hi = b/(d*d+b), m*m/(m*m+b)
    def quantile(x):
        if x<=lo:
            return d
        if x>=hi:
            return -m
        return sqrt(b)*(1-2*x)/(2*sqrt(x*(1-x)))
    def integral(k, x=1):
        return quad(lambda t: quantile(t)**k, 0, x, points=[lo,hi], epsabs=1e-12)[0]
    assert abs(integral(1))<1e-10
    assert abs(integral(2)-b*(1+.5*log(m*d/b)))<1e-10
    for x in [lo, (lo+hi)/2, hi]:
        assert abs(integral(1,x)**2/(x*(1-x)) - b)<1e-9


def trader(rng):
    # Test adversarial propagation as a map (allowing even unrealizable errors).
    t, eps = rng.uniform(), 10**rng.uniform(-7,-2)
    u = (np.arange(1024)+.5)/1024
    safe = np.minimum(np.minimum(u,1-u), abs(t-u)) > 6*eps
    z = t
    for i in range(1, 41):
        q = np.clip(u+(z-u)*4/3, 0, 1)
        err = eps*np.sign(u-t) if i%3 else rng.uniform(-eps,eps,len(q))
        z = np.clip(q+err,0,1)
        assert ((z[safe]>u[safe]) == (t>u[safe])).all()
        far = safe & (abs(t-u)>3*eps+.75**i)
        assert np.all(np.minimum(z[far],1-z[far])<eps+1e-12)


def schedule(rng):
    n = 40
    def law():
        r = rng.dirichlet([1,1,1],n)[:,:2]/4
        w = np.cumprod(np.r_[1,1-r.sum(1)[:-1]])
        return w[:, None]*r
    def price(z):
        w = 1-np.cumsum(np.r_[0,z.sum(1)[:-1]])
        a,b = (z/w[:, None]).T
        return w@(2-3*a-b+a*a+a*b+b*b-a*a*b),w,np.c_[a,b]
    x, y = law(), law()
    cx, w, a = price(x)
    cy, v, b = price(y)
    D = (cx+cy)/2 - price((x+y)/2)[0]
    t = np.minimum(w,v)
    assert np.sum(t[:,None]*(a-b)**2)/16 <= D+1e-11
    assert abs(x.sum(0)-y.sum(0)).max() <= np.sum(t[:,None]*abs(a-b))+1e-11


if __name__ == '__main__':
    rng = np.random.default_rng(282332)
    for m,b in product([.1, .25, .5, .85], [.0001,.01,.05]):
        extremum(m,b)
    for _ in range(512):
        prices(rng)
        missing(rng)
        schedule(rng)
        trader(rng)
    print('checked 12 envelope extrema and 512 pricing, simultaneous, geometry and threshold cases')
