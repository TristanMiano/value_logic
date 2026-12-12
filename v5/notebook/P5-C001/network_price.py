"""Rational check of the triangular market and the decision to commission it.

P5-C001. Codex (GPT-6.3 Astra). Integrate over uniform fee cells exactly.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product

A, B, ETA = F(1, 8), F(1, 4), F(1, 2)
G = A*A*ETA
GAP = F(7, 16384)
Q = F(1, 2)
SIGN = (-1, 1)
JOBS = tuple(product(SIGN, repeat=2))


def transfer(i, j, s):
    return A*A*((1+s*ETA)*i[0]*j[0] + (1-s*ETA)*i[1]*j[1])


def variation(a, b):
    assert sum(a.values()) == sum(b.values()) == 1
    return sum(abs(a[k]-b[k]) for k in a.keys() | b.keys())/2


def compare(s, shift):
    records = [defaultdict(F) for _ in range(6)]
    regret, own, other = F(0), F(0), F(0)
    for i, j, sigma in product(JOBS, JOBS, SIGN):
        k = transfer(i, j, s)
        informative = i[0]*j[0] != i[1]*j[1]
        v = Q-sigma*k
        peer = Q+sigma*k
        used = v - (v-Q)*shift if informative else v
        regret += (v-used)**2 / (2*32)
        # Common partition refines all fee decisions under either sign.
        cuts = sorted({F(0), F(1, 4), F(1), Q, v, peer, used, 1-used})
        for l, r in zip(cuts, cuts[1:]):
            f = (l+r)/2
            purchased = f < used
            for h, y, success in product(SIGN, repeat=3):
                p = (r-l)/32 * (1+h*y*k)/4 * (1+Q*success)/2
                d = success*y
                profit = (d-sigma*h)*y
                own += p*(d*y-f if purchased else sigma*h*y)
                other += p*(-d*y-f if f < peer else sigma*h*y)
                outcomes = (profit if f < F(1, 4) else None,
                            (h, y), purchased, (l, purchased, profit if purchased else None),
                            (l, purchased, h, y))
                for table, obs in zip(records, outcomes):
                    table[i, j, sigma, obs] += p
                records[-1][sigma, purchased] += p
    expected = Q**2/2 + A**4*(1+ETA**2)
    assert regret == G**2*shift**2
    assert own == expected-regret
    if not shift:
        assert own-other == 4*own
    return records


def main():
    # sqrt(1-eta^2) multiplies each between-sector coefficient; use its square.
    square = sum((i[0]*j[0] + i[1]*j[1])**2 for i, j in product(JOBS, repeat=2))
    between = A**2 * B**2 * (1-ETA**2) * square/16
    assert between/2 - A**4*(1+ETA**2) == GAP
    for s in SIGN:
        mean = [sum(transfer(i, j, s) for i, j in product(JOBS, repeat=2)
                    if i[c] == j[c])/8 for c in range(2)]
        assert mean[0]-mean[1] == 2*s*G
    for shift in [F(0), F(1, 4), F(1, 2), F(3, 4), F(1)]:
        a, b = (compare(s, shift) for s in SIGN)
        tv = [variation(x, y) for x, y in zip(a, b)]
        assert tv[2] == 2*G*(1-shift) and not tv[-1]
        if not shift:
            assert tv[:5] == [3*G/16, G, 2*G, G*(2+3*(Q-2*G)/4), G*(3-4*G)]
            costs = [int(GAP/(G*d))+1 for d in tv[:5]]
            assert costs == [38, 8, 4, 3, 3]
            print("total variation", *(str(d) for d in tv[:5]))
            print("first strict gains", *costs)
        print("regret", G**2*shift**2, "bit", tv[2], "hidden labels", tv[-1])


if __name__ == "__main__":
    main()
