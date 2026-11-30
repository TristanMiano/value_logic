"""Exact decomposition of individual, selective and transmission changes; audit cost."""

from fractions import Fraction as F
from functools import cache
from math import comb


def decompose(before, revised, offspring, plus_children):
    n = len(before)
    total = sum(offspring)
    old = F(sum(before), n)
    post = F(sum(revised), n)
    parental = F(sum(w * sign for w, sign in zip(offspring, revised)), total)
    child = F(sum(plus_children), total)
    moves = post - old, parental - post, child - parental
    assert sum(moves) == child - old
    return old, post, parental, child, moves


def audit(price, missing=6, threshold=4):
    """Uniform prior on how many missing parent labels are plus, inspected without replacement."""
    @cache
    def visit(r, b):
        remaining = missing - r - b
        weights = [comb(j + r, r) * comb(missing - j - r, b) for j in range(remaining + 1)]
        event = F(sum(w for j, w in enumerate(weights) if r + j >= threshold), sum(weights))
        correct = max(event, 1 - event)
        stop = correct, F(0)
        if remaining == 0 or correct == 1:
            return stop
        p = F(r + 1, r + b + 2)
        yes, no = visit(r + 1, b), visit(r, b + 1)
        more = (p * yes[0] + (1 - p) * no[0],
                1 + p * yes[1] + (1 - p) * no[1])
        return more if more[0] - price * more[1] > correct else stop
    return visit(0, 0)


if __name__ == "__main__":
    pre = [1] * 10 + [0] * 10
    post = [1] * 8 + [0] * 12
    weights = [3 if v else 1 for v in post]
    children = [3] * 7 + [0] + [1] + [0] * 11
    print("old, post, selected, next and decomposition", decompose(pre, post, weights, children))
    for price in [F(0), F(1,50), F(1,20), F(1,10), F(1,5)]:
        accuracy, reads = audit(price)
        print("fee", price, "accuracy", float(accuracy), "expected labels", float(reads),
              "net", float(accuracy - price * reads))
