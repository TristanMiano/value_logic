"""Rational inequalities for T226. Atoms store joint mass (flag 0, flag 1)."""
from collections import defaultdict
from fractions import Fraction as F
from math import factorial

C = F(69, 100)
W, V = F(1, 8), F(5, 16)
PAIR = W + V/6
LAM = 2*C*(W+V)
DEPTH = 3
GRID = 32
PLACES = 60
UNIT = 1 << PLACES
STATES = [(5, 0), (0, 1)]
COMMON = [(5, 1)]
LAYERED = [(10, 0), (5, 3)]


def compress(atoms, upper):
    """Deterministic grouping (lower) or mean-preserving spread (upper)."""
    table = defaultdict(lambda: [0, 0])
    for a, b in atoms:
        if a+b == 0:
            continue
        i, r = divmod(GRID*b, a+b)
        if upper:
            for j, m in ((i, a+b-r), (i+1, r)):
                if m:
                    table[j][0] += (GRID-j)*m
                    table[j][1] += j*m
        else:
            table[i][0] += a
            table[i][1] += b
    return list(table.values())


def edge(left, right):
    for a, b in left:
        for c, d in right:
            yield 2*a*c, 2*b*d
            yield 2*a*d, 2*b*c
            yield 5*a*(c+d), 5*b*c
            yield 0, 5*b*d


def size(X):
    a, b = map(sum, zip(*X))
    assert a == 5*b
    return a+b


def root(prior, neighbor, upper):
    # Alternating series with decreasing terms, stopping below exp(-LAM).
    e = sum((-LAM)**j/factorial(j) for j in range(14))
    z = 10**16
    entries = []
    remaining = z
    law = prior
    for i in range(6):
        weight = int(z*e*LAM**i/factorial(i))
        entries.append((weight, law))
        remaining -= weight
        if i < 5:
            law = compress(edge(law, neighbor), upper)
    assert remaining > 0
    entries.append((remaining, STATES if upper else prior))
    d = size(law)
    combined = []
    for p, atoms in entries:
        n = size(atoms)
        assert d % n == 0
        combined.extend((a*p*(d//n), b*p*(d//n)) for a, b in atoms)
    assert size(combined) == d*z
    return compress(combined, upper)


# Integer logarithm enclosure in nats. Reduce the argument to [1,2],
# then use 2*atanh((x-1)/(x+1)); every omitted tail is below 1/UNIT.
def base_log(x):
    k = x.bit_length()-1
    t = (x << PLACES) >> k
    def lower(y):
        n, d = y-UNIT, y+UNIT
        u, v = n, d
        s = 0
        for i in range(24):
            s += (2*UNIT*u)//((2*i+1)*v)
            u *= n*n
            v *= d*d
        return s
    return lower(t), lower(t)+26  # truncation, tail, change of argument


assert base_log(1)[0] == 0
# Use log(2) as the normalizer below.
# log(2) itself uses the endpoint of the interval.
LN2 = sum((2*UNIT)//((2*j+1)*3**(2*j+1)) for j in range(24))
LN2U = LN2+25
assert 2*UNIT*9 < 49*8*3**49


def log_bounds(x):
    assert x > 0
    k = x.bit_length()-1
    lo, hi = base_log(x)
    return k*LN2+lo, k*LN2U+hi


def weighted(atoms, total, upper):
    """Weighted binary entropy, rounding outward to an integer grid in bits."""
    s = 0
    for a, b in atoms:
        if not a or not b:
            continue
        t = log_bounds(a+b)[upper]
        z = a*(t-log_bounds(a)[not upper])+b*(t-log_bounds(b)[not upper])
        d = total*(LN2 if upper else LN2U)
        s += (z*UNIT+(d-1 if upper else 0))//d
    return F(s, UNIT)


def edge_entropy(X, upper):
    n = size(X)**2
    xor = [(a*c+b*d, a*d+b*c) for a, b in X for c, d in X]
    joint = [(a*(c+d)+b*c, b*d) for a, b in X for c, d in X]
    return W*weighted(xor, n, upper)+V*weighted(joint, n, upper)


def bound(prior, upper):
    law = STATES if upper else prior
    for _ in range(DEPTH):
        law = root(prior, law, upper)
    assert 1-2*C*PAIR > 0
    g = (weighted(prior, size(prior), upper)
         -(1-2*C*PAIR)*weighted(law, size(law), not upper)
         -C*edge_entropy(law, not upper))
    noisy = [(3*a+b, a+3*b) for a, b in prior]
    j = weighted(noisy, 4*size(prior), not upper)-weighted([(3, 1)], 4, upper)
    print('upper G, lower J' if upper else 'lower G, upper J',
          '%.9f %.9f' % (float(g), float(j)))
    return g, j


if __name__ == '__main__':
    g1, j1 = bound(COMMON, False)
    g2, j2 = bound(LAYERED, True)
    assert g1 > F(1071, 10000) > j1
    assert g2 < F(787, 10000) < j2
