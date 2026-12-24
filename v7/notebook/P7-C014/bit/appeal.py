"""Rational interval certificates for strict appeals, voluntary renewal and choice of rule."""
from fractions import Fraction as Q


def pair(x):
    return x if isinstance(x, I) else I(x)


class I:
    def __init__(self, lo, hi=None):
        self.l = Q(lo)
        self.h = Q(hi) if hi is not None else self.l
        assert self.l <= self.h

    def __add__(self, b):
        b = pair(b)
        return I(self.l + b.l, self.h + b.h)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.h, -self.l)

    def __sub__(self, b):
        return self + (-pair(b))

    def __rsub__(self, b):
        return -self + b

    def __mul__(self, b):
        b = pair(b)
        products = [x*y for x in (self.l, self.h) for y in (b.l, b.h)]
        return I(min(products), max(products))

    __rmul__ = __mul__

    def __truediv__(self, b):
        b = pair(b)
        assert b.l > 0
        return self * I(1/b.h, 1/b.l)

    def sqrt(self):
        from math import isqrt
        assert self.l >= 0
        scale = 10**23

        def floor(a):
            return Q(isqrt(a.numerator * scale**2 // a.denominator), scale)

        return I(floor(self.l), floor(self.h) + Q(1, scale))

    def __repr__(self):
        return f"[{float(self.l):.11f},{float(self.h):.11f}]"


beta, r, gain, c = map(Q, [".81", ".8", ".94", "1.24659"])
sig, d, err = 1 - beta, 1 - beta * r, Q(".10")
w, maintenance = Q(".02"), Q(".0005")
base = (sig * gain / (sig + c))**2 / (2 * sig)


def bid(x, k):
    delta = k - w + 2 * w * x
    gap = delta - w * x * x
    h = (2 * (d * delta + beta * r * w * x * x)).sqrt()
    low = (beta * err * gap + w * x * x) / sig
    high = low + gap
    count_gap = (1-x) * h / (1 - (1-x)*beta*r*(1-h))
    count = (h - beta*(err+r*h)*count_gap) / sig
    b_high = gain - c*(count - (1-err)*count_gap) - beta*r*gap
    b_low = gain - c*(count - err*count_gap) + beta*r*gap
    return h-b_high, b_low, h, high, low, low-w*x*x, high - (k-w), count, count-count_gap


def check(k, left, right):
    x = I(left, right)
    assert 0 < x.l < x.h < 1
    a = bid(I(left), k)[0]
    b = bid(I(right), k)[0]
    assert a.h < 0 < b.l or b.h < 0 < a.l
    f, low_bid, h, high, low, worst, best, n1, n2 = bid(x, k)
    assert low_bid.h < 0 and 0 < h.l < h.h < 1
    assert worst.l > base + maintenance / sig
    assert high.l > best.h
    print('center', float(k), 'appeal rate', x, 'cutoff', h, 'low bid', low_bid)
    print('pre-dues high, low', high, low, 'worst, best low', worst, best)
    print('residual margin over exit', worst - base - maintenance / sig)
    print('discounted changes', n1, n2)
    return high, worst, best


if __name__ == '__main__':
    u, a, b = check(Q(".12"), ".105613", ".105615")
    v, f, g = check(Q(".18"), ".035479", ".035481")
    assert (v-u).l > Q(".06")
    assert (f-b).l > Q(".019")
    print("certified comparisons", v-u, f-b)
