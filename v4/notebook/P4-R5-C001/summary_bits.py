"""Exact number of deterministic archive messages for a uniform regret target.

A public menu is three continuous rationally bounded reals. Z3 checks all
real menus. A grouping is invalid iff a common action fails for each of the
three choices at one menu. At most three files witness this incompatibility.
"""

import argparse
from fractions import Fraction as F
from itertools import combinations, product
import json
from pathlib import Path

import networkx as nx
import z3


LEVELS = [F(3**k - 1, 3**k + 1) for k in range(6)]
TYPES = list(product(LEVELS, repeat=2))


def rational(x):
    return z3.RealVal(f"{x.numerator}/{x.denominator}")


class OfferTest:
    def __init__(self, epsilon):
        self.solver = z3.SolverFor("QF_LRA")
        dx, dj, c = z3.Reals("dx dj fee")
        self.solver.add(dx >= rational(F(1, 5)), dx <= rational(F(9, 10)),
                        dj >= rational(F(1, 5)), dj <= rational(F(9, 10)),
                        c >= 0, c <= rational(F(2, 5)))
        self.bad = []
        for u, v in TYPES:
            q = [rational(u * v), dx * rational(v) - 2 * c, dj * rational(u) - 2 * c]
            self.bad.append([z3.Or([other - own > rational(2 * epsilon) for other in q])
                             for own in q])

    def witness(self, members):
        """Return a subset whose shared message fails, or certify this group."""
        if len(members) < 2:
            return None
        self.solver.push()
        self.solver.add([z3.Or([self.bad[t][a] for t in members]) for a in range(3)])
        status = self.solver.check()
        if status == z3.unknown:
            raise RuntimeError(self.solver.reason_unknown())
        witness = None
        if status == z3.sat:
            model = self.solver.model()
            witness = set()
            for a in range(3):
                bad = next(t for t in members if z3.is_true(model.eval(self.bad[t][a])))
                witness.add(bad)
            assert len(witness) >= 2
        self.solver.pop()
        return sorted(witness) if witness is not None else None


def exact_partition(epsilon):
    oracle = OfferTest(epsilon)
    graph = nx.Graph()
    graph.add_nodes_from(range(len(TYPES)))
    for a, b in combinations(graph.nodes, 2):
        if oracle.witness([a, b]) is not None:
            graph.add_edge(a, b)
    clique = sorted(max(nx.find_cliques(graph), key=len))
    triple_edges = set()
    impossible = []
    for k in range(len(clique), len(TYPES) + 1):
        solver = z3.Solver()
        colors = [z3.Int(f"code_{t}") for t in graph.nodes]
        solver.add([z3.And(0 <= x, x < k) for x in colors])
        solver.add([colors[t] == color for color, t in enumerate(clique)])
        solver.add([colors[i] != colors[j] for i, j in graph.edges])

        def edge(ids):
            return z3.Or([colors[ids[0]] != colors[i] for i in ids[1:]])

        solver.add([edge(e) for e in sorted(triple_edges)])
        while True:
            status = solver.check()
            if status == z3.unknown:
                raise RuntimeError(solver.reason_unknown())
            if status == z3.unsat:
                impossible.append(k)
                break
            solution = solver.model()
            groups = [[] for _ in range(k)]
            for i, var in enumerate(colors):
                groups[solution.eval(var).as_long()].append(i)
            failed = [w for group in groups if (w := oracle.witness(group)) is not None]
            if not failed:
                return {"epsilon": str(epsilon), "codes": k, "fixed_bits": (k - 1).bit_length(),
                        "groups": groups, "clique": clique, "pair_edges": graph.number_of_edges(),
                        "generated_triple_edges": len(triple_edges), "extra_impossible_sizes": impossible}
            for witness in failed:
                assert len(witness) == 3
                triple_edges.add(tuple(witness))
                solver.add(edge(witness))
    raise AssertionError("Distinct files always suffice")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("summary_bits.json"))
    parser.add_argument("--tolerances", nargs="+", default=["0", "1/1000", "1/200", "1/100",
                                                           "1/50", "1/20", "1/10", "1/5"])
    args = parser.parse_args()
    rows = []
    for text in args.tolerances:
        row = exact_partition(F(text))
        rows.append(row)
        print(text, row["codes"], len(row["clique"]), flush=True)
    args.output.write_text(json.dumps({"z3": z3.get_version_string(), "rows": rows}, indent=2) + "\n",
                           encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
