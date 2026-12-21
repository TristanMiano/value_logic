"""Rational and integer checks for the examples and certificates in Props 198–199.

Codex (GPT-6), P7-C009. No fitting, solver, network or external packages.
Run with Python 3.11+ and assertions enabled.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import factorial, isqrt, prod


T = ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))
STATES = range(4)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def binary_certificate(r, sign):
    """Verify the upper certificate at one singled-out report and a matching bet."""
    m = 1/(sum(1/a for a in r) - sign)
    p = [(1+sign*dot(t, r))/4 for t in T]
    q = [(1-sign*dot(t, r))/4 for t in T]
    # A single sign flip of coordinate i uses report i+1 under the opposite channel.
    weights = [m*(1/a-sign) for a in r]
    assert all(0 <= w <= 1 for w in weights)
    residual = [p[x]-sum(w*q[x ^ j] for j, w in enumerate(weights, 1)) for x in STATES]
    assert residual == [2*sign*m, 0, 0, 0]
    g = [m*(sign*sum(c/a for c, a in zip(t, r))-1) for t in T]
    assert max(map(abs, g)) == 1
    def scores(v):
        return [sum(g[x]*v[x ^ y] for x in STATES) for y in STATES]

    assert scores(p) == [2*m, -2*m, -2*m, -2*m]
    assert scores(q) == [-4*m, 0, 0, 0]
    return m/2


def mixed_signs():
    """Group each assignment of the three derivative coordinates to four factors."""
    c = Counter()
    for assignment in product(STATES, repeat=3):
        c[tuple(sorted(assignment))] += prod(T[j][i] for i, j in enumerate(assignment))
    assert len(c) == 20
    for indices, k in c.items():
        assert k == {1: 1, 2: -1, 3: 2}[len(set(indices))]


def overlap_check(r, denominator):
    """Enclose fourth roots at weights 0,1/4,...,1 by integer square roots."""
    scale = 10**10
    h = [denominator+dot(t, r) for t in T]
    l = [denominator-dot(t, r) for t in T]
    assert min(h) > 0 and min(l) >= 0
    # Omit the common 4*denominator and omit zero powers.
    def lower(v, indices):
        return sum(isqrt(isqrt(scale**4*prod(v[x ^ y] for x in indices))) for y in STATES)

    for idx in combinations_with_replacement(STATES, 4):
        if idx[0] != idx[-1]:
            assert lower(h, idx) > lower(l, idx)+4


def histograms(weights, n):
    """Exact likelihood numerators and multiplicities for all report count vectors."""
    states = range(len(weights))
    for reports in combinations_with_replacement(states, n):
        counts = Counter(reports)
        multiplicity = factorial(n) // prod(factorial(c) for c in counts.values())
        v = tuple(prod(weights[x ^ y] for y in reports) for x in states)
        yield v, multiplicity


def values(weights, n, tasks):
    """Uniform prior, integer channel weights, 0/1 reward for the right class."""
    norm = len(weights)*sum(weights)**n
    totals = Counter()
    mass = 0
    for v, count in histograms(weights, n):
        mass += sum(v)*count
        for name, labels in tasks.items():
            sums = Counter()
            for k, w in zip(labels, v, strict=True):
                sums[k] += w
            totals[name] += count*max(sums.values())
    assert mass == norm
    return {k: F(w, norm) for k, w in totals.items()}


PLUS = (3, 1, 1, 1)
MINUS = (0, 1, 1, 1)


def certificate(n):
    """Check the exchangeable posterior mixture sufficient for uniform dominance."""
    q = Counter()
    norm = 4*3**n
    for v, count in histograms(MINUS, n):
        assert set(v) <= {0, 1}
        q[sum(v)] += F(count*sum(v), norm)
    assert sum(q.values()) == 1 and q[3] == F(3, 3**n)
    assert q[1] == 1-3*F(2, 3)**n+q[3]
    extra = F(0)
    norm = 4*6**n
    for v, count in histograms(PLUS, n):
        w = sum(v)
        residual = [F(x, w)-q[3]/4 for x in v]
        assert min(residual) >= 0
        need = max(0, 2*max(residual)-sum(residual))
        # Remove 'need' from the largest atom to leave at most half at each state.
        residual[residual.index(max(residual))] -= need
        assert min(residual) >= 0 and 2*max(residual) <= sum(residual)
        extra += F(count*w, norm)*need
    assert extra < q[1]
    return extra, q[1]


def copies():
    """When unmarked fourfold copying can occur, verify the boundary garbling."""
    def posterior_mass(w, gamma):
        # States are sorted within each orbit. First draw always present.
        denominator = sum(w)
        out = Counter()
        for v, count in histograms(w, 4):
            if not sum(v):
                continue
            # For n=4, count=1 iff all labels agree. In that case the single
            # likelihood is the entrywise fourth root of v.
            joint = [gamma*x/denominator**4 for x in v]
            if count == 1:
                joint = [y+(1-gamma)*isqrt(isqrt(x))/denominator
                         for x, y in zip(v, joint)]
            posterior = tuple(sorted((x/sum(joint) for x in joint), reverse=True))
            out[posterior] += count*sum(joint)/4
        assert sum(out.values()) == 1
        return out

    gamma = F(108, 155)
    fine = posterior_mass(MINUS, gamma)
    coarse = posterior_mass(PLUS, gamma)
    # Orbit mass /155, singleton, triple, partner probabilities in a pair,
    # triple inclusion probabilities. Non-flat singletons always use state 0.
    rows = [
        (54, F(31, 108), F(1, 2), (F(1, 3),)*3, (1, F(2, 3), F(2, 3), F(2, 3))),
        (32, F(11, 16), F(0), (F(3, 5), F(1, 5), F(1, 5)), (1, 1, 1, 0)),
        (15, F(0), F(3, 10), (1, 0, 0), (1, 1, F(1, 2), F(1, 2))),
        (48, F(7, 32), F(9, 32), (F(3, 8), F(3, 8), F(1, 4)), (1, 1, 1, 0)),
        (6, F(0), F(1), (1, 0, 0), (F(3, 4),)*4),
    ]
    a, b = Counter(), Counter()
    for mass, single, triple, partners, included in rows:
        pair = 1-single-triple
        assert min(single, pair, triple) >= 0
        assert sum(partners) == 1 and sum(included) == 3
        assert all(0 <= x <= 1 for x in partners+included)
        posterior = tuple(single*(i == 0)+pair*share/2+triple*included[i]/3
                          for i, share in enumerate((1,)+partners))
        a[posterior] += F(mass, 155)
        for k, weight in enumerate((single, pair, triple), 1):
            b[(F(1, k),)*k+(0,)*(4-k)] += F(mass, 155)*weight
    assert a == coarse and b == fine
    def outside(law):
        return sum(w*max(0, F(1, 3)-max(x)) for x, w in law.items())

    assert outside(coarse) == gamma/216 and outside(fine) == 0
    gain = F(58, 81)-F(23, 36)
    assert gain == F(25, 324)
    assert (F(1, 6)+F(1, 20))/(gain+F(1, 6)) == F(351, 395)
    assert F(1, 6)/(gain+F(1, 6)-F(1, 216)) == gamma
    print("unmarked copies, uniform threshold", gamma, "payment threshold", F(351, 395))


def two_bits():
    tasks = {"state": STATES, "bit": (0, 1, 0, 1), "singleton": (1, 0, 0, 0)}
    for n in range(1, 5):
        p, q = (values(w, n, tasks) for w in (PLUS, MINUS))
        assert p["state"] == [None, F(1, 2), F(1, 2), F(7, 12), F(23, 36)][n]
        assert q["state"] == [None, F(1, 3), F(4, 9), F(16, 27), F(58, 81)][n]
        assert p["bit"] == [None, F(2, 3), F(2, 3), F(20, 27), F(41, 54)][n]
        assert q["bit"] == [None, F(2, 3), F(2, 3), F(20, 27), F(22, 27)][n]
        assert p["singleton"] == [None, F(3, 4), F(19, 24), F(59, 72), F(239, 288)][n]
        assert q["singleton"] == [None, F(3, 4), F(3, 4), F(29, 36), F(31, 36)][n]
        print("reports", n, "favoring / excluding", *(f"{p[k]} / {q[k]}" for k in tasks))
    for n in range(4, 8):
        need, have = certificate(n)
        print("reports", n, "singleton mass required", need, "available", have)
    # Moving threshold counterexample. Per report, the cubed target likelihood
    # divided by the three rivals' product is at most 11/7 for minus.
    h, l = (13, 9, 9, 9), (7, 11, 11, 11)
    def ratio(w, x):
        return F(w[x]**4, prod(w))

    assert ratio(h, 0) == F(13, 9)**3 > max(ratio(l, x) for x in STATES) == F(11, 7)
    # Fixed, unbounded bet. For independent samples the factors multiply.
    def factor(w):
        return sum(w[x]*ratio(w, x) for x in STATES)/sum(w)

    assert factor(h) == F(13711, 9477) > factor(l) == F(12499, 9317)
    print("unbounded bet factors", factor(h), factor(l))


def three_bits():
    p = (17, 13, 5, 1, 17, 1, 9, 1)
    q = tuple(p[(x & 4) + 2*(x & 1) + (x >> 1 & 1)] for x in range(8))
    tasks = dict(enumerate(product((0, 1), repeat=8)))
    assert values(p, 1, tasks) == values(q, 1, tasks)
    bits = {k: tuple(bool(x & k) for x in range(8)) for k in (1, 2)}
    a, b = F(14505, 16384), F(14223, 16384)
    assert values(p, 4, bits) == {1: a, 2: b}
    assert values(q, 4, bits) == {1: b, 2: a}
    # Bhattacharyya sums enclosed in disjoint intervals via integer square roots.
    scale = 10**10
    def interval(bit):
        bound = max(sum(isqrt(p[x]*p[x ^ d]*scale**2) for x in range(8))
                    for d in range(8) if d & bit)
        return F(bound, 64*scale), F(bound+8, 64*scale)

    lo, hi = interval(1)
    ll, hh = interval(2)
    assert F(757038, 10**6) < lo < hi < F(757039, 10**6)
    assert F(818575, 10**6) < ll < hh < F(818576, 10**6)
    print("three bits, all 256 ties, four-report accuracies", a, b)


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    mixed_signs()
    n = 30
    count = 0
    for row in combinations_with_replacement(range(1, n), 3):
        if sum(row) > n:
            continue
        r = tuple(F(i, n) for i in row)
        for sign in (1, -1):
            gap = binary_certificate(r, sign)
            bound = F(1, 18-2*sign)
            assert gap <= bound and (gap == bound) == (row == (10, 10, 10))
        overlap_check(row, n)
        count += 1
    print("triples", count, "binary certificates", 2*count, "overlap tests", 31*count)
    two_bits()
    copies()
    three_bits()


if __name__ == "__main__":
    main()
