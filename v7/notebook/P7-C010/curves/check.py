"""Exact finite checks for 'Which game can the same judgments teach?'.

Run with standard Python >= 3.10, assertions enabled. A coalition is an
n-bit mask. A game is a truth table packed into one integer, bit S = f(S).
The 38-site construction and the unbounded claims are proved in the notes.
"""

from functools import cache
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

# Both positions put sites 0..6 on exactly the same cells.
HEX = """
BBBBBBBRB2BBB  BBBBBBBBB2BRB
BBBBBBBRBRBBB  BBBBBBBBRBRBB
RRRRRRBRBRBRR  RRRRRRBRBRBRR
RRRRRRBRBRBRR  RRRRRBRBRBRRR
RRRRRRBRBRBRR  RRRRBRBRBRRRR
RRRRBB01BRBRR  RRRBRB01BBRRR
RRRBRRRBRBRRR  RRRBRBRRRBRRR
RRBRBBBBRBRRR  RRBRBBBBRBRRR
RRB3RRR4BRRRR  RRB3RRR4BRRRR
RRBBBRBRBRRRR  RBRBRBBBRRRRR
RBBR6BRBBBBBB  RBRB6RBBBBBBB
BBRBRRBBBBBBB  BBRRBRBBBBBBB
BRB5BBBBBBBBB  BBB5BRBBBBBBB
"""

LEFT = ((0, 1), (2, 3, 4), [(5, 1), (5, 3), (6, 0), (6, 2), (6, 4),
                            (7, 1), (7, 2), (7, 3), (7, 4)])
RIGHT = ((0, 1), (7, 3, 5), [(2, 1), (2, 7), (2, 3), (4, 1), (4, 7),
                             (4, 3), (6, 0), (6, 7), (6, 5)])


def hex_game(board):
    cells = {(i, j): c for i, row in enumerate(board) for j, c in enumerate(row)}
    assert len(board) == 13 and all(len(row) == 13 for row in board)
    red, blue = ({x for x, c in cells.items() if c == mark} for mark in "RB")
    sites = {int(c): x for x, c in cells.items() if c.isdigit()}
    assert len(red) == len(blue) == 81 and set(sites) == set(range(7))

    def connected(stones, axis):
        seen = {x for x in stones if x[axis] == 0}
        stack = list(seen)
        while stack:
            i, j = stack.pop()
            for u, v in [(1, 0), (0, 1), (-1, 0), (0, -1), (-1, 1), (1, -1)]:
                x = i + u, j + v
                if x in stones and x not in seen:
                    seen.add(x)
                    stack.append(x)
        return any(x[axis] == 12 for x in seen)

    assert not connected(red, 0) and not connected(blue, 1)
    f = 0
    for s in range(128):
        r = red | {x for i, x in sites.items() if (s >> i) & 1}
        wins = connected(r, 0)
        assert wins != connected(cells.keys() - r, 1)
        f |= int(wins) << s
    return f, sites


@cache
def masks(n):
    layers = [sum(1 << s for s in range(1 << n) if s.bit_count() == k)
              for k in range(n + 1)]
    on = [sum(1 << s for s in range(1 << n) if (s >> i) & 1) for i in range(n)]
    return layers, on


def graph_game(n, graph):
    """Set-valued flood fill, all coalitions at once."""
    source, sink, edges = graph
    _, on = masks(n)
    seen = [x if i in source else 0 for i, x in enumerate(on)]
    for _ in range(n):
        old = seen.copy()
        for i, j in edges:
            seen[i] |= on[i] & seen[j]
            seen[j] |= on[j] & seen[i]
        if seen == old:
            break
    f = 0
    for i in sink:
        f |= seen[i]
    return f


def profile(n, f):
    layers, on = masks(n)
    return tuple(tuple((f & v & k).bit_count() for k in layers) for v in on)


def openings(n, f, blue=False):
    """All forcing first sites for the starting color, or empty on a loss."""
    full = (1 << n) - 1

    @cache
    def red_wins(r, b, blue_turn):
        if (f >> r) & 1:
            return True
        if not ((f >> (full ^ b)) & 1):
            return False
        free = (1 << i for i in range(n) if not (((r | b) >> i) & 1))
        if blue_turn:
            return all(red_wins(r, b | v, False) for v in free)
        return any(red_wins(r | v, b, True) for v in free)

    if blue:
        return [i for i in range(n) if not red_wins(0, 1 << i, False)]
    return [i for i in range(n) if red_wins(1 << i, 0, True)]


def games_from_sets(n, terms):
    """Upward closure of space-separated strings of single-digit sites."""
    layers, on = masks(n)
    f = 0
    for term in terms.split():
        ok = sum(layers)
        for i in term:
            ok &= on[int(i)]
        f |= ok
    return f


def recover_shortest(n, f):
    """Uses only first nonzero layer and pair co-occurrences on that layer."""
    layers, on = masks(n)
    k = next(k for k, layer in enumerate(layers) if layer & f)
    assert k >= 2
    same_path = {(i, j) for i, j in combinations(range(n), 2)
                 if f & layers[k] & on[i] & on[j]}
    paths = ["".join(map(str, s)) for s in combinations(range(n), k)
             if all(e in same_path for e in combinations(s, 2))]
    return games_from_sets(n, " ".join(paths))


def test_examples():
    (f, sites), (g, other) = map(hex_game, zip(*(s.split() for s in HEX.strip().splitlines())))
    assert sites == other
    assert f == games_from_sets(7, "036 136 245 246 0345 1345")
    assert g == games_from_sets(7, "046 146 235 236 0345 1345")
    assert profile(7, f) == profile(7, g)
    assert openings(7, f) == [4] and openings(7, g) == [3]
    # Fixing the highest site to Red selects the upper half of the table.
    assert 3 in openings(6, f >> 64, blue=True)
    assert 4 in openings(6, g >> 64, blue=True)
    for h in [f, g]:
        shortest = recover_shortest(7, h)
        assert shortest & ~h == 0
        residual = h ^ shortest
        assert [x[4] for x in profile(7, residual)] == [1, 1, 0, 2, 2, 2, 0]
        assert h == shortest | games_from_sets(7, "0345 1345")
    layers, on = masks(7)
    for i in range(6):
        for k in layers:
            assert (f & on[6] & k).bit_count() >= (f & on[i] & k).bit_count()
        assert (f & on[6]).bit_count() > (f & on[i]).bit_count()
    for s in range(128):
        i, j, y, a, b, c, d = ((s >> v) & 1 for v in range(7))
        diff = ((f >> s) & 1) - ((g >> s) & 1)
        assert diff == (a - b) * ((i or j) * d - y * (c or d))
    probe = on[3] & ~on[6]
    assert (f & probe).bit_count() - (g & probe).bit_count() == -4  # /32
    print("Hex: same empty cells, all 128 fillings each, winners [4] vs [3], gap -4/32.")

    left, right = graph_game(8, LEFT), graph_game(8, RIGHT)
    assert left == games_from_sets(8, "135 026 046 127 137 147")
    assert right == games_from_sets(8, "123 134 056 127 147 067")
    assert profile(8, left) == profile(8, right)
    assert openings(8, left) == [] and openings(8, right) == [1]
    for h in [left, right]:
        assert recover_shortest(8, h) == h
    for s in range(256):
        a, b, c, d, e, f, g, h = ((s >> v) & 1 for v in range(8))
        diff = ((left >> s) & 1) - ((right >> s) & 1)
        assert diff == (a * g - b * d) * ((c or e) - (f or h))
    assert (left ^ right).bit_count() == 36
    print("Networks: all 256 fillings each, winners [] vs [1], disagreement 36/256.")


def networks(n, blue):
    """Normal forms after the reductions in proofs.md, including inert vertices."""
    for a in range(2, n // 2 + 1):
        for b in range(a, n - a + 1):
            source, sink, other = range(a), range(a, a + b), range(a + b, n)
            variable = list(product(other, range(a + b))) + list(combinations(other, 2))
            if blue:
                variable += list(product(source, sink))
                cross = [[]]
            else:
                cross = [[(i, a + i) for i in range(k)] for k in range(a + 1)]
            for bits in product((0, 1), repeat=len(variable)):
                extra = [e for e, on in zip(variable, bits) if on]
                for matching in cross:
                    yield source, sink, matching + extra


def classify(n, blue):
    seen = set()
    profiles = {}
    count = 0
    for graph in networks(n, blue):
        count += 1
        f = graph_game(n, graph)
        if f in seen or not f:
            continue
        seen.add(f)
        rows = profile(n, f)
        key = tuple(sorted(rows))
        wins = openings(n, f, blue)
        # An adversary may assign a common row to any label of that type.
        forced = set(rows) - {rows[i] for i in range(n) if i not in wins}
        if key in profiles:
            winner, previous = profiles[key]
            assert winner == bool(wins)
            forced &= previous
        profiles[key] = bool(wins), forced
    ambiguity = any(w and not choices for w, choices in profiles.values())
    assert ambiguity == (n == 7 and not blue)
    return count, len(profiles)


def test_minimality():
    expected = {True: [(16, 5), (320, 23), (11008, 140)],
                False: [(3, 2), (51, 11), (1639, 71), (104903, 660)]}
    for blue, entries in expected.items():
        for n, counts in enumerate(entries, 4):
            assert classify(n, blue) == counts
            print("Blue" if blue else "Red", "starts", n, *counts)


def switch(n, a, b):
    """On shared interior sites and new x=n,y=n+1. Full table in four blocks."""
    stride = 1 << n
    return (a << stride) | (b << (2 * stride)) | (((1 << stride) - 1) << (3 * stride))


def tied_below_half(n, f, g):
    """All-Red treatment counts determine mixed treatments by inclusion-exclusion."""
    layers, on = masks(n)
    for j in range(n // 2):
        for fixed in combinations(on, j):
            mask = sum(layers)
            for m in fixed:
                mask &= m
            for k in layers:
                assert (k & mask & f).bit_count() == (k & mask & g).bit_count()


def test_depth():
    for n in (5, 6):
        layers, _ = masks(n)

        def pay(terms):
            return sum(layers[4:]) | games_from_sets(n, terms)

        if n == 5:
            a, b = pay("012 034 123"), pay("013 023 124")
            common = pay("014 024")
            u, v = pay("012 013 023 024 124 134"), pay("012 013 023 014 124 234")
        else:
            a, b = pay("024 134 125 035"), pay("124 034 025 135")
            common = pay("012 023 014")
            u, v = b | common | pay("235"), a | common | pay("235")
        f, g = a | common, b | common
        for _ in range(3):
            assert (f & ~g, g & ~f) == (a & ~b, b & ~a)
            assert not openings(n, a) and not openings(n, b)
            assert not openings(n, f) and openings(n, g) == [0 if n <= 6 else n - 2]
            one, two = openings(n, u), openings(n, v)
            assert len(one) == len(two) == 1 and one != two
            tied_below_half(n, f, g)
            tied_below_half(n, u, v)
            print("Selection", n, "winner differs, disjoint openings", one, two)
            if n < 9:
                u, v = switch(n, f, g), switch(n, g, f)
                f, g = switch(n, f, b), switch(n, g, a)
                a, b = switch(n, a, b), switch(n, b, a)
                n += 2


if __name__ == "__main__":
    test_examples()
    test_minimality()
    test_depth()
