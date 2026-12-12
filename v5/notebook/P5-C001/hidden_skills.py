"""P5-C001. Check Theorem 49 in original grade and fee units."""
import numpy as np
from numpy.linalg import norm, svd


def partitions(names):
    incidence = np.eye(max(names)+1)[names]
    return (incidence/incidence.sum(0)) @ incidence.T


def gain(K, names):
    # Integrate the margin over the fees each coarse policy accepts.
    labels = np.asarray(names)
    subtotal = 0.
    for orientation in (-1, 1):
        prices = .5 - orientation*K
        assert prices.min() > 0 and prices.max() < 1
        for a in np.unique(labels):
            for b in np.unique(labels):
                cells = prices[np.ix_(labels == a, labels == b)]
                coarse = cells.mean()
                subtotal += (.5*cells**2 - (cells*coarse - .5*coarse**2)).sum()
    return subtotal/(2*K.size)


def audit(X, Y, names):
    # Unscaled task coefficients on independent fair signs.
    n, m = len(X), len(Y)
    assert np.max(np.abs(X).sum(1)) <= .5
    assert np.max(np.abs(Y).sum(1)) <= .5
    K, J = X @ X.T, Y @ Y.T
    P = partitions(names)
    s = K.mean()
    t, h = K.diagonal().mean()-s, J.diagonal().mean()-J.mean()
    d = K.diagonal().mean()-(P*K).sum()/n
    B = (X-X.mean(0)) @ (Y-Y.mean(0)).T/np.sqrt(n*m)
    assert norm(P@B-B) < 1e-12
    L, v, _ = svd(B, full_matrices=False)
    nu = v.sum()
    delta = t-nu**2/h if h > 1e-14 else t
    assert -1e-12 <= d <= delta+1e-12
    if h > 1e-14:
        U = (X-X.mean(0)) @ (X-X.mean(0)).T/n
        assert norm(U-(nu/h)*(L*v)@L.T, ord="nuc")**2 <= t*delta + 1e-12
    lo = d*d/(2*(n-len(set(names))))
    hi = d*(s+delta)-d*d/2
    actual = gain(K, names)
    assert lo-1e-12 <= actual <= hi+1e-12 <= s*delta+delta**2/2+2e-12
    return np.array([s, t, h, nu, d, delta]), X @ Y.T, [lo, actual, hi]


def endpoints():
    e = np.ones(4)/2
    v = np.array([1., 1., -1., -1.])/2
    u = np.array([1., -1., 0., 0.])/np.sqrt(2)
    w = np.array([0., 0., 1., -1.])/np.sqrt(2)
    names = [0, 0, 1, 1]
    split = [0, 2, 1, 1]
    for s in (0., .01):
        for d in (0., .01, .03):
            Y = np.zeros((2, 5))
            Y[:, 0] = [.2, -.2]
            high = np.zeros((4, 5))
            high[:, 0] = .2*v
            high[:, 1] = 2*(np.sqrt(s)*e+np.sqrt(.03-d)*v+np.sqrt(d)*u)
            low = 2*np.column_stack([.1*v, np.sqrt(s)*e, np.sqrt(.03-d)*v,
                                     np.sqrt(d/2)*u, np.sqrt(d/2)*w])
            # Lower the overall scale when a row would exceed the grade bound.
            scale = min(1., .5/max(np.abs(Z).sum(1).max() for Z in (high, low)))
            low, high, Y = [Z*scale for Z in (low, high, Y)]
            a, cross1, (lower, g1, _) = audit(low, Y, names)
            b, cross2, (_, g2, upper) = audit(high, Y, names)
            assert norm(a-b)+norm(cross1-cross2) < 1e-12
            assert abs(g1-lower)+abs(g2-upper) < 1e-12
            assert abs(gain(high @ high.T, split)) < 1e-12
            print("s t h nu d delta", a.round(7),
                  "gains per 1000", np.round(np.array([g1, g2])*1000, 7))
            if s == d == .01:
                assert scale == 1
                assert abs(g1-.000025)+abs(g2-.00035) < 1e-12


def random_cases():
    rng = np.random.default_rng(54245)
    for z in range(1024):
        n, m = rng.integers(4, 14, size=2)
        k = rng.integers(2, min(n, 6))
        names = rng.permutation(np.arange(n) % k)
        r, r1, r2 = rng.integers(0, 6, size=3)
        X, Y = rng.normal(size=(n, r+r1+r2+1)), rng.normal(size=(m, r+r1+r2+1))
        X[:, :r] = partitions(names) @ X[:, :r]
        X[:, r+r1:] = 0
        Y[:, r:r+r1] = 0
        if z % 5 == 0:
            X -= X.mean(0)
        if z % 7 == 0:
            Y[:] = 0
        for Q in (X, Y):
            Q *= .48/max(1, np.abs(Q).sum(1).max())
        audit(X, Y, names)
    print("Unrelated and partially shared sectors checked:", z+1)


if __name__ == "__main__":
    endpoints()
    random_cases()
