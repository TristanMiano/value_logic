"""Check exact constructions in the accompanying note. Standard library only."""
from fractions import Fraction as F
from itertools import product
from statistics import mean


def price(h, p, b):
    scores = [x+b*y for x, y in zip(h, p)]
    m = mean(scores)
    return m, mean(max(v-m, F(0)) for v in scores)


def verify():
    # Three signs: same positive, same negative, opposite across the middle.
    p = [F(0), F(1, 7), F(1, 3), F(1, 2)]
    for k in [F(1, 2), F(-3), F(-1, 2), F(-2, 3)]:
        h = [F(1, 4)+k*x for x in p]
        m0, d0 = price(h, p, 0)
        m1, d1 = price(h, p, 1)
        for j in range(1, 10):
            b = F(j, 10)
            m, d = price(h, p, b)
            assert m == (1-b)*m0+b*m1
            assert (d > max((1-b)*d0, b*d1)) == (k*(k+1) > 0)
        candidates = [d0/(d0-s*d1) for s in (-1, 1) if d0 != s*d1]
        assert [b for b in candidates if price(h, p, b)[1] == 0] == [-k]
        assert price(h, p, -k)[0] == F(1, 4)

    w = (-4, -3, -1, 1, 3, 4)
    h = [F(4+i, 32) for i in w]
    for swapped, perm in enumerate([w, (-4, -1, -3, 1, 3, 4)]):
        y = [F(12+3*i, 32) for i in perm]
        assert sorted(y) == [F(12+3*i, 32) for i in w]
        p = [v-u for u, v in zip(h, y)]
        assert all(0 <= x <= 1 for x in p)
        for j in range(101):
            b = F(j, 100)
            assert price(h, p, b) == ((4+8*b)/32, (1+2*b)/24)
        direct = mean([u for u, v in zip(h, p) if v == 0])
        assert direct == (F(3, 64) if swapped else 0)
        assert price(h, p, F(-1, 2)) == (0, F(1, 64) if swapped else 0)

    # For any price, each conditional mean deviation times the mass of
    # that group is bounded by the expected positive centered deviation.
    n = 0
    for h in product([F(0), F(1, 3), F(1)], repeat=4):
        for p in product([F(0), F(1, 2), F(1)], repeat=4):
            if 0 not in p:
                continue
            direct = mean([u for u, v in zip(h, p) if v == 0])
            for b in [F(-1), F(0), F(3, 4)]:
                m, d = price(h, p, b)
                assert F(p.count(0), 4)*abs(direct-m) <= d
                n += 1
    print("Signs, cancellation, peak alias and", n, "conditional bounds passed.")


if __name__ == "__main__":
    verify()
