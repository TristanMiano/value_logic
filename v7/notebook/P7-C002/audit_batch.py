"""Exact small orderings and independent checks of the inheritance formulas."""
from itertools import product, permutations
from math import factorial, comb
from fractions import Fraction as F
from collections import Counter
import numpy as np
from batch_value import factors, settle


def check(n):
    # Each rank outcome in the disputed band has its exact conditional mean.
    # Costs outside the band cancel. Count orders by *actual* labels and prices.
    by = Counter()
    cases = 0
    for pattern in product("01?", repeat=n):
        d = pattern.count("?")
        for initial in (0, 1):
            provisional = []
            state = initial
            for z in pattern:
                if z != "?":
                    state = int(z)
                provisional.append(state)
            for order in permutations(range(1, d+1)):
                it = iter(order)
                # Both exterior price classes can tie. Each class is unanimous.
                cost = [next(it) if z == "?" else (d+1)*(1-int(z)) for z in pattern]
                chosen = sorted(range(n), key=cost.__getitem__)[:sum(provisional)]
                reduction = sum(v*b for v, b in zip(cost, provisional))-sum(cost[j] for j in chosen)
                assert reduction >= 0
                by[initial, pattern.count("1"), d, "fee"] += reduction
                by[initial, pattern.count("1"), d, "last"] += (n-1 in chosen)
                cases += 1
    for p, w in product((F(1, 2), F(1, 5), F(6, 7)), (F(1, 8), F(2, 3), F(7, 8))):
        expected, memory = F(0), w**n
        for d in range(2, n+1):
            mass = comb(n, d)*w**d*(1-w)**(n-d)
            expected += mass*F(d*(d-1)*(n-d), (d+1)*(n-d+2))
            if d < n:
                memory += mass*F(d-1, n*(n-d+1))
        expected *= w*p*(1-p)/(2*n)
        saving, last = F(0), [F(0), F(0)]
        for (initial, yes, d, measure), count in by.items():
            wt = count*w**d * (1-w)**(n-d) * p**yes * (1-p)**(n-d-yes)/factorial(d)
            if measure == "last":
                last[initial] += wt
            else:
                saving += wt*w/(n*(d+1))*(p if initial else 1-p)
        assert saving == expected
        assert last == [p+(i-p)*memory for i in range(2)]
        independent, inherited, feedback = factors(float(w), n)
        np.testing.assert_allclose([inherited, feedback],
                [float(expected*2/(p*(1-p)*w*w)), float(memory)], atol=1e-14, rtol=1e-12)
    return cases


def tape():
    # Check order assignments for random prices against explicit single-path loops.
    rng = np.random.default_rng(76401)
    for n in (2, 3, 6, 16):
        lo, hi = np.sort(rng.random((2, 500)), axis=0)
        prices = rng.random((500, n))
        a, b = [settle(prices, lo, hi, np.full(len(lo), i)) for i in (0, 1)]
        for f in range(2):
            assert np.all(a[f] <= b[f])
        for init, (old, new) in enumerate((a, b)):
            assert np.array_equal(old.sum(1), new.sum(1))
            for i in range(len(lo)):
                q = init
                for t, c in enumerate(prices[i]):
                    if not lo[i] <= c <= hi[i]:
                        q = c < lo[i]
                    assert q == old[i, t]
                assert not new[i].any() or not (~new[i]).any() or (
                    prices[i, new[i]].max() < prices[i, ~new[i]].min())


if __name__ == "__main__":
    print("orderings", sum(map(check, range(1, 8))))
    tape()
    print("exact savings and both transitions pass, paired paths pass")
