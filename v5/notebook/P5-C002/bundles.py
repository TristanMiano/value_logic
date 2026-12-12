"""Higher-order differences in acquiring judgments. Codex (GPT-6), P5-C002."""
from functools import cache
from fractions import Fraction as F
from math import comb, factorial


def prices(r, a):
    hi, lo = (1+a)/2, (1-a)/2

    @cache
    def call(j, k, t, s):
        # Conditional on j highly valued and k less valued signs, integrate
        # the positive-part power of the residual divided by s factorial.
        if t < 0:
            return F(0)
        if j+k == 0:
            return t**s/factorial(s)
        q = hi if j else lo
        def rest(time, power):
            return call(max(j-1, 0), k if j else k-1, time, power)
        return q*rest(t, s) + rest(t, s+1)-rest(t-1+q, s+1)

    def value(t, parity, power):
        return sum(comb(r, k)*call(r-k, k, t, power) for k in range(r+1)
                   if (-1)**k == parity)/(2**(r-1))

    def contrast(t, power):
        # Second method. Signed convolution (a delta_0 - 1_[lo,hi] dx)^r
        total = F(0)
        for k in range(r+1):
            for j in range(k+1):
                x = t-(k-j)*lo-j*hi
                if x < 0:
                    continue
                total += ((-1)**(k+j) * comb(r, k) * comb(k, j)
                          * a**(r-k) * x**(k+power)/factorial(k+power))
        return total/2**(r-1)

    def evaluate(t):
        out = []
        for power in [0, 1]:
            plus = value(t, 1, power)
            minus = value(t, -1, power)
            assert plus-minus == contrast(t, power)
            out.extend([plus, minus])
        return out
    return evaluate


if __name__ == "__main__":
    for a in [F(1), F(4, 5), F(1, 2)]:
        r = 3
        price = prices(r, a)
        print("a", a, "stakes, P+, P-, W+, W-, net contrast")
        for t in [F(0), F(1,4), F(1,2), F(3,4), F(1), F(5,4), F(3,2), F(2), F(3)]:
            out = price(t)
            print(t, *("%.7f" % z for z in out), out[2]-out[3])
