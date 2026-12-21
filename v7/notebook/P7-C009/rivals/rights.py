"""Exact finite checks for rights.md. Codex (GPT-6), P7-C009. Python 3.10+."""

from fractions import Fraction as Q
from itertools import product


def rank(rows):
    """Integer elimination independent of cycle calculations."""
    rows = list(rows)
    n = 0
    while rows:
        p = next((i for i, row in enumerate(rows) if any(row)), None)
        if p is None:
            break
        pivot = rows.pop(p)
        j = next(i for i, x in enumerate(pivot) if x)
        rows = [
            [pivot[j] * x - row[j] * y for x, y in zip(row, pivot)]
            if row[j] else row
            for row in rows
        ]
        n += 1
    return n


def imbalance(n, edges):
    """Admit loops and parallel undirected edges from reverse offers."""
    paths = [[] for _ in range(n)]
    for u, v in edges:
        paths[u].append((v, 1))
        paths[v].append((u, -1))

    def walk(start, u, seen, total):
        for v, sign in paths[u]:
            if v == start:
                yield Q(abs(total + sign), len(seen))
            elif v not in seen:
                yield from walk(start, v, seen | {v}, total + sign)

    return max((x for i in range(n) for x in walk(i, i, {i}, 0)), default=Q(0))


def potentials(n, edges, gamma):
    phi = [Q(0)] * n
    for _ in range(n - 1):
        for u, v in edges:
            phi[v] = min(phi[v], phi[u] + 1 + gamma)
            phi[u] = min(phi[u], phi[v] - 1 + gamma)
    for u, v in edges:
        assert abs(1 + phi[u] - phi[v]) <= gamma
        u0 = -(1 + phi[u] + phi[v]) / 2
        assert max(abs(u0 + phi[v]), abs(u0 + phi[u] + 1)) <= gamma / 2
    return phi


def signed_distance(n, edges, source):
    # This is path-independent only when gamma = 0.
    labels = {source: 0}
    for _ in range(n - 1):
        for u, v in edges:
            if u in labels:
                labels.setdefault(v, labels[u] + 1)
            if v in labels:
                labels.setdefault(u, labels[v] - 1)
    return labels


def check_graphs(n, loops):
    # Cross-check predictions about d and H using full prices with additive U.
    pairs = list(product(range(n), repeat=2))
    allowed = [(r, s) for r, s in pairs if loops or r != s]
    eye = [[int(i == j) for j in range(n)] for i in range(n)]
    h = [1] + [0] * (3 * n)
    price = {
        (r, s): [[t] + eye[r if t else s] + eye[r] + eye[s] for t in [0, 1]]
        for r, s in pairs
    }
    diff = {p: [b - a for a, b in zip(*price[p])] for p in pairs}
    identified = 0
    transferable = 0
    total = 0
    for flags in product((0, 1), repeat=len(allowed)):
        edges = [p for p, flag in zip(allowed, flags) if flag]
        gamma = imbalance(n, edges)
        potentials(n, edges, gamma)
        rows = [x for p in edges for x in price[p]]
        base = rank(rows)
        assert (rank(rows + [h]) == base) == bool(gamma)
        identified += bool(gamma)
        for u in range(n):
            labels = signed_distance(n, edges, u)
            for v in range(n):
                if (u, v) in edges:
                    continue
                ok = v in labels and (bool(gamma) or labels[v] == 1)
                assert (rank(rows + [diff[u, v]]) == base) == ok
                if not gamma:
                    transferable += ok
                    total += 1
    print(f"n={n} loops={loops}: H identified {identified}/{2**len(allowed)};"
          f" missing switches identified under ambiguous H {transferable}/{total}")


if __name__ == "__main__":
    assert imbalance(3, [(0, 1), (1, 2), (0, 2)]) == Q(1, 3)
    assert imbalance(3, [(0, 1), (1, 2), (2, 0)]) == 1
    check_graphs(3, True)
    check_graphs(4, False)
