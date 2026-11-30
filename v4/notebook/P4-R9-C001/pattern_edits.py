"""Editable components at exactly matched local cost, with explicit paths."""

from collections import defaultdict, deque
from itertools import combinations

from patterns import balanced, orbit, signature


def span(a, b):
    difference = int(a, 2) ^ int(b, 2)
    return difference.bit_length() - (difference & -difference).bit_length() + 1


def components(group, window):
    neighbors = {w: [] for w in group}
    for a, b in combinations(group, 2):
        if span(a, b) <= window:
            neighbors[a].append(b)
            neighbors[b].append(a)
    remaining = set(group)
    while remaining:
        start = min(remaining)
        stack = [start]
        found = {start}
        while stack:
            for v in neighbors[stack.pop()]:
                if v not in found:
                    found.add(v)
                    stack.append(v)
        remaining -= found
        yield sorted(found), neighbors


def path(neighbors, a, b):
    parent = {a: None}
    queue = deque([a])
    while b not in parent:
        current = queue.popleft()
        for v in neighbors[current]:
            if v not in parent:
                parent[v] = current
                queue.append(v)

    out = [b]
    while out[-1] != a:
        out.append(parent[out[-1]])
    return out[::-1]


def summarize(words, k, windows):
    groups = defaultdict(list)
    for w in words:
        groups[signature(w, k)].append(w)
    for width in windows:
        count = largest = 0
        best = (0, None)
        for group in groups.values():
            for component, neighbors in components(group, width):
                # Products in one symmetry orbit are ineligible examples.
                reps = {}
                for w in component:
                    reps.setdefault(min(orbit(w)), w)
                if len(reps) <= 1:
                    continue
                count += len(component)
                largest = max(largest, len(component))
                for a, b in combinations(sorted(reps.values()), 2):
                    distance = min((int(a, 2) ^ j).bit_count() for j in orbit(b))
                    if distance > best[0] or (distance == best[0] and (a, b) < best[1]):
                        best = distance, (a, b)
                        witness = path(neighbors, a, b)
        print(k, width, "editable", count, "largest component", largest,
              "distance", best[0], "path", witness if count else [])


if __name__ == "__main__":
    for order in range(2, 6):
        summarize(balanced(12), order, [2, 3, 4, 6])
