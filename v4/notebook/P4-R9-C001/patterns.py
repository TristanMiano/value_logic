"""Exact finite search over publicly visible designs. Python standard library."""

from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations, product


def balanced(n):
    return ["".join(w) for w in product("01", repeat=n) if w.count("1") * 2 == n]


def counts(w, j):
    return Counter(w[i:i + j] for i in range(len(w) - j + 1))


def signature(w, k):
    local = tuple(tuple(sorted(counts(w, j).items())) for j in range(1, k + 1))
    return w[:k - 1], w[len(w) - k + 1:], local


@cache
def orbit(w):
    complement = w.translate(str.maketrans("01", "10"))
    return frozenset(int(s[i:] + s[:i], 2)
                     for s in (w, w[::-1], complement, complement[::-1])
                     for i in range(len(s)))


def search(words, k):
    groups = defaultdict(list)
    for word in words:
        groups[signature(word, k)].append(word)
    participating = max_orbits = 0
    best = (0, None)
    # Distance modulo the transformations is the same for all orbit members.
    for group in groups.values():
        reps = {}
        for w in group:
            reps.setdefault(min(orbit(w)), w)
        if len(reps) < 2:
            continue
        participating += len(group)
        max_orbits = max(max_orbits, len(reps))
        for a, b in combinations(sorted(reps.values()), 2):
            distance = min((int(a, 2) ^ y).bit_count() for y in orbit(b))
            if distance > best[0] or (distance == best[0] and (a, b) < best[1]):
                best = distance, (a, b)
    return len(groups), participating, max_orbits, best


def separators(a, b, k):
    for j in range(k + 1, len(a) + 1):
        ca, cb = counts(a, j), counts(b, j)
        delta = {w: ca[w] - cb[w] for w in ca.keys() | cb.keys() if ca[w] != cb[w]}
        if delta:
            largest = min(delta, key=lambda w: (-abs(delta[w]), w))
            break
    prefix = [a[:i].count("1") - b[:i].count("1") for i in range(1, len(a) + 1)]
    return (largest, ca[largest], cb[largest], max(map(abs, prefix)),
            Fraction(sum(prefix), len(prefix)))


def pooled_feasible(n, add_midpoint):
    """Hard joint input capacities (2n,2n), with n independently made units."""
    routes = ((1, 3), (3, 1), (2, 2)) if add_midpoint else ((1, 3), (3, 1))
    costs = {(0, 0)}
    for _ in range(n):
        costs = {(x + u, y + v) for x, y in costs for u, v in routes
                 if x + u <= 2 * n and y + v <= 2 * n}
    return bool(costs)


if __name__ == "__main__":
    words = balanced(12)
    for k in range(1, 6):
        classes, exposed, largest, (delta, pair) = search(words, k)
        print(k, "classes", classes, "products with partners", exposed,
              "largest inequivalent membership", largest, "distance", delta, pair)
        if pair:
            print("  separating local feature and counts, max prefix, mean prefix:",
                  separators(*pair, k))
    for n in range(1, 7):
        print("units", n, "red feasible", pooled_feasible(n, False),
              "blue feasible", pooled_feasible(n, True))
