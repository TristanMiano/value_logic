"""A compiled affine/ReLU circuit for the value of a finite-state bit receipt.

Each bit supplies one binary place of a future known payout T. The requested
scalar is E[(T-price)_+]. The circuit includes every fold and continuous
branch selection. Independent enumeration is used only to check its output.
"""

import argparse
from fractions import Fraction as F
import json
from pathlib import Path

import numpy as np


class Circuit:
    def __init__(self):
        self.nodes = [("price", F(0), ())]
        self.depths = [0]

    def affine(self, terms=(), bias=0):
        merged = {}
        for index, weight in terms:
            merged[index] = merged.get(index, 0) + weight
        terms = tuple((i, F(w)) for i, w in merged.items() if w)
        self.nodes.append(("affine", F(bias), terms))
        self.depths.append(max((self.depths[i] for i, _ in terms), default=0))
        return len(self.nodes) - 1

    def positive(self, source):
        self.nodes.append(("relu", F(0), ((source, F(1)),)))
        self.depths.append(self.depths[source] + 1)
        return len(self.nodes) - 1

    def run(self, price):
        exact = isinstance(price, F)
        values = [price]
        for kind, bias, terms in self.nodes[1:]:
            if kind == "relu":
                signal = values[terms[0][0]]
                values.append(max(0, signal) if exact else np.maximum(0, signal))
            else:
                values.append(sum((values[i] * (w if exact else float(w)) for i, w in terms),
                                  bias if exact else float(bias)))
        return values[-1]


def bit_source(n, name):
    """Transition entries P(bit,next state | current state), all rational."""
    states = 2 if name == "markov" else 1
    tables = []
    for i in range(n):
        matrix = []
        for s in range(states):
            if name == "fair":
                one = F(1, 2)
            elif name == "biased":
                one = F(1 + i % 2, 3)
            else:
                one = (F(1, 4), F(2, 3))[s] if i % 2 == 0 else (F(2, 5), F(3, 4))[s]
            row = []
            for b, bit_prob in enumerate((1 - one, one)):
                if states == 1:
                    row.append([bit_prob])
                else:
                    row.append([bit_prob * (F(3, 4) if t == b else F(1, 4)) for t in range(states)])
            matrix.append(row)
        tables.append(matrix)
    return tables


def compile_price(tables):
    states = len(tables[0])
    net = Circuit()
    linear, pos = net.affine, net.positive
    folded = [0]
    for _ in tables:
        z = folded[-1]
        over = pos(linear([(z, 1)], -F(1, 2)))
        folded.append(pos(linear([(z, 2), (over, -4)])))
    z = folded[-1]
    plus = [z] * states
    minus = [linear([(z, -1)], 1)] * states
    means = [F(0)] * states
    for i in reversed(range(len(tables))):
        z = folded[i]
        mirrored = linear([(z, -1)], 1)
        radii = [pos(linear([(z, -2)], 1)), pos(linear([(z, 2)], -1))]
        pos_new, neg_new, mean_new = [], [], []
        for zero, one in tables[i]:
            mean0 = sum(p * m for p, m in zip(zero, means))
            mean1 = sum(p * m for p, m in zip(one, means))
            mean_new.append((mean0 + mean1 + sum(one)) / 2)
            left = linear([(v, p / 2) for v, p in zip(plus, zero)])
            for coord, radius, dest in zip((z, mirrored), radii, (pos_new, neg_new)):
                right = linear([(coord, sum(zero)), *((v, p / 2) for v, p in zip(minus, one))],
                               -mean0 / 2)
                upper = pos(linear([(left, 1), (right, -1), (radius, 1)]))
                lower = pos(linear([(left, 1), (right, -1), (radius, -1)]))
                dest.append(pos(linear([(right, 1), (radius, -1), (upper, 1), (lower, -1)])))
        plus, minus, means = pos_new, neg_new, mean_new
    # plus[0] is E[(price-T)_+ | starting state 0].
    net.affine([(plus[0], 1), (0, -1)], means[0])
    return net


def distribution(tables, exact):
    states = len(tables[0])
    rows = np.array([[1] + [0] * (states - 1)], dtype=object if exact else float)
    for table in tables:
        matrix = np.asarray(table, dtype=object if exact else float)
        next_rows = np.empty((len(rows) * 2, states), dtype=rows.dtype)
        for b in range(2):
            next_rows[b::2] = rows @ matrix[:, b, :]
        rows = next_rows
    return rows.sum(axis=1)


def numerical_reference(probs, prices):
    values = np.arange(len(probs)) / len(probs)
    right_mass = np.append(np.cumsum(probs[::-1])[::-1], 0.)
    right_value = np.append(np.cumsum((probs * values)[::-1])[::-1], 0.)
    start = np.searchsorted(values, prices, side="right")
    return right_value[start] - prices * right_mass[start]


def check_small(name):
    tables = bit_source(5, name)
    model = compile_price(tables)
    probs = distribution(tables, True)
    assert sum(probs) == 1 and min(probs) > 0
    vals = [F(i, len(probs)) for i in range(len(probs))]
    for j in range(2 * len(probs) + 1):
        c = F(j, 2 * len(probs))
        assert model.run(c) == sum(p * max(0, v - c) for v, p in zip(vals, probs))
    h = F(1, len(probs))
    for j in range(1, len(probs)):
        c = j * h
        jump = (model.run(c - h) - 2 * model.run(c) + model.run(c + h)) / h
        assert jump == probs[j]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("contingent_depth.json"))
    args = parser.parse_args()
    rows = []
    prices = np.append(np.linspace(0, 1, 1001), np.random.default_rng(32891).random(512))
    for name in ("fair", "biased", "markov"):
        check_small(name)
        for n in (4, 8, 12, 16, 20):
            tables = bit_source(n, name)
            model = compile_price(tables)
            probs = distribution(tables, False)
            truth = numerical_reference(probs, prices)
            error = float(np.max(abs(model.run(prices) - truth)))
            assert error < 1e-10 and probs.min() > 0
            rows.append({"source": name, "bits": n, "distinct_interior_value_kinks": 2**n - 1,
                         "relu_gates": sum(op == "relu" for op, _, _ in model.nodes),
                         "relu_depth": model.depths[-1],
                         "affine_coefficients_including_nonzero_biases": sum(len(terms) + int(bool(bias))
                              for op, bias, terms in model.nodes if op == "affine"),
                         "largest_checked_error": error, "smallest_context_mass": float(probs.min())})
    data = {"rational_checks": "Every kiosk price and midpoint for all three five-bit sources; "
                               "each interior value-slope jump equals its outcome probability.",
            "rows": rows}
    args.output.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
