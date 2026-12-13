"""Small independent checks for T235-239. Run with Python 3.11+, NumPy, SciPy."""
from fractions import Fraction as Q
from itertools import combinations
from math import atanh, exp, log, log1p, sqrt
import numpy as np
from scipy.optimize import brentq, minimize_scalar
from scipy.special import softmax, xlogy


def rate(m):
    return ((1+m)*log1p(m) + ((1-m)*log1p(-m) if m < 1 else 0))/(2*log(2))


def and_gain(v, u):
    return ((1+2*v+u*u)**6 - 2*(1+v)**6 + 1)/63


def bound_and():
    # Verify K(R(.26))<4 with integer lower sums for entropy. On [0,.27]
    # the numerator is bounded by the square of a polynomial vanishing at 0.
    upper_log = Q(69315, 100000)
    assert sum(2*Q(1, 3)**k/k for k in range(1, 20, 2)) + 3*Q(1, 3)**21 < upper_log
    b = Q(27, 100)
    assert 2*upper_log*((1+b)**6-1)**2 < 4*63*b*b
    assert and_gain(b, Q(1)) > 4
    # On each remaining interval bound the numerator above on the right
    # with v=.26, and the denominator below on the left.
    step, scale = 2000, 10**15
    for i in range(27*step//100, step):
        power, lower = scale, 0
        for k in range(1, 161):
            power = power*i*i//(step*step)
            lower += power//(2*k*(2*k-1))
        assert and_gain(Q(26, 100), Q(i+1, step))*upper_log < 4*Q(lower, scale)
    # Refinement is numerical. Scan over the whole range before optimizing
    # near the best grid point, as this function can have two local maxima.
    grid = np.linspace(.27, 1, 20001)
    rr = np.array([rate(u) for u in grid])

    def peak(v):
        index = np.argmax(and_gain(v, grid)/rr)
        assert 0 < index < len(grid)-1
        opt = minimize_scalar(lambda u: -and_gain(v, u)/rate(u),
                              bounds=grid[[index-1, index+1]], method="bounded",
                              options={"xatol": 1e-13})
        return opt.x, -opt.fun

    v = brentq(lambda b: peak(b)[1]-4, .26, .27)
    print("six-way", v, rate(v), peak(v), and_gain(.27, 1), and_gain(.27, .27)/rate(.27))
    assert abs(rate(v)-.05013056) < 1e-7


def limits():
    def gap(k):
        x = 4/(5+sqrt(25-16*k))
        return -2*log(x)+5*x+k*(1-x*x)-5
    k = brentq(gap, 0, 25/16)
    x = 4/(5+sqrt(25-16*k))
    assert abs(k-1.5427577644) < 1e-9
    print("critical", k, x, x*x)
    m = brentq(lambda t: 4*rate(t)*log(2)-t*atanh(t), .5, 1-1e-12)
    z = brentq(lambda t: 4*t**3*log(2)-atanh(t), .9, 1-1e-12)
    print("price", m**4/rate(m), rate(m), rate(m)/m**4, "outside at 1", z**4)
    assert abs(z**4-.96438624) < 1e-7
    # Finite Gibbs objective for exact comparisons on a fixed core.
    for omega, expected in [(1.2, 1), (1., 2), (.5, 4), (.05, 40)]:
        r = np.arange(1, 500)
        assert r[np.argmax(np.log(r*(r+1)/2) - omega*r)] == expected


def blocks(d):
    if d == 0:
        yield ()
        return
    for p in blocks(d-1):
        for i in range(len(p)):
            yield p[:i]+(p[i]+(d-1,),)+p[i+1:]
        yield p+((d-1,),)


def comparisons(d):
    ps = list(blocks(d))
    rank = np.array([d-len(p) for p in ps])
    g = np.array([[any(i in b and j in b for b in p) for i,j in combinations(range(d), 2)]
                  for p in ps], dtype=float)
    return ps, rank, g


def thresholds(d, a, ext):
    n = d*(d-1)/2
    stable, joint = [], []
    for m in range(1, d):
        s = m*(m-1)/2
        z = n+(a-1)*s
        stable.append(((d+m-1)/2*(ext/n+(1-ext)/z), m))
        joint.append((1-ext*s/n-(1-ext)*log(z/n, a))/(d-m))
    return min(stable), min(joint)


def enumeration():
    count = 0
    for d in range(2, 7):
        ps, rank, g = comparisons(d)
        n = g.shape[1]
        for a in [1.3, 2, 7, 100]:
            for ext in [0, .10, .33, .8]:
                (floor, _), joint = thresholds(d, a, ext)
                w = ext/n+(1-ext)*softmax(log(a)*g, axis=1)
                # Against every alternative, compute interval of prices
                # at which the announcing school is a best response.
                value = w @ g.T
                gap = value.diagonal()[:, None]-value
                dr = rank[:, None]-rank
                possible = np.where(dr == 0, gap, 0).min(axis=1) >= -1e-12
                ratio = gap/np.where(dr == 0, 1, dr)
                lo = np.maximum(0, np.where(dr < 0, ratio, -np.inf).max(axis=1))
                hi = np.where(dr > 0, ratio, np.inf).min(axis=1)
                assert abs(lo[possible & (rank < d-1) & (lo <= hi+1e-12)].min()-floor) < 1e-10
                score = (w*g).sum(axis=1)
                q = softmax(log(a)*g, axis=1)
                score -= (1-ext)*xlogy(q, n*q).sum(axis=1)/log(a)
                small = rank < d-1
                assert abs(np.min((1-score[small])/(d-1-rank[small]))-joint) < 1e-10
                for j, p in enumerate(ps):
                    sizes = [len(b) for b in p]
                    merge = max((sum(x*y for x,y in combinations(group, 2))/(h-1)
                                 for h in range(2, len(p)+1)
                                 for group in combinations(sizes, h)), default=0)
                    split = min((s/2 for s in sizes if s > 1), default=np.inf)
                    lower, upper = merge*w[j].min(), split*w[j].max()
                    # An empty stability interval can also fail a same-rank comparison.
                    assert (lower <= upper+1e-12) == bool(possible[j] and lo[j] <= hi[j]+1e-12)
                    if lower <= upper+1e-12:
                        assert abs(lower-lo[j]) < 1e-10
                        assert np.isclose(upper, hi[j])
                    count += 1
    print("price intervals", count, "ten professions", thresholds(10, 100, .10))
    assert thresholds(10, 100, .10)[0][1] == 6


def adjustment():
    ps, rank, g = comparisons(6)
    # Initialize one 3-block with a history of good service. External
    # appointments make this service expand, then leave the school.
    beta, price = log(20), .10
    v = g[ps.index(((0, 1, 2), (3,), (4,), (5,)))].copy()
    for ext in [0., .85, 0.]:
        last = -np.inf
        for _ in range(120):
            q = softmax(beta*v)
            profit = g @ ((1-ext)*q+ext/len(q))-price*rank
            j = np.argmax(profit)
            value = profit[j]-(1-ext)*xlogy(q, q*len(q)).sum()/beta
            assert value >= last-1e-12
            last = value
            v = .75*v+.25*g[j]
        print("outside demand", ext, "school", ps[j], "gain spread", np.ptp(v))
    assert rank[j] == 5
    for t in (0, 1, 4, 32):
        learned = .75**t
        assert np.isclose(log(softmax([beta*learned, 0])[0] /
                              softmax([beta*learned, 0])[1])/beta, learned)


if __name__ == "__main__":
    bound_and()
    limits()
    enumeration()
    adjustment()
