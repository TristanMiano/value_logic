"""Recheck the covariance inversion and two-length referral designs. Python 3."""
from fractions import Fraction as F
from itertools import product
from math import comb
import sys


def check_inversion():
    count = 0
    signs = list(product([-1, 1], repeat=2))
    for cells in product(range(5), repeat=4):
        n = sum(cells)
        if not n:
            continue
        weights = [F(c, n) for c in cells]
        u = sum(a * p for (a, b), p in zip(signs, weights))
        c = sum((a - u) * b * p for (a, b), p in zip(signs, weights))
        for beta in (F(1), F(1, 2), F(1, 1000)):
            mu = {}
            for y in (-1, 1):
                law = [(a, p * (1 + beta * y * b) / 2)
                       for (a, b), p in zip(signs, weights)]
                q = sum(p for a, p in law)
                mu[y] = sum(a * p for a, p in law) / q if q else F(-1)
            x, y = mu[1] - u, u - mu[-1]
            assert (2*x*y/(x+y) if x*y > 0 else 0) == beta*c
            count += 1
    print("Exact covariance checks", count)


def odd(n, j, l):
    return F(sum(comb(l, i)*comb(n-l, j-i)
                 for i in range(1, j+1, 2)), comb(n, j))


def design(n, x):
    # The marginal cost x^(-j-1)-x^(-j) increases with j.
    # Stop only when both minima can no longer improve.
    j = 1
    while x*j + x > j:
        j += 1
    s = j
    alpha = x**(-s) / s
    while (x**(-1)-1)*x**(-j) < alpha:
        j += 1
    b, t = min((x**(-l)-alpha*l, l) for l in range(j+2) if (l-s) % 2)
    if max(s, t) > n:
        return s, t, 1/(n*alpha+b), None, None
    w = {s: F(n-t, s), t: F(1)}
    z = 1/(n*alpha+b)
    assert sum(z*w[k]*x**(-k) for k in w) == 1
    both = []
    for l in range(1, n+1):
        sep = sum(w[k] * odd(n, k, l) for k in w)
        both.extend((sep, sum(w.values()) - sep))
    return s, t, z, z*x**(-s)*w[s], min(both)


def independent_lp(n, x, full):
    # Full LP uses raw subsets; reduced LP uses lengths only.
    from scipy.optimize import linprog
    labels = list(range(1 << n)) if full else list(range(n+1))
    rows = []
    for v in labels[1:]:
        if full:
            h = [(j & v).bit_count() % 2 for j in labels]
        else:
            h = [odd(n, j, v) for j in labels]
        for u in (0, 1):
            rows.append([-float(x**(j.bit_count() if full else j) *
                                (1-h[j] if u else h[j])) for j in labels] + [1])
    out = linprog([0.]*len(labels)+[-1.], A_ub=rows, b_ub=[0.]*len(rows),
                  A_eq=[[1.]*len(labels)+[0.]], b_eq=[1.], method="highs")
    assert out.success
    return -out.fun


def channels():
    # Enumerate deterministic partitions, computing conditional means directly.
    pairs = list(product([-1, 1], repeat=2))
    cases = 0
    for c in [F(i, 10) for i in range(-9, 10)]:
        prior = [(1+c*u*v)/4 for u, v in pairs]
        for h in [F(101, 100), F(2), F(5)]:
            for priority in [0, 1]:
                high = [h if j == priority else F(1) for j in [0, 1]]
                best = []
                for outputs in product([-1, 1], repeat=4):
                    value = F(0)
                    for y in (-1, 1):
                        weights = [w if b == y else 0 for w, b in zip(prior, outputs)]
                        p = sum(weights)
                        if not p:
                            continue
                        for j in [0, 1]:
                            mean = sum(w*x[j] for w, x in zip(weights, pairs))/p
                            value += p*high[j]*mean**2
                    assert value <= h+c*c
                    if value == h+c*c:
                        best.append(outputs)
                    cases += 1
                assert set(best) == {tuple(s*x[priority] for x in pairs)
                                     for s in [-1, 1]}
    print("Channel checks", cases)
    r = F(4, 5)
    rows = []
    for theta, pi, key, u, grade in product([-1, 1], repeat=5):
        z = theta*pi
        v = theta*u*grade
        rows.append(((1+r*pi*grade)/32, theta, pi, key, key*z,
                     key*u, key*z*v, u, v))
    for j in [0, 1]:
        for state in [-1, 1]:
            take = [row for row in rows if row[3+j] == state]
            for theta, pi in pairs:
                assert sum(row[0] for row in take if row[1:3] == (theta, pi)) == F(1, 8)
            for pr in [0, 1]:
                for bit in [-1, 1]:
                    cell = [row for row in take if row[5+pr] == bit]
                    mean = sum(row[0]*row[7+j] for row in cell)/sum(row[0] for row in cell)
                    assert mean == state*bit*(1 if pr == j else r)
    print("Masked advice checks passed")
    for p in [F(1, 10), F(9, 10)]:
        gap, size = min((sum(z*F(81, 100)**j*odd(100, j, l)
                             for j, z in [(4, 1-p), (5, p)]), l)
                        for l in range(1, 101))
        print("Known orientation", p, float(gap), size)


def memory():
    # Cells are (bias, relative orientation).
    cells = list(product([-1, 1], repeat=2))
    assignments = list(product([-1, 1], repeat=4))
    h, r, p = F(2), F(4, 5), F(1, 2)

    def explained(keys, target):
        return sum(F(sum(value for value, key in zip(target, keys) if key == k)**2,
                     4*keys.count(k)) for k in set(keys))

    pi, z = zip(*cells)
    theta = tuple(x*y for x, y in cells)
    test = []
    for left, right in product(assignments, repeat=2):
        a, b = explained(left, pi), explained(right, pi)
        c = explained(list(zip(left, right)), z)
        assert a+b+c <= 2
        # Original names, averaged over roles and fresh signs.
        raw = p*(h*explained(left, theta)+r*r*b)
        raw += (1-p)*(h+r*r*explained(left, z))
        test.append((a+b, c, raw))

    for lam in [F(0), F(1, 2), F(1), F(3, 2), F(2)]:
        pool = max(h+r*r*(c+lam*share) for share, c, raw in test)
        verified = max(raw+lam*r*r*share for share, c, raw in test)
        assert pool == h+r*r*max(1+lam, 2*lam)
        assert verified == (1-p)*h+(p+lam)*r*r+max(p*h,(1-p)*r*r,lam*r*r)
        print("Successor weight, pooling bound, raw optimum", lam, pool/8, verified/8)


def main():
    memory()
    channels()
    check_inversion()
    print("d  r^2 main correction  guarantee  main_share  feasible")
    grid = (F(1, 4), F(4, 9), F(16, 25), F(3, 4), F(81, 100), F(9, 10))
    for x in grid:
        n = 100
        s, t, z, p, low = design(n, x)
        assert low == 1
        print(n, x, s, t, float(z), float(p), low == 1)
    if "--lp" in sys.argv:
        counts = [0, 0, 0]
        for x in grid:
            for n in [1, 2, 3, 4, 5, 6, 7, 8, 11, 20, 100]:
                s, t, z, p, low = design(n, x)
                opt = independent_lp(n, x, False)
                assert opt <= float(z)+1e-7
                if n <= 7:
                    unrestricted = independent_lp(n, x, True)
                    assert abs(unrestricted-opt) < 1e-7
                    counts[0] += 1
                if low == 1:
                    assert abs(opt-float(z)) < 1e-7
                    counts[1] += 1
                else:
                    counts[2] += 1
                    if n == 3 and x == F(81, 100):
                        print("Small exception", n, x, opt, float(z))
        print("Full LPs, verified designs, outside construction", counts)


if __name__ == "__main__":
    main()
