"""Enclose the two full-price practices using integer root bounds."""
from fractions import Fraction as F
from math import isqrt

b, c, e, f = map(F, ('.81', '1.24659', '.10', '.003'))
q = F('.94')*(1-b)/(1-b+c)
r = 1-2*e


def bounds(x):
    scale = 10**22
    n = isqrt((x*scale**2).__floor__())
    return F(n,scale), F(n+1,scale)


def check(s):
    a, k = b*s, c*s
    d = 1-a*r
    ends = bounds(k*r*d)
    p = [(u-d)/(2*a*r) for u in ends]
    assert p[0] > q
    t = [bounds((p[i]-q)*(1-a+k)*ends[i]/(2*a*r*k))[i] for i in range(2)]
    low = [p[i]-t[1-i] for i in range(2)]
    high = [p[i]+t[i] for i in range(2)]
    assert 0 < low[0] < low[1] < high[0] < high[1] < 1
    diff = [2*x*y/d for x,y in zip(p,t)]
    left = [((x*x-q*q)/2-f+a*e*g)/(1-a) for x,g in zip(low,diff)]
    right = [v+g for v,g in zip(left,diff)]
    for label,(lo,hi) in zip(('h','l','H','L'), (high,low,right,left)):
        assert hi-lo < F(1,10**17)
        print(s, label, float(lo), float(hi))
    assert right[0] > 0
    assert left[0] > F('.0082') if s == F('.95') else left[1] < F('-.0036')


if __name__ == '__main__':
    for prob in (F('.95'), F('.90')):
        check(prob)
