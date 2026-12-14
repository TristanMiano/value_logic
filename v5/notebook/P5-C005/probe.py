"""Finite T269 upper opponent. Codex (GPT-6) P5-C005. Floating SciPy."""
from math import log, exp, sqrt
import numpy as np
from scipy.optimize import brentq
from scipy.stats import binom
from scipy.integrate import quad


def gain(n, M, b, m):
    a = b*m/M**.5
    assert 0 < a < 1
    # Conditional on the positive sign. Sum of the symmetric experiments.
    support = np.arange(n+1)
    freq = binom.pmf(support, n, .5*(1+a))
    assert abs(freq.sum()-1) < 1e-8
    hidden = m*m*np.dot(freq, np.tanh((2*support-n)*np.arctanh(a))**2)
    visible = m*m*(1-(1-a)**n)
    assert 0 <= hidden <= visible+1e-9 <= m*m+2e-9
    return hidden, visible


def limiting(b, m, c):
    t = b*m*sqrt(c)
    return m*m*quad(lambda z: np.tanh(t*(z+t))**2*exp(-z*z/2)/sqrt(2*np.pi),
                    -np.inf, np.inf, epsabs=1e-11)[0]


def trial():
    b = 1
    m = brentq(lambda x: x-np.tanh(2*b*b*x), .1, .999999999)
    z = limiting(b, m, 1)
    print("residual magnitude, full, limiting at M hidden and sqrt(M) visible",
          m, m*m, z, m*m*(1-exp(-b*m)))
    print("M, N, hidden, visible, selected, added cost of label <= exp(...) in nats")
    for M in (64, 256, 1024, 4096, 16384):
        # On X=0 the two D levels are +/- b/sqrt(M). Other classes are
        # separated at least sqrt(M)-b after multiplying by sqrt(M).
        eta_log = log(5)-(sqrt(M)-b)**2/2
        assert eta_log < log(.001)
        for n in (1, int(sqrt(M)), M):
            h, v = gain(n, M, b, m)
            print(M, n, *map(lambda x: round(x, 6), (h, v, m*m, eta_log)))
            if M == 16384:
                if n == M:
                    assert abs(h-z) < 1e-4
                if n*n == M:
                    assert abs(v-m*m*(1-exp(-b*m))) < .003
    # A selected interval of the correct width displaced by f bandwidths.
    # For 0<=f<=1, status agrees outside either way, and there the signs
    # remain fair if exact prices are kept. The overlap fraction is 1-f.
    print("one matched fee interval displaced by fraction, price seen, only vote")
    for f in (0., .1, .25, .5, .9, 1.):
        print(f, m*m*(1-f), m*m*(1-f)/(1+f))


if __name__ == "__main__":
    assert __debug__
    trial()
