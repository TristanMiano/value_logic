"""Independent checks of specialist receipts and delegation. Codex, P5-C001.

Run directly, no data files. Enumerate envelopes of physical plans, integrate
the actual loss from using a peer and compare to the separate receipt formula.
Use exact arithmetic in two dimensions and analytic marginals in higher ones.
"""
from fractions import Fraction as F
from itertools import combinations
from math import comb, isclose
from random import Random

from scipy.integrate import quad


def line(plan):
    a, b = plan
    return b, a - b


def price(plan, p):
    a, b = line(plan)
    return a + b * p


def piece(menu, lo, hi, z, role):
    # Priority p uniform on this subinterval. Buy at fees uniform on [0,z]
    # or, for role "atom", a fee fixed at z.
    p = (lo + hi) / 2
    best = max(menu, key=lambda x: price(x, p))
    a, b = line(best)
    if role == "atom" or price(best, p) >= z:
        r, t = int(price(best, p) >= z), 0
    else:
        r, t = a / z, b / z
    # Average realized own gain minus a random client's gain, same rule.
    # E_v[v] = 1/2. Fees cancel regardless of dependence on p.
    p2 = (hi**2 + lo * hi + lo**2) / 3
    return b * ((p - F(1, 2)) * r + (p2 - p / 2) * t)


def receipt(h, z, role):
    # Integrate weight G(f) times an optimal purchase over old uniform quotes.
    if role == "atom":
        return max(h - z, F(0))
    if h >= z:
        return h - z / 2
    return h**2 / (2 * z)


def two(menu, z, role):
    # All plan changes and tariff kinks are among these intersections.
    cuts = {F(0), F(1)}
    for x, y in combinations(menu + [(z, z)], 2):
        a, b = line(x)
        c, d = line(y)
        if b != d:
            p = (c - a) / (b - d)
            if 0 < p < 1:
                cuts.add(p)
    direct = general = F(0)
    points = sorted(cuts)
    for lo, hi in zip(points, points[1:]):
        direct += (hi - lo) * piece(menu, lo, hi, z, role)
        for p, wt in [(lo, 1), ((lo + hi) / 2, 4), (hi, 1)]:
            h = max(price(x, p) for x in menu)
            general += wt * (hi - lo) * receipt(h, z, role) / 6
    special = sum(receipt(max(x[i] for x in menu), z, role) for i in range(2)) / 2
    central = general - receipt(max(sum(x) / 2 for x in menu), z, role)
    assert direct == special - general and direct >= central >= 0
    return direct, central


def symmetric(m, z, role):
    # Feasible menu consists of unit vectors. Optimal price = max weight.
    # Density by inclusion-exclusion over the uniform simplex.
    def average(n, fun):
        def integrand(x):
            density = sum((-1)**(j + 1) * comb(n, j) * j * (n - 1)
                          * max(1 - j * x, 0)**(n - 2)
                          for j in range(1, n + 1) if x * j < 1)
            return density * fun(x)
        pts = sorted({1 / j for j in range(2, n)} | {z})
        return quad(integrand, 1 / n, 1, points=pts)[0]

    def gains(h):
        choose = float(h >= z) if role == "atom" else min(h / z, 1)
        return (h - 1 / m) * choose

    def weight(h):
        return float(receipt(h, z, role))

    direct = average(m, gains)
    formula = (m - 1) * (average(m - 1, weight) - average(m, weight))
    assert isclose(direct, formula, abs_tol=2e-10)


def main():
    for menu in [[(F(1), F(1, 2))], [(F(1), F(0)), (F(0), F(1))]]:
        print("free", *two(menu, F(0), "atom"),
              "paid", *two(menu, F(1), "uniform"))
    assert two([(F(1), F(0))], F(3, 4), "uniform")[0] == F(3, 32)
    rng = Random(87023)
    count = 0
    for _ in range(64):
        menu = [(F(rng.randrange(13), 12), F(rng.randrange(13), 12))
                for _ in range(rng.randint(1, 8))]
        for z in [F(1, 3), F(2, 3), F(1), F(4, 3)]:
            for role in ["uniform", "atom"]:
                two(menu, z, role)
                count += 1
    print("exact receipt and central comparisons", count)
    for m in range(3, 10):
        for z in [0.15, 0.39, 0.8, 1.0]:
            for role in ["uniform", "atom"]:
                symmetric(m, z, role)
    print("symmetric menus with 3 to 9 benefits", 7 * 4 * 2)


if __name__ == "__main__":
    main()
