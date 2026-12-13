"""Finite identities, limiting price calculation and a probe of the pilot exponents."""
from itertools import product
import numpy as np
from scipy.optimize import brentq, minimize_scalar
from scipy.special import xlogy
from rank_price import signs, binary_rank


def symmetry_test():
    rng = np.random.default_rng(34715)
    err = 0.
    H = signs(5)
    n = 32
    for i in range(100):
        file = rng.integers(0, 6, n)
        post = np.eye(6)[file].T
        post = post/post.sum(1,keepdims=True).clip(1)
        g = rng.uniform(-1, 1, n)
        # Independent fair orientations permute entries by xor.
        true = 0.
        pri = np.bincount(file, minlength=6)/n
        for mask in range(n):
            g2 = g[np.arange(n)^mask]
            true += pri @ (post@g2 - g.mean())**2/n
        weights = (H@g/n)**2
        pred = weights[1:] @ ((post@H[:, 1:])**2).T@pri
        err = max(err,abs(pred-true))
    assert err < 1e-12
    print('T191 random 5-input tests, maximum identity error',err)


def kernel():
    # Direct sign enumeration versus binary row reduction.
    for n in range(1,5):
        v = {}
        for a in range(1<<n):
            v[a] = np.array([1 if (s & a).bit_count()%2 == 0 else -1 for s in range(1<<n)])
        rng = np.random.default_rng(843)
        for _ in range(300):
            rows = rng.choice(len(v), size=rng.integers(1,7), replace=True)
            kernel = np.all([v[r] == 1 for r in rows], axis=0)
            assert kernel.sum() == 2**(n-binary_rank(rows))
            for j in v:
                assert bool(np.all(v[j][kernel]==1)) == (binary_rank([*rows,j])==binary_rank(rows))
    print('T192 symmetry checks',1200)


def file_value(u, lam):
    return np.expm1(lam*u*u) / np.expm1(lam)


def rate(u):
    return (xlogy(1+u, 1+u)+xlogy(1-u, 1-u))/(2*np.log(2))


def slope(u, lam):
    c = 2*np.log(2)*lam/np.expm1(lam)
    if u <= 0:
        return c
    if u >= 1:
        return 0.
    return c*np.exp(lam*u*u)*u/np.arctanh(u)


def threshold(lam):
    if lam <= 1/3:
        return slope(0,lam), 0
    f = lambda u: slope(u,lam)*rate(u) - file_value(u,lam)
    x = brentq(f, .002, 1.)
    return file_value(x, lam)/rate(x), x


def pricing():
    lines = []
    for a in [.1, 1/3, .5, 1, 2, 3]:
        price, onset = threshold(a)
        grid = np.linspace(1e-4, 1., 100001)
        assert price > 1 and abs((file_value(grid,a)/rate(grid)).max()-price) < 5e-7
        margins = []
        for t in 2.**-np.arange(6,19):
            x = brentq(lambda u:(1+t)*slope(u,a)-price,onset,1.)
            opt = (1+t)*file_value(x,a)-price*rate(x)
            alt = minimize_scalar(lambda u:price*rate(u)-(1+t)*file_value(u, a),
                                  method="bounded", bounds=(onset,1.),
                                  options={"xatol":1e-14})
            assert abs(opt+alt.fun) < 1e-8
            margins.append(opt)
        expo = np.log2(margins[-2]/margins[-1])/2
        lines.append([a, price, rate(onset), expo])
    print("T193-195 scope, adoption price, jump, local exponent from two small advantages")
    print(np.array(lines))
    assert np.max(abs(np.array(lines)[:, 3]-[1,.75,.5,.5,.5,.5])) < .01
    u = brentq(lambda x: rate(x)-.5, 0,1)
    print("half-rate grade error and single/pair shares",(1-u)/2,u*u,u**4)


def balls():
    k = 7
    H = signs(k)
    cells = {}
    for x in range(2**k):
        z = 0
        for i in range(k):
            if (x>>i)&1:
                z ^= i+1
        center = x if not z else x^(1<<(z-1))
        cells.setdefault(center, []).append(x)
    assert len(cells)==16
    size = np.array([a.bit_count() for a in range(128)])
    for center, support in cells.items():
        assert len(support)==8
        assert np.array_equal(H[:,support].mean(1), H[:,center]*(1-2*size/8))
        assert np.all(abs(H[1:,support].mean(1))<1)
    for p in [.03,.1,.25,.5]:
        prob = p**size*(1-p)**(k-size)
        expected = ((1-2*size/8)**2)@prob
        val = np.mean([((1-2*p)**size[np.bitwise_xor.outer(s,s)]).mean() for s in cells.values()])
        assert abs(expected-val) < 1e-10
    print('T194 every mask on 16 cells plus distance-kernel checks')


if __name__ == '__main__':
    symmetry_test()
    kernel()
    pricing()
    balls()
