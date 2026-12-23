"""P7-C012, Codex (GPT-6). Exact score laws and joint-moment checks."""

from collections import defaultdict
from fractions import Fraction as Q
from math import comb

LOW, MID, HIGH = Q(1, 16), Q(3, 16), Q(5, 16)


def report(law, b, k=0):
    """Joint probabilities of a score and each labelled string of k needs."""
    mass = defaultdict(Q)
    for h, p in law:
        z = h + b * p
        assert min(h, p, z) >= 0 and max(h, p, z) <= 1
        for word in range(2**k):
            heads = word.bit_count()
            mass[z, word] += p**heads * (1 - p)**(k - heads) / len(law)
    assert sum(mass.values()) == 1
    return mass


def moment(law, a, b):
    return sum(h**a * p**b for h, p in law) / len(law)


def residual(law):
    h, p = moment(law, 1, 0), moment(law, 0, 1)
    return moment(law, 2, 0) - h**2 - (
        (moment(law, 1, 1) - h * p) ** 2 / (moment(law, 0, 2) - p**2)
    )


def two_prices():
    def affine(h0, h1, x):
        return [(h0 + (h1 - h0) * p, p) for p in (x, 1 - x)]

    a = affine(Q(0), Q(3, 16), Q(3, 8))
    b = affine(Q(1, 6), Q(1, 48), Q(1, 8))
    for fee in (LOW, HIGH):
        assert report(a, fee) == report(b, fee) == report(a + b, fee)
        assert report(a, fee, 1) != report(b, fee, 1)
    assert residual(a) == residual(b) == 0 < residual(a + b)
    assert residual(a + b) == Q(1, 1280) and residual(3 * a + b) == Q(1, 1024)
    for law, v in ((a, Q(1, 64)), (3 * a + b, Q(3, 64)), (b, Q(9, 64))):
        assert moment(law, 0, 2) - moment(law, 0, 1)**2 == v
    assert sorted(z for z, _ in report(a, MID)) == [Q(9, 64), Q(15, 64)]
    assert sorted(z for z, _ in report(b, MID)) == [Q(11, 64), Q(13, 64)]
    print("two tariffs: identical laws, mixture residual", residual(a + b))


def one_tariff():
    fee = Q(1, 8)
    a = [(fee + Q(3, 8) * p, p) for p in (Q(1, 4), Q(3, 4))]
    b = [(h - fee * delta, p + delta) for h, p in a for delta in (-fee, fee)]
    assert report(a, fee, 1) == report(b, fee, 1)
    assert residual(a) == 0 < residual(b)
    for z, prob in ((Q(1, 4), Q(1, 2)), (Q(1, 2), Q(1, 2))):
        assert (report(b, fee, 2)[z, 3] - report(a, fee, 2)[z, 3]) / prob == Q(1, 64)
    print("one tariff: one bit ties, probability both need light rises by 1/64")


def rank(rows):
    pivot = 0
    for j in range(len(rows[0])):
        pick = next((i for i in range(pivot, len(rows)) if rows[i][j]), None)
        if pick is None:
            continue
        rows[pivot], rows[pick] = rows[pick], rows[pivot]
        for i in range(pivot + 1, len(rows)):
            c = Q(rows[i][j]) / rows[pivot][j]
            rows[i] = [x - c * y for x, y in zip(rows[i], rows[pivot])]
        pivot += 1
    return pivot


def verify_design(spec, equal_steps=False):
    groups = [b for b, k in spec for _ in range(k + 1)]
    m = len(groups)
    cells = [[], []]
    shifted = [[], []]
    for bits in range(2**m):
        p, h = Q(0), Q(1, 2)
        for i, b in enumerate(groups):
            if bits & (1 << i):
                delta = Q(1 if equal_steps else 2**i, 2 ** (m + 3))
                p += delta
                h -= b * delta
        parity = bits.bit_count() % 2
        cells[parity].append((h, p))
        for flag in (0, 1):
            shifted[flag].append((h + Q(parity ^ flag, 8), p))

    for known_p, (a, b) in enumerate((cells, shifted)):
        assert all(report(a, fee, k) == report(b, fee, k) for fee, k in spec)
        if known_p:
            assert [p for _, p in a] == [p for _, p in b]
            assert len(set(p for _, p in a)) == (m + 1 if equal_steps else len(a))
            assert a[0] == (Q(1, 2), 0) and b[0] == (Q(5, 8), 0)
        elif equal_steps:
            pa = set(p for _, p in a)
            pb = set(p for _, p in b)
            assert len(pa) == m // 2 + 1 and len(pb) == (m + 1) // 2 and not pa & pb
        boundary = m + known_p
        for n in range(boundary + 1):
            # Coefficients of E[Z^(n-r) P^r] in the homogeneous degree-n basis.
            rows = []
            for fee, k in spec:
                for r in range(min(k, n) + 1):
                    rows.append([Q(0)] * r + [
                        comb(n - r, j) * fee**j for j in range(n - r + 1)
                    ])
            if known_p:
                rows.append([Q(0)] * n + [Q(1)])
            assert rank(rows) == n + 1 - int(n == boundary)
            if n < boundary:
                assert all(moment(a, n - j, j) == moment(b, n - j, j) for j in range(n + 1))
        diff = moment(a, known_p, m) - moment(b, known_p, m)
        assert diff
        if equal_steps:
            points = (len(set(p for _, p in a)), len(set(p for _, p in b)))
            print(f"M={m}, support sizes {points}, known P law={bool(known_p)}, "
                  f"first missing degree {boundary}")
            continue
        print(f"k={tuple(k for _, k in spec)}, known P law={bool(known_p)}, "
              f"first missing degree {boundary}, witness gap {diff}")


if __name__ == "__main__":
    two_prices()
    one_tariff()
    verify_design([(LOW, 2)])
    verify_design([(LOW, 1), (HIGH, 0)])
    verify_design([(LOW, 0), (MID, 0), (HIGH, 0)])
    verify_design([(LOW, 2), (MID, 1), (HIGH, 0)])
    verify_design([(LOW, 1), (HIGH, 0)], equal_steps=True)
    verify_design([(LOW, 2), (MID, 1), (HIGH, 1)], equal_steps=True)
