"""Exact certificates for two cyclic labels with joint, early or successive delivery."""
from collections import Counter
from itertools import product


FIVE_RECTANGLES = [
    ((0, 2), (2, 4)), ((0, 2), (3, 0)), ((1, 3), (2, 4)), ((1, 3), (3, 0)),
    ((2, 4), (1, 3)), ((3, 0), (4, 1)), ((4, 1), (0, 2)), ((4, 1), (4, 1)),
]


def fold(x, target):
    """Map a longer odd cycle to a short one by adding return trips along its first edge."""
    return x if x < target else (x - target) % 2


def local_symbol(x, n):
    return 2 if n % 2 and x == n-1 else x % 2


def codes(n):
    """Return tables issued upon observing both source labels."""
    joint, early = {}, {}
    base = {0, 2, 4}
    rectangles = FIVE_RECTANGLES if n == 5 else [
        ({(x+t) % 7 for x in base}, {(y+2*t) % 7 for y in base}) for t in range(7)]
    for x, y in product(range(n), repeat=2):
        if n == 3 or n % 2 == 0:
            label = (local_symbol(x, n), local_symbol(y, n))
            joint[x, y] = early[x, y] = label
        else:
            joint[x, y] = (fold(x, 5) + 2*fold(y, 5)) % 5
            target = min(7, n)
            early[x, y] = next(t for t, (a, b) in enumerate(rectangles)
                               if fold(x, target) in a and fold(y, target) in b)
    return joint, early


def consistent(table, key, answer):
    """A repeated observation must authorize the very same decision."""
    assert table.setdefault(key, answer) == answer


def check(n):
    joint, early = codes(n)
    pair_decoder, first_decoder, second_decoder, local_decoder = {}, {}, {}, {}
    for x, y in product(range(n), repeat=2):
        for a, b in product((x, (x-1) % n), (y, (y-1) % n)):
            consistent(pair_decoder, (joint[x, y], a, b), (x, y))
            consistent(first_decoder, (early[x, y], a), x)
            consistent(second_decoder, (early[x, y], b), y)
            consistent(local_decoder, (local_symbol(x, n), a), x)
    stream = len({local_symbol(x, n) for x in range(n)})**2
    sizes = len(set(joint.values())), len(set(early.values())), stream
    expected = (4, 4, 4) if n % 2 == 0 else (
        (9, 9, 9) if n == 3 else (5, 8 if n == 5 else 7, 9))
    assert sizes == expected
    return sizes


def five_symbol_trade():
    """Optimize for one early customer at the expense of exact joint service."""
    # On edges (0,1), (1,2), (2,3), (3,4), (4,0), prefer the following endpoints.
    winner = (0, 2, 2, 3, 0)
    early = {}
    for x, y in product(range(5), repeat=2):
        def success(tag):
            u, v = (x-tag) % 5, (y-2*tag) % 5
            return sum(winner[e] == i for i in (u, v) for e in (i, (i-1) % 5))
        early[x, y] = max(range(5), key=success)
    deferred, _ = codes(5)
    def score_archive(archive):
        first, second, both = set(), set(), set()
        for (x, y), tag in archive.items():
            for a in (x, (x-1) % 5):
                first.add((tag, a, x, y))
                for b in (y, (y-1) % 5):
                    both.add((tag, a, b))
            for b in (y, (y-1) % 5):
                second.add((tag, b, y, x))
        # Each local decoder chooses the endpoint with more compatible partner labels.
        def best_score(samples):
            counts = Counter((tag, edge, label) for tag, edge, label, partner in samples)
            return sum(max(counts[tag, edge, edge], counts[tag, edge, (edge+1) % 5])
                       for tag, edge in product(range(5), repeat=2))
        return best_score(first) + best_score(second), len(both)

    for name, archive in (("perfect deferred", deferred), ("best early", early)):
        scores = score_archive(archive)
        assert scores == ((50, 100) if name == "perfect deferred" else (95, 90))
        print(name, "best early and joint successes per 100", *scores)
    outcomes = Counter(score_archive(deferred | {cell: new}) for cell, old in deferred.items()
                       for new in range(5) if new != old)
    assert outcomes == {(54, 97): 100}
    print("single-cell revisions of the deferred archive", dict(outcomes))

    # Reserve exact service for the first customer; reverse the roles for the other extreme.
    accurate = [0, 0]
    for x, y in product(range(5), repeat=2):
        options = [t for t in range(5) if (x-t) % 5 in (0, 2)]
        def second_score(t):
            v = (y-2*t) % 5
            return sum(winner[e] == v for e in (v, (v-1) % 5))
        tag = max(options, key=second_score)
        for i, target in enumerate(((x-tag) % 5, (y-2*tag) % 5)):
            accurate[i] += sum(winner[e] == target for e in (target, (target-1) % 5))
    assert accurate == [50, 45]
    print("five symbols prioritizing first buyer, successes per 50 in each role", *accurate)


def repaired_pentagons(split_first, split_second):
    def reading(x, edge, split):
        # The upgraded instrument names its exact endpoint on the former 40 reading.
        return (edge, x) if split and edge == 4 else (edge, None)

    joint, early = codes(5)
    first, second, pair = {}, {}, {}
    for x, y in product(range(5), repeat=2):
        separate = (x % 2 if split_first else local_symbol(x, 5),
                    y % 2 if split_second else local_symbol(y, 5))
        joint_tag = separate if split_first and split_second else joint[x, y]
        early_tag = separate if split_first or split_second else early[x, y]
        for a, b in product((x, (x-1) % 5), (y, (y-1) % 5)):
            observed_a = reading(x, a, split_first)
            observed_b = reading(y, b, split_second)
            consistent(first, (early_tag, observed_a), x)
            consistent(second, (early_tag, observed_b), y)
            consistent(pair, (joint_tag, observed_a, observed_b), (x, y))
    sizes = len({key[0] for key in pair}), len({key[0] for key in first})
    expected = [(5, 8), (5, 6), (4, 4)][int(split_first)+int(split_second)]
    assert sizes == expected
    return sizes


if __name__ == "__main__":
    for n in range(3, 32):
        print(n, *check(n))
    print("source and incident-readout pairs checked", sum(4*n*n for n in range(3, 32)))
    five_symbol_trade()
    for split in product((False, True), repeat=2):
        print("split on each of two instruments", split, "joint and early symbols", *repaired_pentagons(*split))
