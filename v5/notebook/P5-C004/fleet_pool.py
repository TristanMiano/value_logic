"""Exact moment certificates for changing verification rights and pooling."""
from fractions import Fraction as Q
from math import factorial
import sys

from fleet_class import data, centered, UNIT, N, gain
from fleet_proof import sqrt_up


def above(x, cut):
    rows = sum(sum(v*v for v in z) for z in x)
    a = [[cut*rows*(i == j)-sum(z[i]*z[j] for z in x) for j in range(3)]
         for i in range(3)]
    for k in range(3):
        assert a[k][k] > 0
        for i in range(k+1, 3):
            for j in range(k+1, 3):
                a[i][j] -= a[i][k]*a[k][j]/a[k][k]


def verify(archive=None):
    assert __debug__
    p, y = data(archive)
    y = [v-sum(y)/N for v in y]
    x = [[Q(v, UNIT*N) for v in z] for z in centered(p)]
    s = Q(sum(v*v for z in x for v in z), N)
    t = sum(v*v for v in y)/N
    above(x, Q(88, 100))
    assert all(sum(v*v for v in z) < s*Q(241, 100)**2 for z in x)
    assert 6**7 > 2**18 and (Q(241, 100)*7/6)**2*5/18 < Q(11, 5)
    assert Q(11547, 10000)**2 < Q(4, 3) and Q(9624, 10000)**2 > Q(9261, 10000)
    assert Q(11547-9624, 10000)**2*s/(3*t*Q(5, 1000)**2) > Q(86, 1000)
    # Use an odd Taylor truncation for the exponential, then atanh for log.
    dot = [Q(69, 10)*sum(z) for z in x]
    u = sum(sum(v**j/factorial(j) for j in range(14)) for v in dot)/N
    r = (u-1)/(u+1)
    assert 0 < r < 1
    log_lb = 2*sum(r**j/j for j in range(1, 18, 2))
    lb = 4*Q(693, 1000)*log_lb/(3*s*Q(69, 10)**2)
    print("exp average lower", float(u), "lower price", float(lb))
    assert lb > Q(1425, 1000)
    a = Q(5, 1000)
    w = [[v+a*f for v in z] for f, z in zip(y, x)]
    assert all(sum(v*v for v in z) <= s*Q(168, 100)**2 for z in w)
    above(w, Q(3528, 10000)*s*N/sum(v*v for z in w for v in z))
    scale = 3*a*sqrt_up(t)/s
    print("upper multiplier", float(scale))
    assert scale < Q(1144, 100)
    g = gain(p, [sum(z) >= 3750 for z in p])
    b = Q(56, N)
    price = Q(2, 5)
    huff = (2-(1-b)**2+b)/2
    print("thresholds individually, jointly by pair", float(price/g), float(price*huff/g))
    assert price*huff/g < Q(55, 100) < price/g


if __name__ == "__main__":
    verify(*sys.argv[1:])
