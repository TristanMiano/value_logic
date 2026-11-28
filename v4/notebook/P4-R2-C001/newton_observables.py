"""Which old energy predicates survive a change from speed to momentum?"""

from fractions import Fraction
from math import isclose, sqrt


def relative_estimates(speed_fraction):
    s = sqrt(1 - speed_fraction**2)
    return s*(1+s)/2, (1+s)/(2*s)


def cutoffs(tolerance):
    # Continuous limits at zero avoid division by the vanishing reference energy.
    speed_root = (sqrt(9 - 8*tolerance) - 1)/2
    momentum_root = 1/(1 + 2*tolerance)
    return sqrt(1 - speed_root**2), sqrt(1 - momentum_root**2)


def transported(native, calibration):
    low, high = native
    a, b = calibration
    return low/b**2, high/a**2


def verdict(interval, tolerance):
    lo, hi = interval
    if lo >= 1-tolerance and hi <= 1+tolerance:
        return "passes"
    if hi < 1-tolerance or lo > 1+tolerance:
        return "fails"
    return "open"


def main():
    print("Tolerance / speed cutoff / native momentum cutoff (as v/c)")
    for eps in (.005, .01, .02):
        x, y = cutoffs(eps)
        assert isclose(1-relative_estimates(x)[0], eps, abs_tol=1e-13)
        assert isclose(relative_estimates(y)[1]-1, eps, abs_tol=1e-13)
        print(eps, f"{x:.8f}", f"{y:.8f}")
    print("v/c / speed error % / native momentum error %")
    for x in (.02, .10, .15, .25):
        rv, rp = relative_estimates(x)
        assert isclose(rv, rp*(1-x*x), abs_tol=1e-14)
        print(x, f"{100*(rv-1):+.5f}", f"{100*(rp-1):+.5f}")
    print("Assumed joint calibration bounds / transferred old ratio / 1% verdict")
    for values, expected in (
            ((10015,10035,10045,10056), "passes"),
            ((10047,10068,10109,10120), "fails"),
            ((10047,10068,10000,10120), "open")):
        lo, hi, a, b = [Fraction(n, 10000) for n in values]
        region = transported((lo,hi),(a,b))
        result = verdict(region, Fraction(1,100))
        assert result == expected
        print(values, *(f"{float(n):.8f}" for n in region), result)


if __name__ == "__main__":
    main()
