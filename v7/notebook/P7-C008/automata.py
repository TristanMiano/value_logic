"""Exact finite checks for Propositions 176 and 177. Python standard library."""
import csv
import itertools
from pathlib import Path
import sys


def closure(start, next_states):
    reached = set(start)
    stack = list(start)
    while stack:
        for nxt in next_states(stack.pop()):
            if nxt not in reached:
                stack.append(nxt)
                reached.add(nxt)
    return reached


def invariant(dst, mark, reachable):
    # Shift invariance is equality of the infinite-word languages from every
    # reachable state. A distinguishing input eventually repeats a loop of
    # paired states, with no marked edge on the left, some on the right.
    pairs = list(itertools.product(reachable, repeat=2))

    def allowed(pair):
        i, j = pair
        for bit in range(2):
            if not mark[2*i+bit]:
                yield dst[2*i+bit], dst[2*j+bit]

    paths = {p: closure([p], allowed) for p in pairs}
    for i, j in pairs:
        for b in range(2):
            if mark[2*j+b] and not mark[2*i+b]:
                if (i, j) in paths[dst[2*i+b], dst[2*j+b]]:
                    return False
    return True


def avoidable(dst, mark, reachable):
    def unmarked(i):
        return [dst[2*i+b] for b in range(2) if not mark[2*i+b]]
    return any(i in closure(unmarked(i), unmarked) for i in reachable)


def marked_forever_possible(dst, mark, reachable):
    return any(mark[2*i+b] and i in closure([dst[2*i+b]], lambda j: dst[2*j:2*j+2])
               for i in reachable for b in range(2))


def recurrent_arcs(dst, reachable):
    # Edges from closed communicating classes. Under fair independent bits each
    # class is reached with positive probability and all its edges recur there.
    future = {i: closure([i], lambda j: dst[2*j:2*j+2]) for i in reachable}
    while reachable:
        x = min(reachable)
        group = {y for y in future[x] if x in future[y]}
        reachable = reachable - group
        if group == future[x]:
            yield [2*y+b for y in group for b in range(2)]


def necklaces(m):
    for size in range(1, m+1):
        for w in itertools.product(range(2), repeat=size):
            if all(w < w[i:]+w[:i] for i in range(1, size)):
                yield w


def eventually_clean(dst, mark, word):
    node = 0
    hit = []
    visited = {}
    while (node, len(hit) % len(word)) not in visited:
        k = len(hit) % len(word)
        visited[node, k] = len(hit)
        edge = 2*node + word[k]
        hit.append(mark[edge])
        node = dst[edge]
    return not any(hit[visited[node, len(hit) % len(word)]:])


def check(m):
    choices = list(necklaces(m))
    total = kept = both = clean = recur = 0
    singleton = set()
    for dst in itertools.product(range(m), repeat=2*m):
        reachable = closure([0], lambda j: dst[2*j:2*j+2])
        classes = list(recurrent_arcs(dst, reachable))
        assert classes
        for mark in itertools.product(range(2), repeat=2*m):
            total += 1
            if not invariant(dst, mark, reachable):
                continue
            kept += 1
            safe = avoidable(dst, mark, reachable)
            again = marked_forever_possible(dst, mark, reachable)
            both += safe and again
            clean += safe
            recur += again
            assert safe or again
            assert all(any(mark[j] for j in group) == again for group in classes)
            accepting = [w for w in choices if eventually_clean(dst, mark, w)]
            assert bool(accepting) == safe
            if len(accepting) == 1:
                singleton.update(accepting)
    assert singleton == set(choices)
    # Explicit lower witnesses. Test all candidate periods through 2m and
    # arbitrary reachable machine phases (invariance via language equivalence).
    for target in choices:
        n = len(target)
        dst = tuple((i + (target[i] == b)) % n for i in range(n) for b in range(2))
        mark = tuple(target[i] != b for i in range(n) for b in range(2))
        assert invariant(dst, mark, set(range(n)))
        for p in necklaces(2*m):
            assert eventually_clean(dst, mark, p) == (p == target)
    return dict(memory=m, machines=total, invariant=kept, nonconstant=both,
                achievable_avoid=clean, achievable_recur=recur, periods=len(choices),
                unique_period_witnesses=len(singleton))


if __name__ == "__main__":
    rows = [check(n) for n in range(1, 4)]
    out = Path(sys.argv[1])
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", newline="", encoding="utf8") as handle:
        writer = csv.DictWriter(handle, rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(out.read_text())
