"""Check the known-fee lower bound and implement an upper opponent.
Only rational arithmetic needed. See also direct_fee.py for a continuous replay.
"""
from fractions import Fraction as F


def values(q, h, floor=F(1,2)):
    assert 0 < q < 1 and h >= F(1,2)
    m, w = (3*q-1)/2, q*(1-q)
    a = 1+3*q
    b = F(3,32)*w*(2-w)
    # Expected normalized gain for a split using h.
    paid = a/4-b/(h*h)
    forecast = m*m+F(9,8)*w-2*b/h
    # Universal tangent certificate for the recorded pair.
    k = forecast-h*(paid-floor)
    dk = 3*m+F(9,8)*(1-2*q)-F(3,16)*(1-2*q)*(1-w)/h-3*h/4
    bound = min(k-q*dk,k+(1-q)*dk)
    return paid,forecast,bound


if __name__ == "__main__":
    q = F(".428752663786")
    h = F(".750412949853")
    g, upper, lower = values(q, h)
    print(float(g), float(lower), float(upper))
    assert g > F(1,2)
    assert F(".1886193517") < lower <= upper < F(".1886193518")
