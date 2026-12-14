"""Self-checks for T250-254. Codex (GPT-6), P5-C005. Standard Python >=3.10.

Construct the experiments by splitting actual worlds. A job sign can be
fixed in the graph by global symmetry. The payoff code uses exact integers.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, product
from math import sqrt
from random import Random


def sign(v, z):
    return 1-2*((v & z).bit_count() % 2)


def graph(d):
    # Vector 0 is the fixed reference job. Jobs 0 and 1 are the endpoints.
    jobs = [0]+[1 << j for j in range(d)]
    return [x ^ y for x, y in combinations(jobs, 2)]


def split(d, cols, target):
    """Branch on every informative test. Check all reachable posteriors directly."""
    worlds = tuple(range(1 << d))
    table = {}

    @cache
    def grow(cell):
        level = d+1-len(cell).bit_length()
        assert len(cell) << level == 1 << d
        def response(e):
            total = sum(sign(e, z) for z in cell)
            assert total in (-len(cell), 0, len(cell))
            return total//len(cell)
        profile = tuple(map(response, cols))
        ys = response(target)
        table[cell] = (profile, ys, level)
        branch = []
        for e, val in zip(cols, profile):
            if val == 0:
                parts = [tuple(z for z in cell if sign(e, z) == b) for b in (1, -1)]
                branch.append(tuple(grow(p) for p in parts))
        return cell

    grow(worlds)
    # Replay uniform orbit: sample the true world, randomize uniformly over
    # translations carrying the certified cell to the actual answer.
    for cell, (x, y, rank) in table.items():
        counts = Counter(z ^ u for z in worlds for u in cell)
        assert len(counts) == len(worlds) and set(counts.values()) == {len(cell)}
        for h in worlds:
            xx, yy, rr = table[tuple(sorted(h ^ u for u in cell))]
            assert xx == tuple(sign(e, h)*v for e, v in zip(cols, x))
            assert yy == sign(target, h)*y and rr == rank
    return list(table.values())


def optimal(d, cols, target, w, c, require, stop_at=None):
    """Bellman search over all adaptive paths. May refuse to acquire target."""
    @cache
    def f(s):
        if require and len({sign(target, z) for z in s}) == 1:
            return None
        ans = Q(0)
        for e, k in zip(cols, w):
            parts = [tuple(z for z in s if sign(e, z) == b) for b in (-1, 1)]
            ans += k*Q(len(parts[0])-len(parts[1]), len(s))**2
        best = ans
        if stop_at is None or len(s) > (1 << (d-stop_at)):
            for e in cols:
                left = tuple(z for z in s if sign(e, z) == 1)
                if not left or len(left) == len(s):
                    continue
                right = tuple(z for z in s if sign(e, z) == -1)
                a, b = f(left), f(right)
                if a is not None and b is not None:
                    best = max(best, (a*len(left)+b*len(right))/len(s)-c)
        return best
    return f(tuple(range(1 << d)))


def distance(x, z, w):
    return sum(k*(v-u)**2 for v, u, k in zip(x, z, w))


def pairs(celllist, w, c):
    # Sign symmetry fixes the first cell to all positive known entries.
    cells = [(x, y, sum(k*v*v for k, v in zip(w, x))-c*r) for x, y, r in celllist]
    p0 = max(p for _, y, p in cells if not y)
    top = max(p for _, _, p in cells)
    gap = top-p0
    count = Counter()
    for x, y, p in cells:
        if min(x) < 0 or y < 0:
            continue
        for z, v, q in cells:
            d2 = distance(x, z, w)
            a, b = p-p0, q-p0
            if y*v == -1:
                count["opposite"] += 1
                assert 4*(a+c) <= sum(4*k*(u != t and u*t != 0)+2*k*(u != 0 == t)
                                        for k, u, t in zip(w, x, z))
                assert 4*(b+c) <= sum(4*k*(u != t and u*t != 0)+2*k*(t != 0 == u)
                                        for k, u, t in zip(w, x, z))
                assert d2 >= 2*(a+b)+4*c
            elif abs(y) != abs(v):
                count["one"] += 1
                assert d2 >= max(a, b)
            else:
                count["tied"] += 1
            # Exact grid, denominator N**2. Checks shape before convexification.
            for N in (5,):
                for t in range(N+1):
                    R = abs(t*y+(N-t)*v)
                    price = N*(t*a+(N-t)*b) - t*(N-t)*d2
                    assert 2*price <= max(2*gap*R*R, (gap+c)*R*(N+R)-2*c*N*N)
                    if c == 0 or gap <= 3*c:
                        assert price <= gap*R*R
    return p0, top, count


def exact():
    rng = Random(19040813)
    for d, model in product([2, 3, 4], ["graph", "binary"]):
        cols = graph(d) if model == "graph" else list(range(1, 2**d))
        target = 1 if model == "graph" else 2**d-1
        cells = split(d, cols, target)
        cases = set()
        if d == 2:
            for w in product(range(4), repeat=len(cols)):
                for c in range(4):
                    cases.add((w, c))
        else:
            for c in (0, 2, 9):
                cases.add((tuple(2 if a != target else 0 for a in cols), c))
                w = tuple(rng.randrange(5) if a != target else 0 for a in cols)
                cases.add((w, c))
        counts = Counter()
        for w, c in sorted(cases):
            p0, top, num = pairs(cells, w, c)
            counts.update(num)
            assert top == optimal(d, cols, target, w, c, False)
            assert p0 == optimal(d, cols, target, w, c, True)
            if c == 0:
                k = min(sum(k for k, e in zip(w, cols) if sign(e, b) < 0)
                        for b in range(2**d) if sign(target, b) < 0)
                assert sum(w) == top and top-p0 == k
        print(model, d, len(cells), len(cases), dict(sorted(counts.items())))


def sharp():
    for n in range(2, 129):
        for m in range(33):
            z = Q(m, 32)
            t = (1+z)/2
            p = (n-1)*t-(1-t)-2*n*t*(1-t)
            assert p == n*(z+z*z)/2-1
            if n <= 4:
                assert p <= (n-1)*z*z
            else:
                assert p <= n*n*z*z/16+n*z*z/2
                assert Q(n)*(Q(4, n)+Q(4, n)**2)/2-1 == (Q(n*n, 16)+Q(n, 2))*Q(4, n)**2
    root = (sqrt(3)-1)/2
    assert .25 < root < 1 and abs(8*root*(1+root)-4) < 1e-12
    print("parallel paths", root*root)


if __name__ == "__main__":
    assert __debug__
    sharp()
    exact()
