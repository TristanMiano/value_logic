"""Exact review panel checks. P7-C012, Codex (GPT-6), 2026-12-22.

Use Fractions or decimal strings. Binary floats are read as printed decimal
strings. No pruning of small coefficients. Python standard library.
"""
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random


def panel(t, lo, hi):
    x, l, u = ((Q(0), *(Q(str(z)) for z in row), Q(0)) for row in (t, lo, hi))
    x = (*x[:-1], Q(1))
    if not (len(l) == len(u) == len(x) and all(a < b for a, b in zip(x, x[1:]))):
        raise ValueError("Use equal lengths and strictly increasing interior thresholds")
    return x, tuple(max(Q(0), z) for z in l), u


def interval(t, lo, hi):
    """Return the sharp mean interval or None, without a minimum peak."""
    x, l, u = panel(t, lo, hi)
    if any(a > b for a, b in zip(l, u)):
        return None
    left, right = Q(0), Q(1)
    for i, j, k in combinations(range(len(x)), 3):
        a, c, b = x[i], x[j], x[k]
        excess = (b-a)*l[j] - (b-c)*u[i] - (c-a)*u[k]
        if excess > 0:
            left = max(left, a + excess/(b-c))
            right = min(right, b - excess/(c-a))
            if left > right:
                return None
    return left, right


def witness(t, lo, hi, mean):
    """Exact masses on (0, *t, 1) at feasible mean via all spanning chords."""
    x, l, u = panel(t, lo, hi)
    m = Q(str(mean))
    bounds = interval(t, lo, hi)
    if bounds is None or not bounds[0] <= m <= bounds[1]:
        raise ValueError("infeasible mean")
    h = [v + max(m-z, 0) for z, v in zip(x, u)]
    line = [min(((b-y)*ha + (y-a)*hb)/(b-a)
                for (a, ha), (b, hb) in combinations(zip(x, h), 2) if a <= y <= b)
            for y in x]
    slopes = [-1, *((w-v)/(b-a) for a, b, v, w in zip(x, x[1:], line, line[1:])), 0]
    mass = tuple(w-v for v, w in zip(slopes, slopes[1:]))
    assert min(mass) >= 0 and sum(mass) == 1 and sum(p*z for p, z in zip(mass, x)) == m
    for c, low, high in zip(x, l, u):
        price = sum(p*max(z-c, 0) for p, z in zip(mass, x)) - max(m-c, 0)
        assert low <= price <= high
    return mass


def peak_bound(x, u, m):
    """Largest peak at a feasible mean m. Inputs x,u include endpoints."""
    return min(((m-a)*(b-m) + ua*(b-m) + ub*(m-a))/(b-a)
               for (a, ua), (b, ub) in combinations(zip(x, u), 2)
               if a <= m <= b)


def hidden(t, caps):
    """Return maximum peak and a law (p,x,y) of mass p at x and 1-p at y.

    Only 0 <= J(t_i) <= caps_i is imposed. Candidates include vertices of
    every quadratic and ties between supporting lines on either side.
    """
    x, _, u = panel(t, [0]*len(t), caps)
    if min(u) < 0:
        raise ValueError("negative cap")
    out = Q(0), None
    pts = list(zip(x, u))
    for k in range(1, len(x)):
        left, right = pts[:k], pts[k:]
        candidates = {(b-a+ub-ua)/(2*(b-a))
                      for (a, ua), (b, ub) in product(left, right)}
        candidates.update((ub-ua)/(b-a)
                          for (a, ua), (b, ub) in combinations(left, 2))
        candidates.update(1 + (ub-ua)/(b-a)
                          for (a, ua), (b, ub) in combinations(right, 2))
        for p in sorted(candidates):
            if 0 < p < 1:
                a = max(z - v/p for z, v in left)
                b = min(z + v/(1-p) for z, v in right)
                value = p*(1-p)*(b-a)
                if value > out[0]:
                    out = value, (p, a, b)
    return out


def eliminate(t, lo, hi):
    """Independent exact elimination of mass variables to verify interval().

    Round the law to the threshold grid preserving conditional means. Fix
    a mean cell. Each row represents a nonnegative affine form with constant
    first, then mean, then masses at interior grid points.
    """
    x, l, u = panel(t, lo, hi)
    z = x[1:-1]
    zero, one = Q(0), Q(1)
    pieces = []
    for a, b in zip(x, x[1:]):
        pad = (zero,)*len(z)
        rows = {(-a, one, *pad), (b, -one, *pad),
                (one, -one, *(v-1 for v in z)), (zero, one, *(-v for v in z))}
        rows.update((zero, zero, *(Q(v == p) for v in z)) for p in z)
        for c, low, high in zip(z, l[1:-1], u[1:-1]):
            # J(c) equals tent risk at m less average tent risk at grid points.
            alpha, beta = (zero, 1-c) if b <= c else (c, -c)
            slopes = [min((1-c)*v, c*(1-v)) for v in z]
            rows.add((alpha-low, beta, *(-s for s in slopes)))
            rows.add((high-alpha, -beta, *slopes))
        for _ in z:
            pos, neg, keep = set(), set(), set()
            for row in rows:
                c = row[-1]
                if c == 0:
                    keep.add(row[:-1])
                else:
                    group = pos if c > 0 else neg
                    group.add(tuple(r/abs(c) for r in row[:-1]))
            rows = keep | {tuple(v+w for v, w in zip(r, s)) for r, s in product(pos, neg)}
        if any(d < 0 and c == 0 for d, c in rows):
            continue
        low = max(-d/c for d, c in rows if c > 0)
        high = min(-d/c for d, c in rows if c < 0)
        if low <= high:
            if pieces:
                assert low <= pieces[-1][1]
            pieces.append((low, high))
    return (pieces[0][0], pieces[-1][1]) if pieces else None


def run():
    rng = Random(120042)
    count = 0
    for j in range(160):
        t = sorted(Q(i, 32) for i in rng.sample(range(1, 32), 1+j % 3))
        if j % 2:
            sample = [Q(rng.randrange(65), 64) for _ in range(5)]
            m = sum(sample)/len(sample)
            q = [sum(max(z-c, 0) for z in sample)/len(sample)-max(m-c, 0) for c in t]
        else:
            q = [Q(rng.randrange(45), 256) for _ in t]
        e = [Q(rng.randrange(7), 512) if j % 4 < 2 else Q(0) for _ in t]
        lo, hi = [v-w for v, w in zip(q, e)], [v+w for v, w in zip(q, e)]
        bounds = interval(t, lo, hi)
        assert bounds == eliminate(t, lo, hi)
        if bounds:
            for mean in (*bounds, sum(bounds)/2):
                witness(t, lo, hi, mean)
            count += 1
    print("exact elimination:", count, "feasible,", 160-count, "rejected")
    t, q = ['0.25', '0.5', '0.75'], [0, '1e-15', 0]
    assert interval(t, q, q) == eliminate(t, q, q) == (
        Q('0.250000000000002'), Q('0.749999999999998'))
    witness(t, q, q, "0.250000000000002")
    print("small positive bid:", *(float(v) for v in interval(t, q, q)))
    for j in range(120):
        t = sorted(Q(i, 32) for i in rng.sample(range(1, 32), j % 6))
        c = [Q(rng.randrange(25), 256) if j % 4 else Q(0) for _ in t]
        x, _, u = panel(t, [0]*len(t), c)
        best, (p, a, b) = hidden(t, c)
        m = p*a + (1-p)*b
        assert 0 <= a < m < b <= 1
        for v, cap in zip(x, u):
            assert p*max(a-v, 0) + (1-p)*max(b-v, 0) - max(m-v, 0) <= cap
        assert peak_bound(x, u, m) == best
        assert all(peak_bound(x, u, Q(i, 64)) <= best for i in range(65))
        if not any(c):
            assert best == max(r-l for l, r in zip(x, x[1:]))/4
    print("120 hidden peaks, exact witnesses and chord checks")
    for t in (['0.25', '0.5', '0.75'], ['0.49', '0.5', '0.51'], ['0.5']):
        for e in ('0', '0.02'):
            print(t, "cap", e, "peak and law", hidden(t, [e]*len(t)))

    d = Q('0.269257216')
    assert hidden([d, Q(1, 2), 1-d], [Q(1, 50)]*3)[0] < Q('0.077685697')


if __name__ == '__main__':
    run()
