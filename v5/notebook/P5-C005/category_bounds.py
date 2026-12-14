"""Interval checks of the ternary stability bound. Logarithms in nats."""
from fractions import Fraction as F


def log(x):
    # For 1 <= x <= 6 via integrated geometric series.
    assert 1 <= x <= 6
    u = (x-1)/(x+1)
    s = 2*sum(u**j/j for j in range(1,80,2))
    t = s+2*u**81/(81*(1-u*u))
    den = 10**16
    return (F((s*den)//1,den), F((t*den)//1+1,den))


def entropy(q, end):
    return q*log(1/q)[end]+(1-q)*log(1/(1-q))[end]


def s(q):
    return F(1,3)-F(3,2)*q*(1-q)


def interval(left, right):
    # S and r grow as q falls. S' and S/r fall by concavity of S.
    rmax = entropy(F(1,3),1)-entropy(left,0)
    kmin = F(3,2)*(1-2*left)/log((1-left)/left)[1]
    assert 0 < kmin < 1
    return kmin+((kmin-1)/(4*log(F(2))[0])-F(1,3))*rmax/s(left)+F(3,4)*s(right)


def check(left, right):
    value = interval(left, right)
    if value>F(".015"):
        return value, 1
    assert right-left > F(1,10**5)
    mid = (left+right)/2
    a, n = check(left,mid)
    b, m = check(mid,right)
    return min(a,b), n+m


margin,cells = check(F(1,6), F(1,3))
print("certified minimum above",float(margin),"subintervals",cells)
rlo = entropy(F(1,3),0)-entropy(F(1,6),1)
rhi = entropy(F(1,3),1)-entropy(F(1,6),0)
assert F(".26827341") < rlo/log(F(2))[1] < rhi/log(F(2))[0] < F(".26827342")
assert s(F(1,6))==F(1,8)
print("rate",float(rlo/log(F(2))[1]),"through q=1/6")
