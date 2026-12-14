"""Rational nonasymptotic T355 witness and converse. Codex (GPT-6)."""
from fractions import Fraction as Q
from math import comb, factorial
from schools_check import l2, h2, rlo, rhi, hi

n = 7200
b = 1931
assert b*h2 < rlo*n < rhi*n < (b+1)*l2
typ = comb(n, 2400)*comb(4800, 2400)
# Upper bound the log deficit, using a lower exponential series.
assert Q(3**n, typ) < sum(Q("9.08")**j/factorial(j) for j in range(60))
excess = (Q("9.08")+1+h2)/(n*rlo)
kappa = 1-(16*hi*hi/9)**2
forced = Q(3, 8)*(1-(Q(".01")+2*excess+excess**2)/kappa)
assert forced > Q(".325")
p = Q(comb(1800, 1498)*comb(5400, 902), comb(n, 2400))
hits = (2**b-1)*p
assert hits > 15 and sum(Q(15)**j/factorial(j) for j in range(50)) > 10**6
scale = Q(1498, 1800)-Q(1, 3)
scale /= Q(5, 6)-Q(1, 3)
assert Q(902, 5400)-Q(1, 3) == scale*(Q(1, 6)-Q(1, 3))
saving = (1-Q(1, 10**6))**2*scale**4
assert saving > Q(".9911")
print("deficit allowance, fraction forced, expected hits, saving", *map(float, (excess, forced, hits, saving)))

# T356. One direct rival at vanishing positive rate.
from category_bounds import log
du = Q(4, 5)*log(Q(12, 5))[1]-Q(1, 5)*log(Q(10, 3))[0]
ratio = Q(".32")*(2*l2)**2/(3*du**2)
k0 = 1-(4*h2/3)**2
assert ratio > Q(".9705") and 1-(1-ratio)/k0 > Q(".798")
assert (Q(49, 150)*2*l2/du)**2 > Q(".97")
print("no check, relative lower and own-file lower", float(ratio), float(1-(1-ratio)/k0))

# Finite discrimination of primary and secondary specialties.
g = forced*8/3
assert g > Q(".931")**2 and 1+excess < Q("1.005")**2
assert 3*(1+excess-g)/Q(".62") < Q(".824")**2
assert Q(3, 8)*((Q(".931")-Q(".824"))/2)**2 > Q(".001")
assert Q(3, 8)*((Q("1.005")+Q(".824"))/2)**2 < Q(".314")
assert Q(".9035")+2*excess+excess**2 < Q(".920")
assert Q(3,8)*(1-(1-Q(".99")*saving+2*excess+excess**2)/kappa) > Q(".30")
