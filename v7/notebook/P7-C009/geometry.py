"""P7-C009. Rational audit of the unrestricted-stakes comparison (Prop 197)."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
import math

T = ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def posterior(r, s):
    return tuple((1+s*dot(row, r))/4 for row in T)


def moves(v):
    return [tuple(v[i ^ m] for i in range(4)) for m in range(4)]


def value(p, actions):
    return sum(max(dot(h, f) for f in actions) for h in moves(p))/4


def info(p):
    return 2+sum(q*math.log2(float(q)) for q in p if q)


def shadow(p):
    # All equal-stakes deterministic yes/no tasks including the constants.
    return tuple(value(p, (f, tuple(1-z for z in f)))
                 for f in product((0, 1), repeat=4))


def check(r):
    a, b, c = r
    m = a*b/(a+b)
    plus, minus = (posterior(r, s) for s in (1, -1))
    assert min(plus+minus) >= 0 and sum(plus) == sum(minus) == 1
    assert shadow(plus) == shadow(minus)
    assert max(plus)-max(minus) == a/2
    assert info(minus) > info(plus)
    for s, p, q in ((1, plus, minus), (-1, minus, plus)):
        # Translating by 01 toggles signs on the 2nd and 3rd,
        # by 10 on the 1st and 3rd.
        x, y = moves(q)[1:3]
        garbled = [(b*i+a*j)/(a+b) for i, j in zip(x, y)]
        assert sum(abs(i-j) for i, j in zip(p, garbled))/2 == m
        raw = tuple(s*sum(m*t/(2*z) for z, t in zip(r, row)) for row in T)
        f = tuple(t-min(raw) for t in raw)
        assert min(f) == 0 and max(f) == 1
        assert value(p, moves(f))-value(q, moves(f)) == m
    return m, info(minus)-info(plus)


def main(n=30):
    eq = (F(1, 3),)*3
    best, gap = check(eq)
    assert best == F(1, 6) and abs(gap-(1-.5*math.log2(3))) < 1e-12
    total = 0
    for row in combinations_with_replacement(range(1, n), 3):
        if sum(row) > n:
            continue
        r = tuple(F(i, n) for i in row)
        m, e = check(r)
        total += 1
        assert r == eq or (m < best and e < gap)
    # Degenerate boundary has only a single orbit.
    for i in range(n+1):
        for j in range(n+1-i):
            r = (F(0), F(i, n), F(j, n))
            assert posterior(r, 1) in moves(posterior(r, -1))
    print('positive sorted triples', total, 'grid', n, 'max', best, 'bits', gap)


if __name__ == '__main__':
    main()
