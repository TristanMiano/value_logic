"""Exact small checks for Propositions 184-186. No numerical integration."""
from fractions import Fraction as Q
from itertools import product, combinations
from collections import defaultdict


def pos(x):
    return max(Q(0), x)


def atomic(law, H):
    """Each row has mass p and valuations U, W."""
    assert sum(p for p, u, w in law) == 1
    mu = sum(p * u for p, u, w in law)

    def price(t, r=0):
        raw = sum(p * (u-t-r) for p, u, w in law if w > t)
        return H + raw - pos(mu-t-r)

    mass, marks = defaultdict(Q), defaultdict(Q)
    for p, u, w in law:
        mass[w] += p
        marks[w] += p*u
    knots = sorted(set(mass) | {mu})
    # Atomic inspector uses exact affine segments with all possible knots supplied.
    # Ignore zero changes. The number of actual knots is not assumed known in the proof.
    jumps, levels = {}, {}
    area = Q(0)
    cuts = [knots[0]-1, *knots, knots[-1]+1]
    assert price(cuts[-1]) == H == price(cuts[0])
    for a, b in zip(cuts, cuts[1:]):
        mid = (a+b)/2
        area += (b-a) * (price(mid)-H)
        for t in (a, mid, b):
            for h in (Q(1), Q(1, 3)):
                assert 2*price(t)-price(t, -h)-price(t, h) == pos(h-abs(t-mu))
                assert (price(t)-price(t, h)+pos(mu-t)-pos(mu-t-h))/h == sum(
                    p for p, u, w in law if w > t)
    assert 2*area == sum(p*((u-mu)**2-(u-w)**2) for p, u, w in law)
    for i, x in enumerate(knots):
        d = min(x-cuts[i], cuts[i+2]-x)/3
        left, right = (price(x-d)-price(x-2*d))/d, (price(x+d)-price(x))/d
        jumps[x] = right-left
        levels[x] = price(x) - price(x-d) - left*d
    if any(jumps.values()):
        assert [x for x in knots if jumps[x] < 0] == [mu]
        for w in mass:
            assert jumps[w] + int(w == mu) == mass[w]
            assert w - levels[w]/mass[w] == marks[w]/mass[w]
    else:
        assert not any(levels.values()) and set(mass) == {mu}


def affine(mu, h, t, r, sharp):
    """Integrate the two uniform witnesses by exact midpoint on each affine piece."""
    hi = mu+h if sharp else mu
    pieces = [(mu-h, mu, h/2 if sharp else h)]
    if sharp:
        pieces += [(mu, hi, -h/2)]
    ans = -pos(mu-t-r)
    for lo, end, intercept in pieces:
        z = max(lo, t)
        if z < end:
            u = z + end - mu + intercept
            ans += (end-z)*(u-t-r)/(hi-mu+h)
    return ans


def grid():
    """Exhaust all integer centers up to translation for small integer grids.
    Distances beyond 2h+2d have disjoint support and need no enumeration.
    """
    n = 0
    for h, d in product(range(1, 17), range(1, 15)):
        extremal = [0]*(h+1)
        for x in range(d):
            for y in range(x, x+2*h+2*d+1):
                diff = max(abs(max(0, h-abs(t-x))-max(0, h-abs(t-y)))
                           for t in range(-h-d, y+h+d+1) if t % d == 0)
                extremal[diff] = max(extremal[diff], y-x)
                n += 1
        for b in range(h+1):
            if 2*b >= 2*h-d:
                # Half-steps may not be integers. Check the distant exact midpoint pair.
                for i in (0, 1, 10**5, 10**5+1):
                    assert pos(h-abs(i*d-Q(d, 2))) <= b
                    assert pos(h-abs(i*d-Q(d, 2)-10**5*d)) <= b
            else:
                assert max(extremal[:b+1]) == max(b, (b//d)*d + 2*max(0, d-h+b))
    return n


if __name__ == '__main__':
    count = 0
    for law in combinations(product(map(Q, (-1, 0, 1)), repeat=2), 3):
        for weights in ((1, 2, 3), (2, 2, 2)):
            atomic([(Q(n, 6), u, w) for (u, w), n in zip(law, weights)], Q(-3, 7))
            count += 1
    for u in map(Q, (-2, 0, 1)):
        atomic([(Q(1), u, u)], Q(1))
        count += 1
    checks = 0
    for mu, h in product([Q(0), Q(2, 3), Q(-4), Q(10**7)], [Q(1), Q(2, 7), Q(4)]):
        for i in range(-35, 36):
            t = mu+h*Q(i, 17)
            assert affine(mu, h, t, 0, False) == affine(mu, h, t, h, False) == 0
            assert tuple(affine(mu, h, t, r, True) for r in (-h, 0, h)) == tuple(
                sign*pos(h-abs(t-mu))/4 for sign in (-1, 1, -1))
            checks += 1
    print('atomic laws', count, 'uniform witness pairs', checks, 'sampled peak pairs', grid())
