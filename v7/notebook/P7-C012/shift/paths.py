"""P7-C012. Codex (GPT-6). Direct enumeration for the adviser contrast problem.

From the repository root, python -B v7/notebook/P7-C012/shift/paths.py
produces paths.txt on stdout. Unit noise, unrestricted changes within each
mask. Sites 0 and 1 represent any fixed distinct pair by column symmetry.
"""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from math import inf


def masks(m, n, r, f):
    # Each row is a bitset of changed sites. Test the column cap separately.
    rows = [sum(1 << i for i in subset) for k in range(r + 1)
            for subset in combinations(range(n), k)]
    for a in product(rows, repeat=m):
        if all(sum((row >> i) & 1 for row in a) <= f for i in range(n)):
            yield a


def distance(left, right, full):
    # A simultaneous frontier step visits advisers, then sites. Never use
    # new sites as intermediates until the next step.
    seen, steps = 1, 0
    while not (seen & 2):
        more = seen
        for x, y in zip(left, right):
            neighbors = full ^ (x | y)
            if seen & neighbors:
                more |= neighbors
        if more == seen:
            return inf
        seen, steps = more, steps + 2
    return steps


def witness(n, left, right, length):
    # Independent graph implementation. Use signed node labels, so the
    # observation at a cell is the site label minus the adviser label.
    size = len(left) + n
    graph = [[] for _ in range(size)]
    for a, (x, y) in enumerate(zip(left, right), n):
        for i in range(n):
            if not ((x | y) >> i) & 1:
                graph[i].append(a)
                graph[a].append(i)
    labels = [inf] * size
    labels[0] = 0
    queue = [0]
    for v in queue:
        for u in graph[v]:
            if labels[u] == inf:
                labels[u] = labels[v] + 1
                queue.append(u)
    assert labels[1] == length
    if length == inf:
        # Any integer works. Constant potentials on each component fit
        # shared observations even at zero noise.
        labels = [0 if d < inf else 10**6 for d in labels]
    else:
        labels = [d if d < inf else 0 for d in labels]
    for a, (x, y) in enumerate(zip(left, right), n):
        for i in range(n):
            changed_l = x & (1 << i)
            changed_r = y & (1 << i)
            value = labels[i] - labels[a]
            obs = -value if changed_l else value if changed_r else 0
            tolerance = int(length != inf)
            assert changed_l or abs(obs - value) <= tolerance
            assert changed_r or abs(obs + value) <= tolerance
    assert labels[1] - labels[0] == (10**6 if length == inf else length)


def check(m, n, r, f):
    allowed = list(masks(m, n, r, f))
    hist = Counter()
    full = (1 << n) - 1
    for x, y in combinations_with_replacement(allowed, 2):
        steps = distance(x, y, full)
        if not hist[steps]:
            witness(n, x, y, steps)
        hist[steps] += 1
    assert hist.total() == len(allowed) * (len(allowed) + 1) // 2
    predicted = (2 if r == 0 or f == 0 or m > 4*f else
                 4 if m > 2*f and n > 4*r else inf)
    assert max(hist) == predicted, (m, n, r, f, hist)
    counts = " ".join(f"{d}={hist[d]}" for d in sorted(hist))
    print(f"{m} {n} {r} {f}  {len(allowed):5} {hist.total():9}  {predicted!s:>3}   {counts}")
    return hist.total(), predicted


if __name__ == "__main__":
    cases = [(m, n, 1, 1) for m in range(1, 6) for n in range(2, 6)]
    cases += [(2, 8, 1, 1), (3, 8, 1, 1), (4, 6, 1, 1), (3, 5, 0, 1),
              (3, 5, 1, 0), (3, 5, 2, 1), (3, 3, 2, 2), (5, 4, 1, 2),
              (5, 5, 1, 2), (9, 2, 1, 2)]
    print("Counts are unordered pairs of legal masks including repeats.")
    print("m n r f  masks     pairs  max   distance=count")
    results = [check(*case) for case in cases]
    print("Checked", len(results), "grids and", sum(n for n, _ in results), "mask pairs.")
    print("Cases by worst distance", dict(Counter(d for _, d in results)))


# Self-review by Codex (GPT-6), December 22, 2026 Pacific, paths.py only.
# AIM_BALANCE. C1 asks when judgements recover shared facts. Checked finite
# recovery and indistinguishable alternatives on the same masks. Error here
# concerns log contrasts under a specified model, not learned calibration.
# EXPLORATION_MODE. The two-step voting test led to the longer path question.
# Some six-edge paths coexist with disconnection, so we retain the histogram
# and compare the threshold only to the maximum. This bounded check ends at
# the listed grids. Next test incomplete panels with known missing reports.
