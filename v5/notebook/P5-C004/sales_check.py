"""Secondary checks of the formulas in T217--227. No limiting claims from sampling."""
from itertools import product
from math import log, log2, exp
from random import Random

import numpy as np
from scipy.optimize import brentq

import sales_certificate as cert


def h(x):
    return -sum(t*log2(t) for t in (x,1-x) if t > 0)


def mat(graph, p):
    """Sum over actual assignments. No message recursion used here."""
    n = len(p)
    table = {}
    for b in product((0, 1), repeat=n):
        prob = np.prod([r if i else 1-r for r, i in zip(p, b)])
        if prob == 0:
            continue
        ans = tuple((b[i]^b[j]) if op else (b[i]*b[j]) for i, j, op in graph)
        if ans not in table:
            table[ans] = np.zeros((n+1, n+1))
        table[ans] += prob * np.outer((1,)+b, (1,)+b)
    v = 0
    for x in table.values():
        w = x[0, 0]
        v -= w * log2(w)
    return v, table


def tree(rng):
    n = rng.randint(3, 8)
    p = [rng.choice([0, 1/6, 3/8, 1/2, 1]) for _ in range(n)]
    graph = [(rng.randrange(i), i, rng.randrange(2)) for i in range(1, n)]
    # Tree posterior entropy from vertex entropies minus endpoint information.
    exact, table = mat(graph, p)
    prior = sum(map(h, p))
    residual = sum(T[0,0] * sum(h(x/T[0,0]) for x in T[0,1:]) for T in table.values())
    for k,(i,j,op) in enumerate(graph):
        _, cut = mat(graph[:k]+graph[k+1:], p)
        for T in cut.values():
            m, x, y = T[0,0], T[0,i+1]/T[0,0], T[0,j+1]/T[0,0]
            assert abs(T[i+1,j+1]/m-x*y) < 1e-10
            cost = (h(x)+h(y)-h(x+y-2*x*y)) if op else (x*h(y)+y*h(x)-h(x*y))
            residual -= m*cost
    assert abs(exact-(prior-residual)) < 1e-10


def decisions():
    for i,j in product((0, 1), repeat=2):
        p = [11, 9, 19][i+j]/32
        for fee in range(16):
            c = (fee+.5)/32
            act = np.argmin([c, p, 1-p])  # verify, reverse, accept
            if fee < 9:
                assert act == 0
            elif fee < 11:
                assert act == i^j
            elif i*j == 0:
                assert act == 1
            else:
                assert act == 2*(fee>=13)
    lo = (h(1/3)-h(1/4))/(1/8*h(5/18)+5/16*h(1/36))
    hi = -log(h(1/4))*48/11
    print('sale bounds', lo, hi, 'no information edge', exp(-2*.69*7/16))
    eps = brentq(lambda x: h(x)-.5,.01,.5)
    print('parity', (1-2*eps)**2, (1-2*eps)**4)
    print('biased rate', h(1/4)-h(1/8))
    assert 0.6534 < lo < .69 < hi < .913


def synthetic():
    # Direct integration and biased orthogonal expansion on three ordered slots.
    rng = np.random.default_rng(1083)
    F = np.array(list(product((0., 1.), repeat=3)))
    for _ in range(80):
        # Two fields; first and third slots reuse the same field.
        p,e = rng.uniform(.08,.92,2)[[0,1,0]],rng.uniform(.005,.075,2)[[0,1,0]]
        g = rng.random(8)
        def mass(q):
            return np.prod(np.where(F==1, q, 1-q), axis=-1)
        a = (p-e)/(1-2*e)
        M = np.where(F,1-e,e)
        preds = mass(M[:,None,:])@g
        v = mass(a)@((preds-mass(p)@g)**2)
        phi = (F-p)/np.sqrt(p*(1-p))
        z = 1-e*(1-e)/(p*(1-p))
        total = 0.
        for sub in F[1:]:
            cf = (g * (phi**sub).prod(1)) @ mass(p)
            total += cf**2 * np.prod(z**sub)
        assert abs(v-total)<1e-13
        assert abs((1-preds)@mass(a)-(1-mass(p)@g)) < 1e-13


if __name__ == '__main__':
    synthetic()
    decisions()
    rng = Random(225227)
    for _ in range(128):
        tree(rng)
    for _ in range(1000):
        n = rng.getrandbits(rng.randint(1, 4000)) or 1
        lo, hi = cert.log_bounds(n)
        assert lo/cert.UNIT-1e-11 < log(n) < hi/cert.UNIT+1e-11
    print('passed')
