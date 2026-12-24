"""Check the finite design and the lower-bound witnesses. P7-C013, Codex (GPT-6)."""
from itertools import combinations, permutations, product

DESIGN = """
01234 01423 02314 03142 04231 04312 10342 12043 12304 13402
14032 14203 20143 20431 21430 23041 23104 24301 30214 30421
31024 31240 32410 34102 40123 41320 42013 42130 43021 43210
"""
FULL = frozenset("01234")
ARCHIVE = set(DESIGN.split())
UNIVERSE = {"".join(p) for p in permutations(FULL)}
PATHS = ["12340", "43012"]  # s, x, y, w, z


def prefixes(order):
    return [frozenset(order[:k]) for k in range(1, len(order) + 1)]


def covered(orders):
    return {edge for o in orders for edge in combinations(prefixes(o)[:-1], 2)}


def adjacent():
    """True means the lower-priority B wins outright."""
    edges = [(s, u) for s, u in covered(UNIVERSE) if len(s) == 2 and len(u) == 3]
    assert len(edges) == 30
    for s, u in edges:
        for order in UNIVERSE:
            p = prefixes(order)
            a = next(i for i, v in enumerate(p) if u <= v)
            b = next(i for i, v in enumerate(p) if s <= v)
            c = next(i for i, v in enumerate(p) if s <= v and v - u)
            if s in p and u in p:
                assert b < a < c
            else:
                assert (b < a) == (c < a)


def bridges():
    assert len(ARCHIVE) == 30 and ARCHIVE <= UNIVERSE
    missed = covered(UNIVERSE) - covered(ARCHIVE)
    for s, x, y, w, z in PATHS:
        missed.remove((frozenset(s), FULL - {z}))
        assert {s+x+y+z+w, x+y+s+z+w, s+y+w+z+x, y+w+s+z+x,
                x+s+w+y+z, y+s+x+w+z, y+x+w+s+z} <= ARCHIVE
    assert not missed


def local_check():
    """First game's priorities relative to h on the seven sets inside s,x,y."""
    # Code each set by its highest priority capable action. 0 none,
    # 1 some below h only, 2 h, 3 some above h. The codes are monotone.
    sets = sorted(set(prefix for p in permutations("sxy") for prefix in prefixes(p)),
                  key=lambda t: (len(t), sorted(t)))
    for values in product(range(4), repeat=7):
        r = dict(zip(sets, values))
        if r[frozenset("s")] != 2 or any(r[a] > r[b] for a in sets for b in sets if a < b):
            continue

        def permits(word, want_h):
            # If all prefixes here are empty, allow either later verdict.
            code = next((r[p] for p in prefixes(word) if r[p]), 0)
            return code == 0 or (code == 2) == want_h

        assert not (permits("xys", True) and permits("y", True)
                    and permits("xs", False) and permits("ys", False)
                    and permits("yx", False))


if __name__ == "__main__":
    adjacent()
    bridges()
    local_check()
    print("30 adjacent witnesses, two missing chains and both priority arguments checked.")
