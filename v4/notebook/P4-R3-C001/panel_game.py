"""Compare graph guarantees with finite minimax games over all possible joint populations."""

import argparse
from itertools import combinations, product

import numpy as np
from scipy.optimize import linprog
from scipy.sparse.csgraph import shortest_path


def fixed_bound(n, edges, q, panel):
    graph = np.full((n, n), np.inf)
    np.fill_diagonal(graph, 0.)
    for i, j, w in edges:
        graph[i, j] = graph[j, i] = w
    dist = shortest_path(graph, method="FW", directed=False)
    if not panel:
        return .5
    return np.dot(q, np.minimum(.5, dist[list(panel)].min(axis=0)))


def bayes_game(n, edges, q, panels):
    """Nature maximizes the risk of the best complete read-and-decode strategy.

    Each conditional Bayes error is the smaller of two unnormalized masses.
    Nature's convex constraints and randomized decisions allow finite minimax.
    """
    states = np.array(list(product((0, 1), repeat=n)))
    num_worlds = len(states)
    records, terms = [], []
    for panel in panels:
        row = []
        for outcome in product((0, 1), repeat=len(panel)):
            possible = (states[:, panel] == outcome).all(axis=1)
            for j in set(range(n)).difference(panel):
                row.append((len(records), q[j]))
                records.append([possible & (states[:, j] == k) for k in (0, 1)])
        terms.append(row)
    nvar = num_worlds + len(records) + 1
    matrix, rhs = [], []

    def constraint():
        matrix.append(np.zeros(nvar))
        return matrix[-1]

    for i, j, width in edges:
        constraint()[:num_worlds] = states[:, i] != states[:, j]
        rhs.append(width)
    for k, masks in enumerate(records):
        for mask in masks:
            row = constraint()
            row[:num_worlds] = -mask.astype(float)
            row[num_worlds+k] = 1
            rhs.append(0.)
    for weights in terms:
        row = constraint()
        row[-1] = 1
        for k, w in weights:
            row[num_worlds+k] -= w
        rhs.append(0.)
    total = np.zeros(nvar)
    total[:num_worlds] = 1
    obj = np.zeros(nvar)
    obj[-1] = -1
    sol = linprog(obj, A_ub=np.array(matrix), b_ub=rhs, A_eq=[total], b_eq=[1])
    assert sol.success
    return -sol.fun


def single_source_game(n, edges, q):
    """Independent formulation using mixtures of cuts and complementary global bits."""
    pairs = list(combinations(range(n), 2))
    cuts = np.array([(0, *rest) for rest in product((0, 1), repeat=n-1)])
    delta = np.array([cuts[:, i] != cuts[:, j] for i, j in pairs], dtype=float)
    k, h = len(cuts), len(pairs)
    nvar = k + h + 1
    rows, rhs = [], []
    for i, j, w in edges:
        row = np.zeros(nvar)
        row[:k] = delta[pairs.index((min(i, j), max(i, j)))]
        rows.append(row)
        rhs.append(w)
    for p, d in enumerate(delta):
        for sign in (-1, 1):
            row = np.zeros(nvar)
            row[:k] = sign*d
            row[k+p] = 1
            rows.append(row)
            rhs.append(float(sign == 1))
    for i in range(n):
        row = np.zeros(nvar)
        row[-1] = 1
        for p, (u, v) in enumerate(pairs):
            if u == i or v == i:
                row[k+p] = -q[v if u == i else u]
        rows.append(row)
        rhs.append(0.)
    obj = np.zeros(nvar)
    obj[-1] = -1
    total = np.zeros(nvar)
    total[:k] = 1
    result = linprog(obj, A_ub=rows, b_ub=rhs, A_eq=[total], b_eq=[1])
    assert result.success
    return -result.fun


def examples():
    for m in (2, 3, 4):
        n, w = 2*m, .2
        edges = [(i, j, w) for i in range(m) for j in range(m, n)]
        q = np.full(n, 1/n)
        fixed = (3*m-2)*w/(2*m)
        assert abs(bayes_game(n, edges, q, [(0,)]) - fixed) < 1e-8
        best_mixed = single_source_game(n, edges, q)
        assert abs(best_mixed-w) < 1e-8
        if m <= 3:
            assert abs(bayes_game(n, edges, q, [(i,) for i in range(n)]) - w) < 1e-8
        print(f"K({m},{m}) fixed {fixed:.8f}, mixed {best_mixed:.8f}")
    # Unequal local error bounds, a disconnected task, and several readouts.
    edges = [(0, 1, .07), (0, 2, .25), (1, 2, .12), (2, 3, .31)]
    q = np.array([.12, .25, .03, .34, .26])
    for size in range(4):
        for panel in combinations(range(5), size):
            direct = bayes_game(5, edges, q, [panel])
            assert abs(direct-fixed_bound(5, edges, q, panel)) < 1e-8
    print("All 26 panels of size 0 to 3 on the five-use example pass.")


def census():
    """Optional finite class: equal weight per connected unlabeled simple graph."""
    import networkx as nx

    totals = {n: [0, 0, 0.] for n in range(2, 8)}
    for graph in nx.graph_atlas_g():
        n = len(graph)
        if n not in totals or not nx.is_connected(graph):
            continue
        edges = [(i, j, .2) for i, j in graph.edges]
        q = np.full(n, 1/n)
        fixed = min(fixed_bound(n, edges, q, (i,)) for i in range(n))
        mixed = single_source_game(n, edges, q)
        gain = fixed-mixed
        assert gain >= -1e-8
        total = totals[n]
        total[0] += 1
        total[1] += int(gain > 1e-8)
        total[2] = max(total[2], gain)
    for n, (count, improved, best) in totals.items():
        print(f"{n} uses: {improved}/{count} gain from mixing, largest absolute gain {best:.8f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--census", action="store_true")
    arguments = parser.parse_args()
    examples()
    if arguments.census:
        census()
