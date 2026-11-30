"""A globally repeating and a globally aperiodic pattern with matching local inspections."""

from collections import Counter
from fractions import Fraction as F


def products(m):
    a = "1" * m + "0" * m
    b = "1" * (2*m) + "0" * (2*m)
    return a+b+a+b, a+a+b+b


def windows(word, width):
    n = len(word)
    return Counter((word + word)[i:i+width] for i in range(n))


def period(word):
    return next(k for k in range(1, len(word)+1) if word == word[k:] + word[:k])


def probe(word):
    return Counter((c, word[(i + len(word)//2) % len(word)]) for i, c in enumerate(word))


def main():
    for m in range(1, 17):
        p, q = products(m)
        n = len(p)
        assert n == len(q) == 12*m
        assert period(p) == n//2 and period(q) == n
        assert all(windows(p, w) == windows(q, w) for w in range(1, m+2))
        first = next(w for w in range(m+2, n+1) if windows(p, w) != windows(q, w))
        assert first == 2*m + 2
        receipts = [probe(word) for word in (p, q)]
        accuracy = F(sum(max(freq[key] for freq in receipts) for key in set.union(
            *(set(freq) for freq in receipts))), 2*n)
        assert accuracy == F(5, 6)
        if m in (1, 2, 4, 8, 16):
            print("scale, length, periods, first separating contiguous width, remote accuracy",
                  m, n, period(p), period(q), first, accuracy)
    print("16 separate scales checked")


if __name__ == "__main__":
    main()
