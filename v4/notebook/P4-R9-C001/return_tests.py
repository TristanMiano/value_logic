"""Binomial decision designs when baseline price is observed with bounded error."""

from fractions import Fraction as F
from math import comb


def upper(n, k, p):
    a, b = p.numerator, p.denominator
    return F(sum(comb(n, j) * a**j * (b-a)**(n-j) for j in range(k, n+1)), b**n)


def minimal_design(null_upper, basin_lower, error):
    if null_upper >= basin_lower:
        return None
    for n in range(1, 401):
        # One-sided binomial tail falls monotonically with the cutoff.
        lo, hi = 1, n+1
        while lo < hi:
            mid = (lo+hi)//2
            if upper(n, mid, null_upper) <= error:
                hi = mid
            else:
                lo = mid+1
        k = lo
        if 1-upper(n, k, basin_lower) <= error:
            return n, k, float(upper(n, k, null_upper)), float(1-upper(n, k, basin_lower))
    return None


if __name__ == "__main__":
    for eps, missing in ((F(0), F(0)), (F(6,100), F(0)), (F(6,100), F(1,10)),
                          (F(12,100), F(1,10))):
        for interior, basin in (("near", F(16,17)), ("middle", F(256,257))):
            for alpha in (F(1,20), F(1,40)):
                d = minimal_design(F(1,2)+eps, basin-eps-missing, alpha)
                print("old-sign error, missing, location, error allowance, (n,k,FP,FN)",
                      float(eps), float(missing), interior, float(alpha), d)
    for eps in (F(6,100), F(12,100)):
        validation = next(n for n in range(1, 200) if (1-eps)**n <= F(1,100))
        downstream = [minimal_design(F(1,2)+eps, h-eps-F(1,10), F(1,50))
                      for h in (F(16,17), F(256,257))]
        print("error target, independent zero-error validations, downstream tests",
              eps, validation, downstream)
