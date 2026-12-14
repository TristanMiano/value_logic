"""Check T319-324 on finite markets, directly enumerating response rules.

No external inputs. The exact checks use Fractions, the program over
all response rules uses SciPy/HiGHS, independently of the pair reduction.
"""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import prod
import numpy as np
from scipy.optimize import linprog


def hinge():
    trials = 0
    for k in range(1, 11):
        for m in map(F, range(38)):
            m /= 37
            for u in map(F, range(30)):
                u /= 29
                grid = sum(max(m-(j+u)/k, F(0)) for j in range(k))/k
                d = k*k*(grid-m*m/2) - k*(F(1, 2)-u)*m
                x = (k*m) % 1
                assert d == max(x-u, 0)-x*x/2-(F(1, 2)-u)*x
                assert d <= (u-F(1, 2))**2/2
                trials += 1
    print("exact hinge trials", trials)


def parity(m):
    b = F(1, 2**(m+4))
    t = [F(0)] + [b**(m+1-j) for j in range(1, m+1)]
    words = list(product([0, 1], repeat=m))
    # Enumerate all omissions and all strings rather than assume k-wise secrecy.
    for j in range(m):
        counts = {}
        for w in words:
            key = w[:j]+w[j+1:]
            counts[key] = counts.get(key, 0) + (-1)**sum(w)
        assert not any(counts.values())
    loss = weight = 0
    rows = [0]*(m+1)
    for w in words:
        if sum(w) % 2:
            last = max(i+1 for i, bit in enumerate(w) if bit)
            rows[last] += 1
            a, z = 2/t[last]**2, t[last]
        else:
            a, z = (2 if any(w) else 2/t[1]**2), 0
        weight += a
        for i, bit in enumerate(w):
            if bit != (z >= t[i+1]):
                loss += a*(t[i+1]-t[i])*abs((t[i]+t[i+1])/2-z)
    assert rows[1:] == [1]+[2**i for i in range(m-1)]
    assert loss < F(1, 8)
    # One unit of the first row, all other units from the flexible row.
    base = sum(n*x*x/(1+x*x) for n, x in zip(rows[1:], t[1:]))
    full = base+min(x*x/(t[1]**2+x*x)-x*x/(1+x*x) for x in t[1:])
    assert full >= F(1, 2)
    h = 1/weight
    print("m", m, "h", float(h), "relative loss of parity plan",
          float(loss/full), "ordered probe frequency", float(prod(x/2 for x in t[1:])))


def optimize(u, signed, k):
    # Conditional mixture weights for each signal and deterministic action vector.
    n, m = u.shape
    words = np.array(list(product([0., 1.], repeat=m)))
    payoff = (u @ words.T).ravel()
    rows = [np.kron(np.eye(n), np.ones((1, len(words))))]
    # All Boolean joint moments through degree k plus normalization determine
    # the joint laws. Repeated identical requests do not read a fresh plan.
    moments = [words[:, ix].prod(axis=1)
               for j in range(1, k+1) for ix in combinations(range(m), j)]
    for v in np.atleast_2d(signed):
        rows.append(np.kron(v, np.array(moments)))
    eq = np.vstack(rows)
    rhs = np.zeros(len(eq))
    rhs[:n] = 1
    fit = linprog(-payoff, A_eq=eq, b_eq=rhs, bounds=(0, None), method="highs")
    assert fit.success and np.abs(eq @ fit.x - rhs).max() < 1e-7
    assert abs(fit.fun - fit.eqlin.marginals @ rhs) < 1e-7
    return np.maximum(u, 0).sum() + fit.fun


def exact_assignment(a, z):
    # Balanced two-by-two market. Integrate by enumerating all deterministic
    # h-balanced action patterns and intersecting their payoff lines.
    w = [bits for bits in product([0, 1], repeat=4) if sum(bits[:2]) == sum(bits[2:])]
    lines = [(sum(s*x*v for s, x, v in zip(bits, a, z)),
              sum(s*x for s, x in zip(bits, a))) for bits in w]
    cuts = {F(0), F(1)}
    for (l, r), (p, q) in combinations(lines, 2):
        if r != q and 0 < (l-p)/(r-q) < 1:
            cuts.add((l-p)/(r-q))
    cuts = sorted(cuts)
    profit = sum((y-x)*max(l-r*(x+y)/2 for l, r in lines) for x, y in zip(cuts, cuts[1:]))
    w = sum(x*v*v/2 for x, v in zip(a, z))
    full = max(sum((a[i]*z[i]+a[j]*z[j])**2/(2*(a[i]+a[j]))
                   for i, j in enumerate(js)) for js in permutations(range(2, 4)))
    return (w-profit)/sum(a), (w-full)/sum(a)


def examples():
    a = list(map(F, [8, 2, 4, 4]))
    z = [F(1, 2), F(1, 2), F(1), F(0)]
    assert exact_assignment(a, z) == (F(1, 54), F(1, 36))
    # Discretize at [0, 1/6, 1/3, 1/2, 2/3, 5/6, 1].
    # Includes every common pair threshold and the one-visit changes.
    t = (np.arange(6)+0.5)/6
    u = np.array([float(x)*(float(v)-t)/108 for x, v in zip(a, z)])
    result = [optimize(u, [1, 1, -1, -1], k) for k in (1, 2, 6)]
    assert np.allclose(result, [1/54, 1/36, 1/36])
    print("finite grid, four clues", result)

    rng = np.random.default_rng(52424)
    n_change = 0
    for trial in range(100):
        a = list(map(F, rng.integers(2, 30, size=4).tolist()))
        z = [F(k, 13) for k in rng.integers(0, 14, size=4).tolist()]
        one, full = exact_assignment(a, z)
        assert 0 <= full-one <= F(1, 24)
        n_change += (one != full)
    print("one below full on 100 small markets", n_change)


def dimension():
    rng = np.random.default_rng(5319)
    for n, m in ((2, 4), (3, 3), (2, 2)):
        for trial in range(8):
            hp, hn = rng.integers(1, 8, size=n), rng.integers(1, 8, size=m)
            signed = np.r_[hp/float(hp.sum()), -hn/float(hn.sum())]
            jobs = 6
            u = rng.normal(size=(m+n, jobs))
            bound = 1+(m-1)*(n-1)
            small = optimize(u, signed, bound)
            large = optimize(u, signed, jobs)
            assert abs(small-large) < 1e-7
    # Three fact labels with 2,2,1 signals respectively, deterministic
    # membership. Exactly 4 posterior vertices and d=1.
    for _ in range(8):
        s = [[1, 1, -1, -1, 0], [1, 1, 0, 0, -2]]
        u = rng.normal(size=(5, 6))
        assert abs(optimize(u, s, 2)-optimize(u, s, 6)) < 1e-7
    print("32 finite markets with arbitrary payoffs passed")


if __name__ == "__main__":
    hinge()
    for size in range(2, 11):
        parity(size)
    examples()
    dimension()
