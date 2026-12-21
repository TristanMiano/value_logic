"""Real-valued relay grades. Integer certificate for the lemma in real.md.

C010, Codex (GPT-6), December 21, 2026. Only the Python standard library.
No continuous optimization. Closed cells deliberately allow extra cases.
"""
from collections import Counter
from fractions import Fraction
from itertools import product

# Canonical types 00, 01, 10, 11. Twenty times the weights of the grades
# on the two outcomes of each of the two hurdle disciplines.
M = ((9, 1, 9, 1), (9, 1, 1, 9), (1, 9, 9, 1), (1, 9, 1, 9))


def tests():
    """180 times a valid lower bound on a block's total endpoint error."""
    for v in product((-9, -1, 0, 1, 9), repeat=4):
        a = tuple(sum(x*y for x, y in zip(v, col)) for col in zip(*M))
        offset = sum(min(0, x) for x in a)
        offset -= 20 * sum(i*x + max(x, 0) for i, x in enumerate(v))
        yield a, offset


def blocks():
    cuts = list(tests())
    result = {}
    for cells in product(range(4), repeat=4):
        lower = max(sum(x*y for x, y in zip(a, cells)) + b for a, b in cuts)
        if lower < 90:
            result[cells] = lower
    return result


def canonical(swap, fx, fy):
    """Positions in the original block, and true bits given canonical label."""
    flip = (fx, fy)
    order = []
    for j in (swap, 1-swap):
        order.extend((2*j + flip[j], 2*j + 1 - flip[j]))
    decode = [((i//2, i%2)[swap] ^ fx, (i//2, i%2)[1-swap] ^ fy)
              for i in range(4)]
    return order, decode


def exposures(cells, decode):
    total = 0
    for j in (0, 1):
        k = sum(decode[s][j] for s in cells[1+2*j:5+2*j])
        total += k*(4-k)
    return total


def main():
    parts = blocks()
    assert len(parts) == 29
    hist = Counter()
    minima = {}
    for flags in product((0, 1), repeat=3):
        order, decode = canonical(*flags)
        undo = [order.index(i) for i in range(4)]
        for a, b in product(parts, repeat=2):
            marks = [block[i] for block in (a, b) for i in undo]
            k = exposures(marks, decode)
            hist[k] += 1
            minima[k] = min(minima.get(k, 180), parts[a] + parts[b])
    assert hist == {3: 292, 4: 556, 6: 1192, 7: 3068, 8: 1620}
    assert minima == {3: 40, 4: 0, 6: 40, 7: 0, 8: 0}
    for k in sorted(hist):
        print(k, hist[k], Fraction(minima[k], 180))
    t = Fraction(2, 11)
    assert 4*t/(1+t) + Fraction(3, 4)*(1-t)**3 > Fraction(41, 40)


if __name__ == '__main__':
    main()
