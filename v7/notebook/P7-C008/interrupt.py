"""Exact examples and consistency checks of service interruptions."""
from fractions import Fraction as F
import csv
from pathlib import Path
import sys

import sympy as sp


def price(W, b, p):
    return (sp.eye(W.rows) - p*W).inv() * b


def control(d):
    # Distinct eigenvalues are not needed. The full observed span is checked.
    v = sp.Matrix([1] + [2]*(d-1))
    W = sp.ones(d, d) / (200*d)
    W[0, 1] += (1-(W*v)[0])/2
    for j in range(1, d):
        W[j, j] += sp.Rational(j, d+1)
    rates = [sp.Rational(1, j+2) for j in range(d)]
    b = v-W*v
    assert min(W) > 0 and max(W*sp.ones(d, 1)) < 1 and b[0] == 0 and min(b) >= 0
    X = [price(W, b, p) for p in rates]
    Y = sp.Matrix.hstack(*(v-p*x for x, p in zip(X, rates)))
    images = sp.Matrix.hstack(*(v-x for x in X))
    assert images * Y.inv() == W
    direction, = Y[:, :-1].T.nullspace()
    direction /= -(direction.T*v)[0]
    step = min(W) / (2*d*max(map(abs, direction)))
    alter = W.copy()
    alter[0, :] += step*direction.T
    bill = v-alter*v
    assert min(alter) > 0 and max(alter*sp.ones(d, 1)) < 1 and min(bill) > 0
    assert all(price(alter, bill, p) == x for p, x in zip(rates[:-1], X))
    assert price(alter, bill, rates[-1]) != X[-1]
    return {"test": "visible", "d": d, "probes": d-1, "difference": float(bill[0])}


def test_measure(poly, inf, rates):
    assert sum(poly) + inf == 0
    for p in rates:
        x = F()
        for c in reversed(poly):
            x = c+p*x
        assert x == 0
    mass = sum(max(0, x) for x in poly) + max(0, inf)
    return abs(F(poly[0])/mass), abs(F(inf)/mass)


def late(rates, M):
    A = sp.Matrix([[p**j for j in range(len(rates)+1)] for p in [F(1), *rates]])
    bias = A.inv()*sp.Matrix([0]+[-p**M for p in rates])
    poly = list(map(F, bias))+[0]*(M-len(bias))+[1]
    direct, forever = test_measure(poly, -1, rates)
    return {"test": "late", "depth": M, "probes": len(rates),
            "difference": float(forever), "rates": " ".join(map(str, rates))}


def immediate(rates, N):
    poly = [F(1), F(-1)]
    for p in rates:
        assert p**N >= F(1, 2)
        div = [F(1)]+[-1/(N*p**j) for j in range(1, N+1)]
        new = [F()] * (len(poly)+N)
        for i, x in enumerate(poly):
            for j, y in enumerate(div):
                new[i+j] += x*y
        poly = new
    direct, forever = test_measure(poly, 0, rates)
    lower = N/F(N+3**len(rates)-1)
    assert direct >= lower and forever == 0
    return {"test": "immediate", "depth": len(poly)-1, "probes": len(rates),
            "difference": float(direct), "bound": float(lower), "rates": " ".join(map(str, rates))}


if __name__ == "__main__":
    rows = [control(d) for d in range(2, 10)]
    for M in (10, 50, 100, 250):
        rows.append(late([F(1, 3), F(1, 2), F(9, 10)], M))
    for N in (4, 16, 64, 128):
        rows.append(immediate([1-F(1, j*N) for j in (2, 3, 4)], N))
    with Path(sys.argv[1]).open("w", newline="", encoding="utf8") as f:
        writer = csv.DictWriter(f, "test,d,depth,probes,rates,difference,bound".split(","),
                                lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(Path(sys.argv[1]).read_text())
