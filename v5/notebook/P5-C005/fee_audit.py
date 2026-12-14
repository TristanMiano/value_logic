"""T345-347. Direct cell checks. P5-C005, Codex (GPT-6)."""
from fractions import Fraction as Q
from math import comb, log2, ceil


def score(b, d):
    p = {(u, s): Q(1, 2)+b*u+d*s for u in (-1, 1) for s in (-1, 1)}
    cuts = sorted({Q(0), Q(1), *p.values()})
    def gain(keep):
        law = {}
        for j, (l, r) in enumerate(zip(cuts, cuts[1:])):
            for (u, s), v in p.items():
                key = keep(j, v >= r, u, s)
                a, w = law.get(key, (0, 0))
                law[key] = a+(r-l)*s/4, w+(r-l)/4
        return sum(a*a/w for a, w in law.values())
    assert gain(lambda j, act, u, s: act) == 4*d*d
    assert gain(lambda j, act, u, s: (j, act)) == 4*d/3
    assert gain(lambda j, act, u, s: (j, act, u)) == 2*d
    assert gain(lambda j, act, u, s: s) == 1


def rate(v):
    p = (1-float(v)**.5)/2
    return 1+p*log2(p)+(1-p)*log2(1-p)


if __name__ == "__main__":
    tested = 0
    for b in range(1, 50):
        for d in range(1, min(b, 49-b)+1):
            score(Q(b, 100), Q(d, 100))
            tested += 1
    print(tested, "grids")
    h = Q(comb(99, 49), 2**100)
    d, gamma = Q(1, 10), Q(1, 2)
    base = 4*d*d
    print('full', float(base*h*h))
    for gain, blocks, levels, extra in (
        (base, 2, 1, 0), (4*d/3, 6, 2, 1), (Q(1), 50, 1, 1)
    ):
        assert gain/blocks >= gamma*base
        n = levels*blocks*2**ceil(Q(100, blocks))+extra
        print(100*rate(gamma*base/gain), (n-1).bit_length(), n)
