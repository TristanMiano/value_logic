"""A fixed-length archive for assessing pairs. Reproduces T224."""
from math import comb, log2
from fractions import Fraction as F

import numpy as np
from scipy.optimize import brentq


def mean_bounds(n, h, bits, prec=80):
    """Lower and upper bound on the expected fraction of hits in a selected list."""
    a, b = 0, 0
    unit = 1 << prec
    den = comb(n, h)
    for t in range(n+1):
        # Given the number t of special workers, a uniform h-subset has
        # hypergeometric hits. Sum P(max <= j) for j < h.
        prob = comb(n, t) * 2**(n-t)
        cdf = 0
        for j in range(h):
            cdf += comb(t, j)*comb(n-t, h-j)
            u, v = cdf*unit//den, (cdf*unit + den - 1)//den
            for _ in range(bits):
                u, v = u*u//unit, (v*v + unit - 1)//unit
            a += prob*(unit-v)
            b += prob*(unit-u)
    return F(a, unit*3**n*h), F(b, unit*3**n*h)


def gain(n, h, f):
    return (F(3*h, 2*(n-h))*(f-F(1, 3))**2)**2


def ideal(rate):
    def ent(t):
        return -t*log2(t)-(1-t)*log2(1-t)
    q = brentq(lambda t: ent(t)-ent(1/3)+rate, .25-1e-13, 1/3)
    return (1.5*(2/9-q*(1-q)))**2


def table():
    for n in (30, 60, 90, 120, 150, 240, 300, 600):
        h, bits = n//6, n//10
        lo, hi = mean_bounds(n, h, bits, prec=bits+50)
        assert hi-lo < F(1, 10**13)
        val = gain(n, h, lo)
        if n == 120:
            assert F(1451, 10**6) < val < gain(n, h, hi) < F(1453, 10**6)
        print(n, bits, 'precision', float(lo), 'value', float(val),
              'vs equal', float(val*800), 'vs optimal', float(val)/ideal(.1))
    print('full', 2/9, 'know 7 exact', 2/9*(7/120)**2,
          'equal coverage', .1**2/8, 'optimal at .1', ideal(.1))


def pack(x):
    return np.packbits(x, axis=-1, bitorder='little').copy().view(np.uint64)


def actual():
    """One 64 KiB book used for all blocks. No side information in the file."""
    n, h, bits, loops, chunk = 120, 20, 12, 256, 512
    rng = np.random.default_rng(224074)
    book = np.zeros((2**bits, n+8), np.uint8)
    book[np.arange(len(book))[:, None],
         np.argpartition(rng.random((len(book), n)), h, axis=1)[:, :h]] = 1
    assert np.all(book.sum(1) == h)
    packed = pack(book)
    f = float(mean_bounds(n, h, bits)[0])
    probs = np.array([(n/3-f*h)/(n-h), f])
    p = 1/3+1.5*np.outer(probs-1/3, probs-1/3)
    score = []
    for r in range(loops):
        x = rng.integers(3, size=(chunk, n))
        xb = pack(np.pad(x == 0, ((0, 0), (0, 8))))
        z = sum(np.bitwise_count(xb[:, j, None] & packed[:, j]) for j in (0, 1))
        if r == 0:
            np.testing.assert_array_equal(z[:16], (x[:16] == 0) @ book[:, :n].T)
        idx = z.argmax(1)
        buf = np.packbits((idx[:, None] >> np.arange(bits)) & 1)
        assert len(buf)*8 == bits*chunk
        read = np.unpackbits(buf).reshape(-1, bits) @ (1 << np.arange(bits))
        flags = book[read, :n]
        a = np.arange(3) == x[:, :, None]
        high = (a*flags[:, :, None]).sum(1)
        low = a.sum(1)-high
        b = np.stack([low/(n-h), high/h], 1)
        # Average over each pair of blocks, all cross questions, and uniform fees.
        true = b[::2] @ b[1::2].transpose(0, 2, 1)
        w = np.array([1-h/n, h/n])
        savings = w @ (2*(p-1/3)*(true-1/3)-(p-1/3)**2) @ w
        score.append([high[:, 0].mean()/h, savings.mean()])
    print('fixed book', loops*chunk, 'blocks. mean hit probability, savings', np.mean(score, axis=0))
    print('block-batch SE conditional on this book', np.std(score, axis=0, ddof=1)/loops**.5)
    assert abs(np.mean(score, axis=0)[1]-float(gain(n, h, f))) < .00005


if __name__ == '__main__':
    table()
    actual()
