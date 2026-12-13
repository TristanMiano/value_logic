"""Independent checks of the categorical archive certificate, T219--T223."""
from fractions import Fraction as F
from itertools import product
from math import log

import numpy as np
from scipy.special import rel_entr


def log_bounds(x):
    t = F(x-1, x+1)
    lo = 2 * sum(t**i/i for i in range(1, 40, 2))
    return lo, lo + 2*t**41 / (41*(1-t*t))


def certificate():
    (a, b), (c, d) = map(log_bounds, (2, 3))
    S = F(5, 96)
    low, high = 7*c/4-8*b/3, 7*d/4-8*a/3
    assert F(1424, 1000) < low/S <= high/S < F(1425, 1000)
    g = 3/(4*d)*(2*a*S/high+F(1, 2))
    h = 3/(4*c)*(2*b*S/low+F(1, 2))
    assert F(1005, 1000) < g <= h < F(1006, 1000)
    print('strict bounds', float(low/S), float(g), 'rate', float(low/b))
    # Directly enumerate matches and check named frequencies for T221.
    hi = [F(3, 4), F(1, 8), F(1, 8)]
    lo = [F(1, 4), F(3, 8), F(3, 8)]
    mu = [(hi, F(1, 6)), (lo, F(5, 6))]
    assert all(sum(w*t[i] for t, w in mu) == F(1, 3) for i in range(3))
    for shift in range(3):
        gain = 0
        for (x, w), (y, v) in product(mu, repeat=2):
            p = sum(x[i]*y[(i+shift) % 3] for i in range(3))
            gain += w*v*(p-F(1, 3))**2
        assert gain == S*S / (4 if shift else 1)
    assert sum(w*(t[i]-F(1, 3))**2 for i in range(3) for t, w in mu) == S
    # Biased binary T219. Same sign retained, opposite sign incompatible.
    mu = [(F(1, 8), F(5, 6)), (F(7, 8), F(1, 6))]
    p = F(1, 4)
    assert sum(w*t for t, w in mu) == p
    assert sum(w*(t-p)**2 for t, w in mu) == F(5, 64)
    assert all(2*p-t != z for (t, _), (z, _) in product(mu, repeat=2))


def potts(d):
    return (d-1)*log(d-1)/(d-2) if d > 2 else 1.


def h(q):
    return -q*log(q) - (1-q)*log(1-q)


def check_full(d, q, count):
    """Generate actual channels, including asymmetric interior signals."""
    p, c = 1/d, potts(d)
    r = h(p)-h(q)
    S = d/(d-1)*(p*(1-p)-q*(1-q))
    deriv = d/(d-1)*(1-2*q)/log((1-q)/q)
    assert r/S < d/2 and potts(d-1)*deriv*(c*S/r+1/(d-1)) > 1
    rng = np.random.default_rng(448343+d)
    # Force the mean exactly by generating row-stochastic channels.
    J = rng.gamma(rng.uniform(.1, .9, (count, 1, 1)), 1, (count, d, d+2))
    J *= p/J.sum(2, keepdims=True)
    w = J.sum(1)
    M = J/w[:, None, :]
    X = M-p
    assert np.max(abs((X*w[:, None, :]).sum(2))) < 1e-13
    info = rel_entr(J, p*w[:, None, :]).sum((1, 2))
    # Mix with the uninformative experiment as needed.
    w = w*np.minimum(1, r/info)[:, None]
    C = (X*w[:, None, :]) @ X.transpose(0, 2, 1)
    T = np.trace(C, axis1=1, axis2=2)
    M3 = (X**3*w[:, None, :]).sum((1, 2))
    pair = (C*C).sum((1, 2))
    assert (T*c <= r+1e-12).all() and (pair <= S*S+1e-12).all()
    assert (d*T/2-d*d*M3/6 <= r+1e-12).all()
    xi2 = X*X*d/(d-1)
    length2 = (X*X).sum(1, keepdims=True)
    s = (xi2*w[:, None, :]).sum(2)
    A = ((length2-xi2)*w[:, None, :]/(1-M)).sum(2)
    B = ((1-M)*(xi2+length2)*w[:, None, :]).sum(2)
    assert (s <= S-potts(d-1)*deriv*A+1e-12).all()
    assert (pair[:, None] <= s*s+A*B+1e-12).all()
    assert np.max(abs(B.sum(1)-d*T+d/(d-1)*M3)) < 1e-12
    print('random feasible designs', d, count, 'best fraction', max(pair)/S**2)


def phase(d):
    c, ell = potts(d), (d-2)**2/(d*(d-1))
    A = (d/2-c)/(ell*c**3)
    B = (d-2)/(d-1)/c**2
    threshold = B/(B+A/d)
    e = (np.eye(d)-1/d)*(d/(d-1))**.5
    for alpha in (np.eye(d)[-1], np.ones(d)/d, np.arange(d)/sum(range(d))):
        center = alpha @ e
        a2 = center @ center
        for t in (.00001, .0001):
            # Use the exact equality points for the tail and balance the mean.
            X = np.vstack([ell**.5*e, -t/(1-t)*ell**.5*center])
            w = np.r_[t*alpha, 1-t]
            assert max(abs(w@X)) < 1e-14
            C = (X.T*w)@X
            # The common signal has mass 1-t. Evaluate divergence without
            # first-order cancellation using a log1p expansion.
            u = X[-1]*d
            gap = sum(((1+u)*np.log1p(u)-u)/d)
            r = t*c*ell + (1-t)*gap
            for g in (0, threshold*.8, threshold, (1+threshold)/2, 1):
                obj = (1-g)*(C*C).sum()+g*np.trace(C)/d
                lead = (obj-g*r/(d*c))/r**2
                expect = (1-g)/((d-1)*c*c) + a2*((1-g)*B-g*A/d)
                assert abs(lead-expect) < .001
    print('categories', d, 'critical share', threshold, 'lower adoption rate', c*ell/(d-1)/log(2))


if __name__ == '__main__':
    certificate()
    for d in (3, 4, 8, 16):
        check_full(d, 1/4 if d == 3 else .99/d, 4096)
        phase(d)
