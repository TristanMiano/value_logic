"""Exact integer checks for the adaptive keeper in choice.md. No dependencies."""
from itertools import product


def infer(observed, lo, hi):
    """None if inconsistent, else sharp interval and a realizing plan menu."""
    def cost(a, b):
        added = sum(u for bit, u in zip(bits, hi) if bit & a & ~b)
        removed = sum(l for bit, l in zip(bits, lo) if bit & b & ~a)
        return added - removed

    bits = [1 << i for i in range(len(lo))]
    if any(left - right > cost(a, b)
           for a, (left, _) in observed.items() for b, (_, right) in observed.items()):
        return None
    low = max(left - cost(a, 0) for a, (left, _) in observed.items())
    high = min(right + cost(0, b) for b, (_, right) in observed.items())

    def menu(h):
        return [[v - cost(a, s) for s in range(1 << len(bits))]
                for a, (v, _) in {0: (h, h), **observed}.items()]

    return low, high, menu


def all_tables(lo, hi):
    """Enumerate by imposing only adjacent inequalities on the cube."""
    def extend(values):
        s = len(values)
        if s == 1 << len(lo):
            yield values
            return
        pred = [(values[s ^ (1 << j)], l, u) for j, (l, u) in enumerate(zip(lo, hi))
                if s & (1 << j)]
        for y in range(max(v + l for v, l, _ in pred), min(v + u for v, _, u in pred) + 1):
            yield from extend(values + (y,))

    # Probes are between -1 and 2 and all steps have magnitude at most 2.
    for h in range(-1 - 2 * len(lo), 3 + 2 * len(lo)):
        yield from extend((h,))


def check(lo, hi, windows):
    tables = list(all_tables(lo, hi))
    masks = range(1, 1 << len(lo))
    possible = {(s, w): {t for t in tables if w[0] <= t[s] <= w[1]}
                for s in masks for w in windows}
    count = valid = 0
    for readings in product([None] + windows, repeat=len(masks)):
        observed = {s: w for s, w in zip(masks, readings) if w}
        if not observed:
            continue
        count += 1
        feasible = set.intersection(*(possible[item] for item in observed.items()))
        result = infer(observed, lo, hi)
        assert bool(feasible) == (result is not None)
        if feasible:
            valid += 1
            low, high, menu = result
            assert {t[0] for t in feasible} == set(range(low, high + 1))
            for h in {low, high}:
                plans = menu(h)
                for p in plans:
                    slopes = [p[1 << j] - p[0] for j in range(len(lo))]
                    assert all(l <= x <= u for l, x, u in zip(lo, slopes, hi))
                    for s in masks:
                        assert p[s] == p[0] + sum(x for j, x in enumerate(slopes) if s & (1 << j))
                y = tuple(map(max, zip(*plans)))
                assert y in feasible and y[0] == h
    print(len(lo), "jobs:", count, "records,", valid, "consistent")


if __name__ == "__main__":
    # Prices in twentieths. Three pairs of fixed plans with opposite idle prices.
    for h in (-4, 0, 2):
        harbor, town = [h, 20, h + 16, 36], [h, h + 16, 20, 36]
        assert list(map(max, harbor, town)) == [h, 20, 20, 36]
        assert harbor[2] - 16 == h
    # Job gains at most .9, observed prices of 1, 1, 1.8.
    bounds = (0, 0), (18, 18)
    assert infer({1: (20, 20), 2: (20, 20), 3: (36, 36)}, *bounds)[:2] == (2, 20)
    singles = {1: (18, 22), 2: (18, 22)}
    assert infer(singles, *bounds)[:2] == (0, 22)
    assert infer({**singles, 3: (39, 39)}, *bounds)[:2] == (3, 22)
    check((0, 0), (1, 2), [(a, b) for a in range(-1, 3) for b in range(a, 3)])
    check((-1, 0, 1), (0, 2, 2), [(-1, 0), (0, 0), (1, 2)])
