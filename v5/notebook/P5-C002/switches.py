"""Exact composition calculations for verification after predicting changes.
Codex (GPT-6), P5-C002. Only Python's standard library is required.
"""
from math import isqrt, prod
from fractions import Fraction
from itertools import combinations


SCALE = 10**18


def moments(n, s, a, m):
    """E[(a+V)^j] / n^j, j <= m, for V beta-binomial(n-s,a,s-a).
    Return integer numerators with denominator rising(s,m) * n^j.
    """
    den = prod(range(s, s + m))
    f = [den]
    for j in range(m):
        f.append(f[-1] * (n-s-j) * (a+j) // (s+j))
    # Coefficients in the basis of falling factorials.
    c, out = [1], [den]
    for _ in range(m):
        c = [(a+j)*v + (c[j-1] if j else 0) for j, v in enumerate(c)] + [c[-1]]
        out.append(sum(u*v for u, v in zip(c, f)))
    return den, out


def random_one(n, w):
    """Expected squared normalized inner product for two posterior draws."""
    z = Fraction(w)
    for s in range(2, w+1):
        mean2 = Fraction(s % 2, s*s)
        variance = (1-mean2)*Fraction(n-s, n*(s+1))
        z += 2*(w+1-s)*(mean2+variance)
    return z/(w*w)


def spot_losses(n, w, budgets):
    """Rigorous upper bounds on 1-G for independent spot checks."""
    assert all(b > 0 for b in budgets)
    out = [0 for b in budgets]
    for s in range(2, w+1):
        for a in (s//2, (s+1)//2):
            den, vals = moments(n, s, a, max(budgets)+1)
            for i, b in enumerate(budgets):
                num = (n*vals[b]-vals[b+1])*2*(w+1-s)
                assert num >= 0
                divisor = den*w*n**(b+1)
                out[i] += (num*SCALE + divisor - 1)//divisor
    return [Fraction(u, SCALE) for u in out]


def check_small():
    # All nonempty subsets of possible switches, no beta-mixture calculation.
    for n in range(2, 12):
        for k in range(1, n):
            pos = []
            for edges in combinations(range(1, n), k):
                pos.append(sum(sum(i <= t for i in edges) % 2 == 0 for t in range(n)))
            den, nums = moments(n, k+1, (k+2)//2, 9)
            for j, num in enumerate(nums):
                assert num * len(pos) == sum(v**j for v in pos) * den
            corr = Fraction(sum((2*v-n)**2 for v in pos), len(pos)*n*n)
            s = k+1
            mu2 = Fraction(s % 2, s*s)
            assert corr == mu2 + (1-mu2)*Fraction(n-s, n*(s+1))
    # Enumerate all orders, all posterior cells following b signs, b=1,2,3.
    from itertools import permutations, product
    from math import factorial
    for n in range(2, 7):
        losses = spot_losses(n, n, [1, 2, 3])
        scores = [0]*3
        for p in permutations(range(1, n)):
            files = []
            for r in range(n):
                v = [1]
                for j in p:
                    v.append(v[-1]*(-1 if j <= r else 1))
                files.extend((v, [-x for x in v]))
            for b in (1, 2, 3):
                for tests in product(range(n), repeat=b):
                    cells = {}
                    for v in files:
                        cells.setdefault(tuple(v[i] for i in tests), []).append(v)
                    for cell in cells.values():
                        scores[b-1] += Fraction(sum(sum(t)**2 for t in zip(*cell)), len(cell))
        for b, score in enumerate(scores, 1):
            gain = score/(2*n*n*factorial(n-1)*n**b)
            if b == 1:
                assert gain == random_one(n, n)
            assert gain >= 1-losses[b-1]
    print("Small composition, posterior and price checks passed")


if __name__ == "__main__":
    check_small()
    for r in (4, 8, 12, 14):
        w = 2**r
        n = 1024*w
        budgets = [r+3, r+6, r+8]
        z = random_one(n, w)
        print("n, width, one uniform, any binary ceiling", n, w,
              "%.8f" % float(z), "%.8f" % float(z)**.5)
        ceiling = (1 + isqrt(z.numerator * 10**12 // z.denominator))
        assert z < Fraction(ceiling, 10**6)**2
        print("upper millionths", ceiling)
        for b, loss in zip(budgets, spot_losses(n, w, budgets)):
            print("b, gain lower millionths, per check", b,
                  (1-loss)*10**6//1, (1-loss)*10**6//b)
            if r == 14 and b == 17:
                assert (1-loss)/b > Fraction(47, 1000) > Fraction(33, 1000) > Fraction(ceiling, 10**6)
