"""Rational certificate for one anonymous cross-school decision, T282."""
from fractions import Fraction as F


def value(a, x, r, c):
    return x*(2*a*r-r*r)+(1-x)*(2*a*c-c*c)


def welfare(a, x):
    ideal = (1-a)/3  # 0 for a = 1, 1/2 for a = -1/2
    return a*a-9*(x-ideal)**2


def guarantee(r, c, price, floor):
    # The min of affine gain minus price times concave excess welfare.
    vals = []
    for a in (F(1), F(-1, 2)):
        x = (1-a)/3-(r-c)*(2*a-r-c)/(18*price)
        x = max(F(0), min(F(1), x))
        vals.append(value(a,x,r,c)-price*(welfare(a,x)-floor))
    return min(vals)


def opponent(q, x, y):
    m = q*x+(1-q)*y
    reverse = q*x-(1-q)*y/2
    check = q*(1-x)-(1-q)*(1-y)/2
    g = q*welfare(F(1), x)+(1-q)*welfare(F(-1, 2), y)
    return g, reverse**2/m + check**2/(1-m)


if __name__ == "__main__":
    lower = guarantee(F("-.31176722608"), F(".27884255669"), F(".67323364265"), F(1, 2))
    g, upper = opponent(F(".39609227661"), F(".09907945451"), F(".45286726672"))
    print("floor met by opponent", float(g), "interval", float(lower), float(upper))
    assert g > F(1, 2)
    assert F(".0838344942") < lower <= upper < F(".0838344943")
