"""Exhaustive distributions after independent 10% tile flips for fixed strips."""

from collections import Counter
from fractions import Fraction as F


def distribution(input_word, motif):
    """Count overlapping failures. Numerators share the denominator 10**n."""
    n, j = len(input_word), len(motif)
    code = int(input_word, 2)
    numerators = Counter()
    for output in range(2 ** n):
        word = f"{output:0{n}b}"
        failures = sum(word[i:i + j] == motif for i in range(n - j + 1))
        distance = (code ^ output).bit_count()
        numerators[failures] += 9 ** (n - distance)
    assert sum(numerators.values()) == 10 ** n
    return {c: F(v, 10 ** n) for c, v in numerators.items()}


def raw(law, degree):
    return sum(v * c ** degree for c, v in law.items())


if __name__ == "__main__":
    pairs = [(2, "000010101111", "001100110011"),
             (3, "000100111011", "000101100111"),
             (5, "001010110101", "001011010101")]
    for k, a, b in pairs:
        left, right = (distribution(v, "00") for v in (a, b))
        for j in range(1, k):
            assert raw(left, j) == raw(right, j)
        for law in [left, right]:
            mean = raw(law, 1)
            print("width", k, "mean, variance, probability of at least three, any:",
                  [float(x) for x in (mean, raw(law, 2) - mean ** 2,
                                       sum(v for c,v in law.items() if c >= 3),
                                       1 - law[0])])
        diff = sum(abs(left.get(i, 0) - right.get(i, 0)) for i in left.keys() | right.keys()) / 2
        print("distance between count laws", float(diff))
