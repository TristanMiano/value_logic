"""Exact saddle checks and a constructive ReLU price approximation."""

import argparse
from fractions import Fraction as F
import json
import math
from pathlib import Path

import numpy as np

from contingent_depth import Circuit


def saddle(c, inactive):
    den = 1 - (1 - inactive) * c
    p = F(1, 2) / den
    y = (F(1, 2) + inactive * c) / den
    v = F(1, 2) + p * (F(1, 2) - c)
    dual_load = p * (inactive + (1 - inactive) * y)
    matrix = ((1 - c, F(1, 2) - inactive * c), (F(1, 2), 1))
    for j in (0, 1):
        assert p * matrix[0][j] + (1 - p) * matrix[1][j] == v
    for i in (0, 1):
        assert y * matrix[i][0] + (1 - y) * matrix[i][1] == v
    assert 0 <= p <= 1 and 0 <= y <= 1 and v >= F(1, 2)
    assert dual_load == (1 + inactive) / (4 * den * den)
    return p, y, v, dual_load


def square(net, x, precision):
    """Dyadic linear interpolant of x squared on [0,1]."""
    z = x
    result = x
    for i in range(1, precision + 1):
        over = net.positive(net.affine([(z, 1)], -F(1, 2)))
        z = net.positive(net.affine([(z, 2), (over, -4)]))
        result = net.positive(net.affine([(result, 1), (z, -F(1, 4**i))]))
    return result


def reciprocal_circuit(target):
    """Approximate s=1/[2(1-c)] via the contraction s <- .5 + c*s."""
    n = m = 1
    while F(5, 12) * F(2, 5)**n > target / 2:
        n += 1
    while F(1, 4**(m + 1)) / (2 * F(3, 5)) > target / 2:
        m += 1
    net = Circuit()
    s = net.affine()
    for _ in range(n):
        mid = net.affine([(0, F(1, 2)), (s, F(1, 2))])
        diff1 = net.positive(net.affine([(0, F(1, 2)), (s, -F(1, 2))]))
        diff2 = net.positive(net.affine([(s, F(1, 2)), (0, -F(1, 2))]))
        distance = net.affine([(diff1, 1), (diff2, 1)])
        a, b = square(net, mid, m), square(net, distance, m)
        s = net.positive(net.affine([(a, 1), (b, -1)], F(1, 2)))
    net.affine([(s, -F(1, 2))], 1)
    bound = F(5, 12) * F(2, 5)**n + F(1, 4**(m + 1)) / (2 * F(3, 5))
    assert bound <= target
    return net, n, m, bound


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("lab_market.json"))
    args = parser.parse_args()
    sample = []
    for inactive in [F(0), F(1, 4), F(1, 2), F(3, 4), F(1)]:
        for k in range(41):
            c = F(k, 100)
            p, y, v, load = saddle(c, inactive)
            if k in (0, 20, 40):
                sample.append(dict(inactive=str(inactive), price=str(c), order=str(p),
                                   adverse_regime=str(y), value=str(v), adverse_load=str(load)))
    approximations = []
    prices = np.linspace(0, .4, 1025)
    for power in (3, 6, 9, 12):
        target = F(1, 10**power)
        net, n, m, bound = reciprocal_circuit(target)
        for c in (F(0), F(1, 17), F(1, 5), F(13, 39), F(2, 5)):
            assert abs(net.run(c) - saddle(c, F(0))[2]) <= bound
        error = np.max(np.abs(net.run(prices) - (1 - .25 / (1 - prices))))
        assert error <= float(bound) + 1e-14
        # Smallest integer number of intervals with 1/(200*N^2) <= target.
        minimum_pieces = math.isqrt(target.denominator // (200 * target.numerator))
        if 200 * minimum_pieces**2 * target < 1:
            minimum_pieces += 1
        approximations.append({"target": str(target), "iterations": n, "square_levels": m,
                               "proved_error_bound": float(bound), "grid_max_error": error,
                               "shallow_unit_lower_bound": minimum_pieces - 1,
                               "compiled_relu_gates": sum(op == "relu" for op, _, _ in net.nodes),
                               "compiled_relu_depth": net.depths[-1]})
    data = {"rational_saddles": 205, "sample": sample, "approximation": approximations,
            "robust_value_drop": "1/6", "equal_environment_bill_area": -.25 * math.log(.6),
            "order_area": -.5 * math.log(.6)}
    args.output.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
