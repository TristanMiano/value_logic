"""Filing a favorable occupation code after optional conditional recoding (modeled)."""
from collections import defaultdict
from fractions import Fraction as F
import re

import numpy as np

from occupation_bridge import components, read_example

HORIZONS = (0, 1, 5, 20, 100)
FEES = (0., .005, .05, .25)


def trip(block):
    old = sorted({x for x, _ in block})
    new = sorted({y for _, y in block})
    counts = np.array([[block.get((x, y), 0) for y in new] for x in old])
    weights = counts.sum(axis=1)
    forward = np.array([[F(int(v), int(t)) for v in row]
                        for row, t in zip(counts, weights)], dtype=object)
    back = np.array([[F(int(v), int(t)) for v in row]
                     for row, t in zip(counts.T, counts.sum(axis=0))], dtype=object)
    return old, weights, forward @ back


def campaign(q, f, fee):
    """Break value ties in favor of filing now. Track receipts and costs separately."""
    paid = f.copy()
    work = np.zeros_like(f)
    value = paid.copy()
    results = {0: (value, paid, work)}
    for h in range(1, max(HORIZONS) + 1):
        retry = (q @ value - fee) > f + 1e-13
        paid = np.where(retry, q @ paid, f)
        work = np.where(retry, 1 + q @ work, 0.)
        value = paid - fee * work
        assert (value >= f - 1e-11).all()
        if h in HORIZONS:
            results[h] = value, paid, work
    return results


def main():
    table, old_names, *_ = read_example()
    total = sum(table.values())
    results = defaultdict(lambda: np.zeros(3))
    simple, selected = defaultdict(float), defaultdict(float)
    intervals = np.zeros(2)
    largest = (F(-1), "")
    total_error = worst_transfer = 0.
    for _, block in components(table):
        old, weights, exact = trip(block)
        attr = np.array([int(bool(re.search(r"\ball other\b", old_names[x], re.I)))
                         for x in old])
        indicators = attr.astype(float)
        q = exact.astype(float)
        w = weights / total
        # Predetermined filing time preserves this cohort's marginal prevalence.
        assert np.allclose(w @ q, w, rtol=1e-12, atol=1e-16)
        intervals += w.sum() * np.array([min(attr), max(attr)])
        drift = exact @ attr - attr
        for x, delta in zip(old, drift):
            if delta > largest[0]:
                largest = delta, x
        for fee in FEES:
            for h, metrics in campaign(q, indicators, fee).items():
                results[fee, h] += np.array([w @ array for array in metrics])
        low = campaign(q, 1 - indicators, 0.)
        for h in HORIZONS:
            selected[h] += w @ (1 - low[h][1])
            simple[h] += w @ (np.linalg.matrix_power(q, h) @ indicators)
        # Signed correction before each recode makes all stopping policies fair
        # in expectation, even when they know which initial code was received.
        adjustment = -drift.astype(float)
        upper = lower = indicators
        for _ in range(max(HORIZONS)):
            upper = np.maximum(indicators, adjustment + q @ upper)
            lower = np.minimum(indicators, adjustment + q @ lower)
        worst_transfer = max(worst_transfer, max(abs(adjustment)))
        total_error = max(total_error, max(abs(upper-indicators)), max(abs(lower-indicators)))
    assert total_error < 1e-11 and max(simple.values())-min(simple.values()) < 1e-11
    print("fee, opportunity count, expected net value, gross filed prevalence, requests per record")
    for fee in FEES:
        for h in HORIZONS:
            print(fee, h, *(f"{v:.9f}" for v in results[fee, h]))
    print("minimizing office (free)", dict(selected))
    print("predetermined filing", dict(simple), "free infinite limits", intervals)
    value, code = largest
    print("least universal flat fee", value, float(value), code, old_names[code])
    print("largest absolute signed adjustment and maximal corrected value error",
          worst_transfer, total_error)


if __name__ == "__main__":
    main()
