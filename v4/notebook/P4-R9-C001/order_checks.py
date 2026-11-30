"""Exact stopping decisions when neither single file predicts a fair outcome."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product


def compare(reliability, price):
    n, m = len(reliability), len(reliability[0])
    # Each single observation has a content label and one balanced receipt bit.
    joint = defaultdict(lambda: [F(0), F(0)])
    for i, j, outcome, key in product(range(n), range(m), range(2), range(2)):
        correct = (1 + reliability[i][j]) / 2
        for error, chance in [(0, correct), (1, 1 - correct)]:
            a, b = (i, key), (j, key ^ outcome ^ error)
            joint[a,b][outcome] += chance / (4 * n * m)
    answers = []
    for first in (0, 1):
        content = defaultdict(lambda: [F(0), F(0)])
        after_both = defaultdict(F)
        for labels, mass in joint.items():
            label = labels[first]
            for y in (0, 1):
                content[label][y] += mass[y]
            after_both[label] += max(mass)
        assert all(mass[0] == mass[1] for mass in content.values())
        value = sum(max(max(mass), after_both[k] - price * sum(mass))
                    for k, mass in content.items())
        answers.append(value)
    return answers


if __name__ == "__main__":
    screened = [[F(1)], [F(0)]]
    assert compare(screened, F(3, 10)) == [F(3, 5), F(1, 2)]
    rows = [F(3, 10), F(3, 5), F(3, 5)]
    columns = [F(2, 5), F(2, 5), F(7, 10)]
    crossing = [[r + c - F(1, 2) for c in columns] for r in rows]
    for price in [F(0), F(18, 100), F(25, 100), F(32, 100), F(1, 2)]:
        print("second-file price", price, "A first, B first:", *compare(crossing, price))
