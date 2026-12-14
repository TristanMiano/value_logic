"""Rational bounds for T350-351. Importing category_bounds runs its checks."""
from category_bounds import F, log, rlo, rhi


def entropy(p, end):
    def ln(x):
        return log(x)[end] if x <= 6 else log(x/2)[end]+log(F(2))[end]
    return p*ln(1/p)+(1-p)*ln(1/(1-p))


l2, h2 = log(F(2))
l5, h5 = log(F(5))
assert 2*l2 > F("1.386") and 2*h2 < F("1.387")
assert 8*(8*rhi/(2*l2)-1) < F(".59")
assert 8*(8*rhi-2*l2) < F(".82")
assert 1/h5 > F(".62") and 1/(2*l2) < F(".73")
assert rhi/(2*l2) < F(".135")

for s in (F(0), F(1, 8)):
    b = F(".7")
    assert F("1.5")*b+F("1.125")*s*b*b/(1-F("4.5")*s*b) < 2*l2
    b = F(".925")
    assert F("1.5")*b+F("1.125")*s*b*b > F("1.387")+F(".82")*s
    for u in (F(".11"), F(".125")):
        b = F(".918")
        assert F("1.5")*b+F("1.125")*u*b*b > F("1.387")+F(".82")*u
assert F(".59")*F(".11") < F(".925")*F(".075")
assert F(".59")/8 < F(".918")*F(".082")
assert F(".59")/8/F(".27") < F(".274")
assert F(".59")/8/(F(".27")*F(".73")) < F(".375") < F(".7")**2

# a = 3 sqrt(B/16), so B = 16 a²/9 at S=1/8. Bound a by bisection.
lo, hi = F(".69"), F(".73")
for _ in range(35):
    a = (lo+hi)/2
    if F(2, 3)*(h2-entropy((1+a)/2, 0)) < rlo:
        lo = a
    else:
        assert F(2, 3)*(l2-entropy((1+a)/2, 1)) > rhi
        hi = a
for a in (lo, hi):
    b = 16*a*a/9
    k = 1-b*b
    assert F(".19829608") < k < F(".19829609")
    print("B, kappa", float(b), float(k))
    assert F("4.037")**2 > F("6.75")*F("1.5")*h5
    assert 16+(1+F("8.037")**2)/k < 347
    for loss, own, absolute in [(1,9496,3561),(5,7479,2804),(10,4957,1859)]:
        g = 1-loss/(100*k)
        assert round(10000*g) == own and round(3750*g) == absolute
        print(loss, float(g), float(3*g/8))
