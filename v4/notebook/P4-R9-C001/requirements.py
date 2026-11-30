"""All extreme price comparisons for finite two-input production menus."""

from fractions import Fraction as F
from itertools import combinations


def price(route, p):
    return route[0] * p + route[1] * (1 - p)


def difference(a, b):
    """Largest signed price gap C_a-C_b, plus an exact maximizing price."""
    candidates = {F(0), F(1)}
    for i, j in combinations(set(a) | set(b), 2):
        slope = (i[0] - i[1]) - (j[0] - j[1])
        if slope:
            x = F(j[1] - i[1], slope)
            if 0 <= x <= 1:
                candidates.add(x)
    def cost(menu, p):
        return min(price(route, p) for route in menu)
    return max((cost(a, p) - cost(b, p), p) for p in candidates)


if __name__ == "__main__":
    red = [(1, 3), (3, 1)]
    blue = red + [(2, 2)]
    assert difference(red, blue)[0] == difference(blue, red)[0] == 0
    neither_axis = [(0, 3), (3, 0)]
    compromise = neither_axis + [(1, 1)]
    assert difference(neither_axis, compromise) == (F(1, 2), F(1, 2))
    print("midpoint and existing routes, both price gaps:", difference(red, blue),
          difference(blue, red))
    print("compromise, worst red premium and red-input price share:",
          difference(neither_axis, compromise))
