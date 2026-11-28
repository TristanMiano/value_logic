"""What can travel through repeated conditional recoding on ACS table H2?"""
from collections import Counter
from fractions import Fraction
from math import ceil, log
import re

import networkx as nx
import numpy as np

from occupation_bridge import components, read_example, UNIT


def pair_tags(edges, k):
    """Color accepted pairs and reconstruct either coordinate from its partner and tag."""
    ports, labels = {}, {}
    for old, new in edges:
        a, b = ("o", old), ("y", new)
        for node in (a, b):
            ports.setdefault(node, {})
        left = next(i for i in range(k) if i not in ports[a])
        right = next(i for i in range(k) if i not in ports[b])
        if left != right:
            here, take = a, right
            path = []
            while take in ports[here]:
                neighbor = ports[here][take]
                path.append((here, neighbor, take))
                here, take = neighbor, left if take == right else right
            assert all(b not in (s, t) for s, t, _ in path)
            for s, t, color in path:
                del ports[s][color], ports[t][color]
            for s, t, color in path:
                other = left if color == right else right
                ports[s][other], ports[t][other] = t, s
                x, y = (s, t) if s[0] == "o" else (t, s)
                labels[x[1], y[1]] = other
        ports[a][right], ports[b][right] = b, a
        labels[old, new] = right
    for old, new in edges:
        tag = labels[old, new]
        assert ports["o", old][tag] == ("y", new)
        assert ports["y", new][tag] == ("o", old)
    return labels


def arrangements(table):
    """Compute the maximum mass of pairs retained at each two-way tag capacity."""
    rows, cols = Counter(), Counter()
    graph = nx.Graph()
    for o, y in table:
        graph.add_edge(("o", o), ("y", y))
        rows[o] += 1
        cols[y] += 1
    delta = max(max(rows.values()), max(cols.values()))
    chosen = {}
    for k in range(1, delta + 1):
        # Optional use of a slot: an unused unit flows directly from source to sink.
        flow = nx.DiGraph()
        slots = k * min(len(rows), len(cols))
        flow.add_node("source", demand=-slots)
        flow.add_node("sink", demand=slots)
        flow.add_edge("source", "sink", capacity=slots, weight=0)
        for o in rows:
            flow.add_edge("source", ("o", o), capacity=k, weight=0)
        for y in cols:
            flow.add_edge(("y", y), "sink", capacity=k, weight=0)
        for (o, y), value in table.items():
            flow.add_edge(("o", o), ("y", y), capacity=1, weight=-value)
        cost, solution = nx.network_simplex(flow)
        included = [e for e in table if solution[("o", e[0])][("y", e[1])]]
        assert sum(table[e] for e in included) == -cost
        accepted = graph.edge_subgraph([(("o", o), ("y", y)) for o, y in included])
        assert max(dict(accepted.degree()).values()) <= k
        assert len(pair_tags(included, k)) == len(included)
        chosen[k] = len(included), (-cost / sum(table.values()))
    # Old-only issuer. Root each tree and give all old neighbors of every new vertex
    # different labels. Old vertices farther from the root have only one parent.
    colors = {}
    for block in nx.connected_components(graph):
        root = min(z for z in block if z[0] == "o")
        colors[root] = 0
        for node in nx.bfs_tree(graph, root):
            if node[0] == "y":
                neighbors = sorted(graph.neighbors(node))
                used = {colors[z] for z in neighbors if z in colors}
                free = iter(i for i in range(max(cols.values())) if i not in used)
                for z in neighbors:
                    if z not in colors:
                        colors[z] = next(free)
                assert len({colors[z] for z in neighbors}) == len(neighbors)
    print("max old degree", max(rows.values()), "old roots", [o for o in rows if rows[o] == max(rows.values())])
    print("max new degree", max(cols.values()), "new roots", [y for y in cols if cols[y] == max(cols.values())])
    print("old-only colors", max(colors.values()) + 1, "two-way accepted mass", chosen)


def replay():
    table, old_names, new_names, *_ = read_example()
    amounts = sum(table.values())
    steps = (0, 1, 2, 4, 8, 16, 64)
    figures = {m: np.zeros(3) for m in steps}
    core = np.zeros(3)
    after_one_new = np.zeros(3)
    spectra, individual, crossings = [], [], []
    conditional_entropy = np.zeros(2)
    def scores(weights, f):
        return np.array([weights @ np.maximum(f - .05, 0), weights @ np.minimum(f, 1 - f),
                         weights @ (f * (1 - f))])
    for _, block in components(table):
        old = sorted({o for o,y in block})
        new = sorted({y for o,y in block})
        f = np.array([bool(re.search(r"\ball other\b", old_names[o], re.I)) for o in old], float)
        p = np.array([[block.get((o,y), 0) for y in new] for o in old], float)
        w, v = p.sum(axis=1), p.sum(axis=0)
        f_initial = f.copy()
        backward = p.T / v[:, None]
        forward = p / w[:, None]
        active = p > 0
        conditional_entropy -= [(p[active] * np.log2(kernel[active])).sum() / amounts
                                for kernel in (forward, backward.T)]
        kernel = forward @ backward
        s = np.linalg.svd(p / np.sqrt(w[:, None] * v[None, :]), compute_uv=False)
        if len(s) >= 2:
            eig = s[1]**2
            spectra.append((eig, old, new, sum(w)/UNIT, ceil(log(.5)/log(eig)) if eig>0 else 0))
        mean = w @ f / sum(w)
        # Strict margin at this price; use exact arithmetic for the first time all
        # current old categories agree with the component-only decision.
        counts = np.array([[block.get((o, y), 0) for y in new] for o in old], dtype=object)
        exact_forward = [[Fraction(int(v0), int(total)) for v0 in row]
                         for row, total in zip(counts, counts.sum(axis=1))]
        exact_back = [[Fraction(int(v0), int(total)) for v0 in row]
                      for row, total in zip(counts.T, counts.sum(axis=0))]
        exact_kernel = np.array(exact_forward, dtype=object) @ np.array(exact_back, dtype=object)
        posterior = np.array([Fraction(int(x)) for x in f], dtype=object)
        target = Fraction(sum(int(v) * int(h) for v, h in zip(counts.sum(axis=1), f)),
                          int(counts.sum()))
        price = Fraction(1, 20)
        assert target != price
        trips = 0
        while any((z >= price) != (target >= price) for z in posterior):
            posterior = exact_kernel @ posterior
            trips += 1
        crossings.append((trips, old, target))
        core += scores(w / amounts, np.full(len(f), mean))
        after_one_new += scores(v / amounts, backward @ f)
        for m in steps:
            f = np.linalg.matrix_power(kernel, m) @ f_initial
            figures[m] += scores(w / amounts, f)
            if "1107" in old:
                individual.append((m, round(f[old.index("1107")], 7),
                                   round((backward @ f)[new.index("1022")], 7)))
    print("trip, gross value per job, binary error, mean squared error, extra value relative to core")
    for m in steps:
        print(m, *(f"{x:.9f}" for x in figures[m]), f"{figures[m][0]-core[0]:.9f}")
    print("first new code", after_one_new, "infinite trips", core)
    print("conditional entropy new|old, old|new", conditional_entropy)
    print("last 5% decisions to settle, trips/old codes/group mean",
          sorted(crossings, reverse=True)[:3])
    print("slowest components (eigenvalue, old codes, new codes, total, norm half-life)")
    for cell in sorted(spectra, reverse=True)[:4]:
        print(cell)
    print("trip, old 1107 posterior, next new 1022 posterior", individual)
    assert all(figures[b][0] <= figures[a][0]+1e-13 and
               figures[b][2] >= figures[a][2]-1e-13 for a,b in zip(steps, steps[1:]))
    arrangements(table)


if __name__ == "__main__":
    replay()
