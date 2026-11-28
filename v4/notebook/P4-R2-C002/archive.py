"""Finite archives for questions disclosed after the evidence has disappeared."""

from fractions import Fraction as F
from itertools import combinations, product

STATES = tuple(product((0, 1), repeat=3))
QUESTIONS = tuple(tuple(bits) + tuple(bits[i] ^ bits[j] for i, j in
                                      combinations(range(3), 2)) for bits in STATES)


def partitions(size, limit):
    """Unlabelled message cells. The next item joins a cell or starts the next."""
    def extend(cells, item):
        if item == size:
            yield tuple(tuple(cell) for cell in cells)
            return
        for cell in cells:
            cell.append(item)
            yield from extend(cells, item + 1)
            cell.pop()
        if len(cells) < limit:
            cells.append([item])
            yield from extend(cells, item + 1)
            cells.pop()

    yield from extend([], 0)


def counts(cells):
    by_question = [0] * 6
    for cell in cells:
        for j in range(6):
            ones = sum(QUESTIONS[i][j] for i in cell)
            by_question[j] += max(ones, len(cell) - ones)
    return sum(by_question[3:]), sum(by_question[:3])  # relations, absolute bits


def cells_for(key):
    out = {}
    for i, row in enumerate(QUESTIONS):
        out.setdefault(key(row), []).append(i)
    return tuple(out.values())


def score(pair, share):
    return ((1 - share) * pair[0] + share * pair[1]) / 24


def main():
    pareto = {}
    for bits in range(4):
        # With eight symbols the identity archive is pointwise optimal.
        if bits == 3:
            pareto[bits] = {(24, 24)}
            continue
        pairs = [counts(cells) for cells in partitions(8, 2**bits)]
        unique = set(pairs)
        pareto[bits] = {p for p in unique if not any(q != p and q[0] >= p[0]
                         and q[1] >= p[1] for q in unique)}
        print("bits, partitions, nondominated (relations, absolute) / 24:",
              bits, len(pairs), sorted(pareto[bits], reverse=True))
    relation = counts(cells_for(lambda r: (r[3], r[5])))
    direct = counts(cells_for(lambda r: r[:2]))
    assert relation == (24, 12) and direct == (16, 20)

    # Under the same average two-bit budget, a public schedule may give
    # different cases different widths, chosen before seeing their states.
    # Vertices of that budget polytope use width two or a pair straddling two.
    feasible = set(pareto[2])
    for low in (0, 1):
        high_share = F(2 - low, 3 - low)
        for left in pareto[low]:
            feasible.add(tuple((1 - high_share)*x + high_share*24 for x in left))
    sparse = (F(20), F(20))  # full record on two of three, guess on the rest
    assert sparse in feasible
    robust_cells = ((0, 1, 2), (3, 4, 5), (6,), (7,))
    assert counts(robust_cells) == (19, 19)
    assert max(score(p, F(1, 2)) for p in pareto[2]) == F(19, 24)
    assert max(score(p, F(1, 2)) for p in feasible) == F(5, 6)

    def upper_segments(candidates):
        changes = {F(0), F(1)}
        for (p, a), (q, b) in combinations(candidates, 2):
            slopes = (a - p) - (b - q)
            if slopes:
                x = F(q - p, slopes)
                if 0 < x < 1:
                    changes.add(x)
        intervals = []
        ordered = sorted(changes)
        for lo, hi in zip(ordered, ordered[1:]):
            midpoint = (lo + hi) / 2
            best = max(candidates, key=lambda p: score(p, midpoint))
            if intervals and intervals[-1][2] == best:
                intervals[-1] = (intervals[-1][0], hi, best)
            else:
                intervals.append((lo, hi, best))
        return intervals

    for description, candidates in (("two bits on every case", pareto[2]),
                                    ("two bits on average", feasible)):
        print(description, "optimal intervals of the share of absolute queries:")
        for lo, hi, best in upper_segments(candidates):
            print(" ", str(lo), str(hi), tuple(str(value) for value in best))
        for share in (F(0), F(1, 2), F(1)):
            print("  share, best accuracy:", share,
                  max(score(p, share) for p in candidates))
    assert upper_segments(feasible)[0] == (0, F(7, 22), relation)
    assert all((x[0] ^ x[1]) ^ (x[1] ^ x[2]) == (x[0] ^ x[2]) for x in STATES)
    assert 35 * (-5) + 22 * 8 == 1


if __name__ == "__main__":
    main()
