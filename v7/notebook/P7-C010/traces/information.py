"""Exact finite arithmetic for information.md. No Monte Carlo or data fitting."""
from fractions import Fraction as F
from math import comb, ceil

P = F(4, 5)
M = F(3, 5)
H = F(2, 5)
R = M*P-H


def pm(n, j):
    return F(comb(n, j)*4**j, 5**n) if 0 <= j <= n else F(0)


def value(m, k, n, pooled):
    diff = acc = F(0)
    for i in range((n if pooled else k)+1):
        if not pooled:
            a, b = pm(k, i), pm(k, k-i)
        else:
            a = pm(n, i)
            b = sum(pm(k, k-j)*pm(n-k, i-j) for j in range(k+1))
        mass = P*a+(1-P)*b
        acc += max(P*a, (1-P)*b)
        diff += mass*(P*a/mass-P)**2
    gain = m*M**2*diff/4
    cost = k*R+H*k*(k+1)/(n+1)
    return gain-cost, gain, cost, acc


def verify(m):
    upper = m*M**2*P*(1-P)/4
    kmax = ceil(upper/R)
    assert kmax*R >= upper
    assert upper*M*F(32, 1000) < R
    # For larger counts, even perfect information loses to training costs.
    for k in range(kmax):
        s = 1024-k
        mode = (s+1)*4//5
        assert pm(s, mode) < F(32, 1000)
    for n in (16, 1024):
        for pooled in (True, False):
            end = min(n+1, kmax)
            if n == 1024 and pooled:
                end = 1  # strict upper bound for k > 0 above
            choices = [value(m, k, n, pooled) for k in range(end)]
            best = max(a[0] for a in choices)
            k, = (i for i, a in enumerate(choices) if a[0] == best)
            print(m, n, 'pooled' if pooled else 'tagged', k,
                  *['%.9f' % float(x) for x in choices[k]])
    alt = value(m, 1, 1024, False)
    assert alt[-1] == P
    print('single tagged reversal', m, *['%.9f' % float(x) for x in alt])


if __name__ == '__main__':
    print('orders, training size, ledger, k, net, saving, cost, accuracy')
    for m in (80, 200):
        verify(m)
