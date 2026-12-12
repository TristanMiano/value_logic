"""Public checks (58–61). Codex (GPT-6). Run directly, requires NumPy and SciPy."""
from fractions import Fraction as F
from itertools import product
from math import comb, exp, log

import numpy as np
from scipy.optimize import linprog


def markets():
    # Compare payoffs at independently optimized candidate prices.
    half = F(1, 2)
    count = 0
    for n, t, beta, k in product(range(9), [0, half, -half],
                                 [F(-1, 4), 0, F(1, 8)], [0, F(1, 4)]):
        worlds = [F(3, 8), F(5, 8)]
        mu = sum(worlds)/2
        law = []
        for j in range(n+1):
            probs = [comb(n, j)*v**j*(1-v)**(n-j)/2 for v in worlds]
            law.append((sum(probs), sum(v*w for v, w in zip(worlds, probs))/sum(probs)))
        d = k - beta
        if not all(0 < (1+t)-d/m < 2 for _, m in law+[(1, mu)]):
            continue
        def vector(m):
            p = ((1-t)*m + d)/2
            q = 1-p/m
            return [(p+t*m+beta-k)*q, m*(1-(p/m)**2)/2-p*q,
                    ((F(3, 4)-t)*m-beta)*q, m*q]
        pre = vector(mu)
        post = [sum(w*vector(m)[i] for w, m in law) for i in range(4)]
        I = sum(w/m for w, m in law)-1/mu
        assert [x-y for x, y in zip(post, pre)] == [
            d**2*I/4, d**2*I/8, beta*d*I/2, 0]
        if n == 1 and k == F(1, 4) and t == beta == 0:
            assert I == F(2, 255)
            assert 3*k*k*I/2 < F(1, 1024) < 4*k*k*I/2
            assert 7*k*k*I/4 < F(1, 1024) < 8*k*k*I/4
        count += 1
    print("Interior pilot and contract combinations", count)


def arbitrary_rules():
    # Continuous linear quote CDF with an atom at cost. Test every deterministic
    # response constant on each of six intervals, separately at the atom.
    k = F(1, 4)
    grid = [k+i*F(1, 8) for i in range(7)]
    count = 0
    for a in [F(1, 4), F(1, 2), F(3, 4)]:
        lam = (1-a)/(1-k)
        cap = 1/lam
        for v in grid + [F(1, 6), F(17, 32)]:
            target = max(k, v)
            U = a*(target-k)+lam*(target-k)**2/2
            for atom, *bits in product([0, 1], repeat=7):
                q, receipts, bonus = a*atom, k*a*atom, F(0)
                for take, x, y in zip(bits, grid, grid[1:]):
                    if take:
                        q += lam*(y-x)
                        receipts += lam*(y*y-x*x)/2
                        bonus += (y-x)*(a+lam*((x+y)/2-k))
                loss = U-v*q+receipts
                assert loss >= 0
                quantile = k+max(0, q-a)/lam
                decode = k+sum(bits)*F(1, 8)
                assert (quantile-target)**2 <= 2*cap*loss/a
                assert (decode-target)**2 <= 2*loss/lam
                assert (bonus-U)**2 <= 2*cap*loss
                profit = receipts + bonus - k*q
                assert profit - (v-k)*q == loss + bonus-U
                count += 1
    print("Policy, value and law triples", count)


def optimum(z, B, lam):
    if B*lam >= 1:
        return 1-lam*z
    turn = B*log(1/(B*lam))
    return np.where(z <= turn, np.exp(-z/B), lam*(B+turn-z))


def discrete(n, B, lam, hard):
    # Cumulative probabilities as variables. Cap versus increments using left
    # endpoints relaxes necessity. Right endpoints suffice for interpolation.
    h = .75/n
    constraints = []
    bounds = []
    for i in range(n):
        slope = np.zeros(n+1)
        slope[i], slope[i+1] = 1, -1
        cap = slope.copy()
        cap[i+int(hard)] += h/B
        constraints += [slope, cap]
        bounds += [-lam*h, 0]
    r = linprog(-np.ones(n+1), A_ub=constraints, b_ub=bounds,
                bounds=[(0, 1)]*n+[(1, 1)], method="highs")
    assert r.success, r.message
    return r.x


def comparison():
    cases = [(.25, .4), (.5, .25), (.75, 1.), (1., 1.), (3., 1.25), (3., .1)]
    for n in [24, 96, 384]:
        worst = 0
        for cap, slope in cases:
            theory = optimum(np.linspace(.75, 0, n+1), cap, slope)
            upper = discrete(n, cap, slope, False)
            lower = discrete(n, cap, slope, True)
            assert min(theory-lower) >= -1e-8 and min(upper-theory) >= -1e-8
            worst = max(worst, max(upper-lower))
        print(f"n={n}, largest gap between LP bounds: {worst:.8f}")
    print("service at cost and .6", optimum(np.array([.75, .4]), .75, 1.))
    print("one pilot", .0525*exp(-.4), ".04 indifference cap", .4/log(.0525/.04))


if __name__ == "__main__":
    markets()
    arbitrary_rules()
    comparison()
