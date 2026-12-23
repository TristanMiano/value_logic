"""Reproduce the P7-C012 keeper comparisons, deterministic, standard library only."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

STAR = ((0, 1), (0, 2), (0, 3))
TRIANGLE = ((0, 1), (0, 2), (1, 2))
LOW, HIGH = F(5, 16), F(3, 4)


def worlds(rates):
    for bits in product((0, 1), repeat=len(rates)):
        yield bits, prod(p if bit else 1 - p for p, bit in zip(rates, bits))


def prices(rates, layout):
    # Double each reservation bid.
    law = defaultdict(F)
    for bits, mass in worlds(rates):
        law[tuple(bits[i] + bits[j] for i, j in layout)] += mass
    assert sum(law.values()) == 1
    return law


def project(law, group):
    out = defaultdict(F)
    for bids, mass in law.items():
        out[tuple(bids[i] for i in group)] += mass
    return out


def gains(law, cost):
    approve, correction = F(), F()
    for bid, mass in law.items():
        if min(bid) > 2 * cost:
            approve += mass
        elif bid[0] > 2 * cost:
            correction += mass * (F(bid[0], 2) - cost)
    return approve, correction


def uniform(law):
    # Price interval where A wants the lamp and lacks unanimous consent.
    return sum(mass * (F(bid[0] - min(bid), 2))**2 / 2
               for bid, mass in law.items())


def count_panels():
    for m in range(2, 9):
        indices = range(m)
        odd, even = (Counter() for _ in range(2))
        for subset in product((0, 1), repeat=m):
            if sum(subset):
                (odd if sum(subset) % 2 else even)[subset] = 1
        assert len(even) + 1 == len(odd) == 2**(m-1)
        # Agreement for every maximal proper projection implies all smaller ones.
        for g in combinations(indices, m - 1):
            l, r = project(odd, g), project(even, g)
            l.pop((0,) * len(g), None)
            r.pop((0,) * len(g), None)
            assert l == r
    print("Odd/even witness projections agree for 2 through 8 keepers")


def check_reviews():
    for p in (F(1, 3), F(1, 2), F(3, 4)):
        for a, b in ((p, p), (p, 1-p), (F(2, 7), F(5, 7))):
            for c in (F(1, 8), F(1, 2), F(7, 8)):
                values = [(a*x[0]+(1-a)*x[1], mass) for x, mass in worlds((p, b))]
                mu = sum(v*m for v, m in values)
                assert mu*(1-c) - sum(m*max(v-c, 0) for v, m in values) == sum(
                    m*min((1-c)*v, c*(1-v)) for v, m in values)
    for n in (1, 4):
        perfect = F()
        for x, mass in worlds((F(1, 2),) * n):
            value = F(4*sum(x), n)
            perfect += mass * value**2 / 8
        assert perfect - F(2**2, 8) == F(1, 2*n)
        print("Value of inspection before uniform fee,", n, "uses:", perfect-F(1, 2))


def check_votes():
    for p in (F(1, 7), F(1, 2), F(3, 4)):
        star, tri = prices([p]*4, STAR), prices([p]*3, TRIANGLE)
        for g in combinations(range(3), 2):
            assert project(star, g) == project(tri, g)
        assert gains(star, LOW)[0] - gains(tri, LOW)[0] == p*(1-p)**3
        assert gains(star, HIGH)[0] - gains(tri, HIGH)[0] == -p**3*(1-p)
    star, tri = prices([F(1, 2)]*4, STAR), prices([F(1, 2)]*3, TRIANGLE)
    assert len(tri) == 8
    assert all(m == F(1, 8) and sum(x) % 2 == 0 for x, m in tri.items())
    assert {x: 2*m for x, m in star.items() if sum(x) % 2 == 0} == tri
    for label, law, v in (("star", star, (9, 1, 9, 12)), ("triangle", tri, (8, 2, 12, 8))):
        lo, hi = gains(law, LOW), gains(law, HIGH)
        assert (16*lo[0], 16*hi[0], 256*lo[1], 256*hi[1]) == v
        assert uniform(law) == F(3, 64)
        print(label, "low, high (unanimity, correction)", *lo, *hi, "uniform", uniform(law))
    # Belief over likelihood masses. Each record is fresh and anonymous across nights.
    paths = {(F(1, 2), F(1, 2)): 1}
    for n in range(9):
        risk = sum(m*min(3*s, 4*t)/256 for (s, t), m in paths.items())
        assert risk == F(3, 512*2**n)
        next_paths = Counter()
        for (s, t), m in paths.items():
            for x, ps in star.items():
                next_paths[s*ps, t*tri.get(x, 0)] += m
        paths = next_paths
    print("Bayes loss checked for 0 through 8 records")


def check_perturbation():
    delta = F(1, 512)
    p = [F(1, 2) + j*delta/3 for j in range(4)]
    star, tri = prices(p, STAR), prices(p[:3], TRIANGLE)
    for law, sign in ((star, 1), (tri, -1)):
        assert sign * (gains(law, HIGH)[1]-gains(law, LOW)[1]) >= F(3, 256)-7*delta/4 > 0
    assert sum(m for x, m in star.items() if sum(x) % 2) == F(1, 2)
    assert all(sum(x) % 2 == 0 for x in tri)
    tv_bound = F(2271, 10000)
    assert (1-4*delta**2)**(-3*4096) - 1 < (2*tv_bound)**2
    print("Error lower bound for 4096 pairs:", (1-tv_bound)/2, "six triple rule:", F(1, 128))


if __name__ == "__main__":
    check_reviews()
    check_votes()
    check_perturbation()
    count_panels()
