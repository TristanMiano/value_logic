"""Two-date rank example and exact bounds in continuity.md. Codex (GPT-6)."""

from fractions import Fraction as Q
from itertools import product
from menus import basis, optimum


def small_matrix(lam, a):
    """Area below row zero and to right of column zero. d[0][0] is one."""
    q = 1 / (1 - lam)
    b = (q - (1 + lam) * a) / 2
    c = lam * (a - q)
    return [[Q(1), -a-b, -b-c], [-a-b, a, b], [-b-c, b, c]]


def total(d):
    return sum(abs(x) for row in d for x in row)


def coarse(lam):
    q = 1 / (1 - lam)
    # Zeroes of all variable entries, including both marginal terms.
    roots = [0, q / (1 + lam), q, -q * q, q * (2 - q)]
    if lam >= Q(1, 2):
        target = (1 - lam**2) / (2 + lam**2)
        a = roots[1]
    else:
        target = 1 / (2 + (q - 1)**2)
        a = roots[-1]
    d = small_matrix(lam, a)
    assert total(d) == min(total(small_matrix(lam, x)) for x in roots)
    assert target * total(d) == 2
    return [[target * x for x in row] for row in d]


def lift(n, k):
    gap, _, nodes = optimum(n, k)
    lam = 1 - gap
    weights = basis(nodes, 0)
    law = [[Q(0)] * (n + 1) for _ in range(3)]
    law[0][0] = Q(1)
    for i, w in zip(nodes, weights):
        law[1 if w > 0 else 2][i] = abs(w)
    if k == 0:
        law[2][n] = Q(1)  # Never drawn when lam = 0.
    law = [[x / sum(row) for x in row] for row in law]
    for a in range(1, k + 1):
        assert sum((x - lam*y) * i**a
                   for i, (x, y) in enumerate(zip(law[1], law[2]))) == 0
    d = coarse(lam)
    grid = range(n + 1)
    pairs = list(product(grid, repeat=2))
    classes = list(product(range(3), repeat=2))
    x = [
        [sum(d[u][v] * law[u][i] * law[v][j] for u, v in classes)
         for j in grid] for i in grid
    ]
    assert total(x) == 2 and x[0][0] == d[0][0]
    assert all(sum(row) == 0 for row in x)
    assert all(sum(col) == 0 for col in zip(*x))
    nonzero = [(i, j, x[i][j]) for i, j in pairs if x[i][j]]
    for a, b in product(range(k + 1), repeat=2):
        assert sum(m * i**a * j**b for i, j, m in nonzero) == 0
    return nonzero


if __name__ == "__main__":
    for n in range(1, 11):
        for k in range(n):
            x = lift(n, k)
            if n == 10:
                print(f"n={n} k={k} joint gap={x[0][2]}")
                if k == 1:
                    print("J1, J2 and signed mass",
                          [(i, j, str(w)) for i, j, w in x])
