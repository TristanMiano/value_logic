"""Same-fixture decisions from pooled, conditionally independent approval jobs."""
from itertools import product

import sympy as sp

Q = sp.Rational


def partitions(n):
    """Restricted-growth strings enumerate each unlabeled partition once."""
    def extend(labels):
        if len(labels) == n:
            yield tuple(labels)
            return
        for k in range(max(labels) + 2):
            yield from extend(labels + [k])
    return extend([0])


def return_models():
    n = 4
    uniform = sp.ones(n) / n
    v = sp.Matrix([2, -1, -1, 0])
    reflection = sp.eye(n) - 2 * v * v.T / v.dot(v)
    y = sp.Matrix([1, 1, -1, -1]) / 2
    frames = [sp.eye(n), reflection]
    models = []
    base = uniform + (sp.eye(n) - uniform) / 10
    second = base[[2, 1, 3, 0], :]
    for frame in frames:
        z = frame * y
        trans = uniform + (sp.eye(n) - uniform) / 20 + z * z.T / 2
        sensors = [base * frame.T, second * frame.T]
        assert min(trans) > 0 and trans * sp.ones(n, 1) == sp.ones(n, 1)
        assert all(min(s) > 0 and s.det() != 0 for s in sensors)
        models.append((trans, sensors))
    for i, j, lag in product(range(2), range(2), range(6)):
        table = [s[i] * p**lag * s[j].T / n for p, s in models]
        assert table[0] == table[1]
    return models


def bounds(pair_zero, pair_next, approved):
    """Read the trace bounds entirely from paid report tables."""
    n = pair_zero.rows
    inv = pair_zero.inv()
    change = pair_next * inv
    approval = approved * inv
    eigenvalues = list(approval.eigenvals())
    lower, upper = 0, 0
    for level in eigenvalues:
        proj = sp.eye(n)
        for other in eigenvalues:
            if other != level:
                proj = proj * (approval - other * sp.eye(n)) / (level - other)
        size = proj.trace()
        first = (proj * change).trace()
        rounded = sp.floor(first)
        best_diagonal = rounded + (first - rounded)**2
        second = (proj * change * proj * change).trace()
        lower += first**2 / size
        upper += min(best_diagonal, second)
    return lower / n, upper / n


def refines(fine, coarse):
    return all(fine[i] != fine[j] or coarse[i] == coarse[j]
               for i in range(len(fine)) for j in range(i))


def main():
    n = 4
    price = Q(18, 100)
    for trans, (a, b) in return_models():
        joint = a * b.T / n
        shifted = a * trans * b.T / n
        same_all = sum(trans[i, i]**2 for i in range(n)) / n
        same_ends = (trans**2).trace() / n
        print("uniform repeat, same at all three, same at endpoints",
              trans.trace()/n, same_all, same_ends)
        intervals = {}
        for labels in partitions(n):
            h = sp.diag(*[Q(1 + k, 5) for k in labels])
            lo, hi = bounds(joint, shifted, a * h * b.T / n)
            intervals[labels] = lo, hi
            assert lo <= same_all <= hi
            if len(set(labels)) == n:
                assert lo == hi == same_all
        for f, c in product(intervals, repeat=2):
            if refines(f, c):
                assert intervals[c][0] <= intervals[f][0] <= intervals[f][1] <= intervals[c][1]
        decisions = [(lab, lo, hi) for lab, (lo, hi) in intervals.items() if lo > price or hi < price]
        least = min(len(set(lab)) for lab, _, _ in decisions)
        print("among", len(intervals), "partitions, decisive", len(decisions),
              "fewest approval levels", least)
        for lab, lo, hi in decisions:
            if len(set(lab)) == least:
                print("  ", lab, (lo, hi), (float(lo), float(hi)))
        print("pair-only interval", intervals[(0, 0, 0, 0)])
        print("isolate second mode", intervals[(0, 1, 0, 0)])


if __name__ == "__main__":
    main()
