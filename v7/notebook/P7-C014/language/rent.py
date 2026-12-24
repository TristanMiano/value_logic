"""Rent-first timing check. No training, no fresh data. Run python -B rent.py."""
import numpy as np
from scipy.integrate import quad
from scipy.stats import hypergeom
import school


def direct(k, m, a):
    p = m / k
    c = .25 / k
    H = .5 + 1.5 / (k-1)
    L = H - (H+1)/m

    def net(r):
        gross = ((1-p)*max(H-r, 0) + p*max(L-r, 0) - max(.5-r, 0))
        x = max(0., gross-c)
        return p * (x if a == 2 else x*x/(1-2*c))

    return quad(net, 0., 1., points=[.5, max(0., L+c/p), H-c/(1-p)],
                epsabs=1e-14)[0]


def formula(k, a):
    m = np.arange(1, k)
    c = .25 / k
    p = m / k
    y = np.maximum(1.5/(k-1)*(1-p)-c, 0)
    x = (y**a/(1-p)-np.maximum(y-p*.5, 0)**a)/(a*(a-1)*(.5-c)**(a-2))
    return np.r_[0., x, 0.]


def main():
    for k in [32, 64, 256, 1024, 4096]:
        for a in [2, 3]:
            x = formula(k, a)
            for m in sorted({1, 2, 3, 4, 6, k//4, k//2, k-2}):
                assert abs(direct(k, m, a)-x[m]) < 2e-15
            if k == 32:
                top = max((sum(x[t] for t in sp), sp) for sp in school.SPLITS)
                print(k, a, 'best', top, 'balanced', 4*x[8], 'ratio', 4*x[8]/top[0])
            else:
                M = int(np.sqrt(k))
                print(k, a, 'cell', np.argmax(x), 'balanced / upper', x[M]/x.max())
    for m, s in [(6, 483), (3, 117)]:
        p = hypergeom.pmf(np.arange(m+1), 32, m, m)
        v = np.array([1.])
        for _ in range(school.J):
            v = np.convolve(v, p)
        print(m, s, 'upper tail', sum(v[s:]))


if __name__ == '__main__':
    main()
