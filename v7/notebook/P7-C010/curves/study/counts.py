"""Post hoc check on which further facts the same exact records can supply."""

import json

from stress import SCRATCH
from teach import ALL, BITS, MASKS, ON, ONES, SITES, demonstrate, openings

UP = [sum(1 << j for j in MASKS if not i & ~j) for i in MASKS]
DOWN = [sum(1 << j for j in MASKS if not j & ~i) for i in MASKS]


def constraints(rec, use_priority):
    """Build lower and upper bounds on the count of wins in a subcube.
    Only actions and winners are read. Histories reaching the same state
    may have different orders, so divide by that state's multiplicity.
    """
    states = {}
    for path, won in zip(rec.actions.tolist(), rec.win.tolist()):
        seq = []
        while path:
            path, k = divmod(path, 20)
            seq.append(k)
        r = b = 0
        while True:
            row = states.setdefault((r, b), [0, 0, set()])
            row[0] += won
            row[1] += 1
            if not seq:
                break
            k = seq.pop()
            action = k - (10 if k >= 10 else 1)
            row[2].add(action)
            if k >= 10:
                r |= BITS[action]
            else:
                b |= BITS[action]

    def wins(key):
        r, b = key
        n = (UP[r] & DOWN[ALL ^ b]).bit_count()
        num, den, _ = states[key]
        count, rem = divmod(num * n, den)
        assert rem == 0
        return count

    bounds = []
    for (r, b), (_, _, moves) in states.items():
        p = UP[r] & DOWN[ALL ^ b]
        n = wins((r, b))
        bounds.append((p, n, n))
        if not moves:
            continue
        values = set()
        for i in moves:
            child = p & ON[i]
            if (r | BITS[i], b) in states:
                t = wins((r | BITS[i], b))
            else:
                t = n - wins((r, b | BITS[i]))
            values.add(t)
            bounds.append((child, t, t))
            bounds.append((p ^ child, n - t, n - t))
        assert len(values) == 1
        if use_priority:
            maximum = values.pop()
            for j in SITES:
                if (r | b) & BITS[j] or j in moves:
                    continue
                child = p & ON[j]
                # Outside both extremes of the observed maximizing set,
                # equality would have changed one role's choice.
                upper = maximum - int(j < min(moves) or j > max(moves))
                bounds.append((child, 0, upper))
                bounds.append((p ^ child, n - upper, child.bit_count()))
    return bounds


def close(bounds):
    low, high = 0, ONES
    while True:
        old = low, high
        for p, minimum, maximum in bounds:
            left = (low & p).bit_count()
            right = (high & p).bit_count()
            assert left <= maximum and right >= minimum
            unknown = p & high & ~low
            if left == maximum:
                while unknown:
                    k = unknown & -unknown
                    high &= ~DOWN[k.bit_length() - 1]
                    unknown ^= k
            elif right == minimum:
                while unknown:
                    k = unknown & -unknown
                    low |= UP[k.bit_length() - 1]
                    unknown ^= k
        assert not low & ~high
        if old == (low, high):
            return low, high


if __name__ == "__main__":
    boards = json.loads((SCRATCH / "stress" / "boards.json").read_bytes())
    rows = json.loads((SCRATCH / "stress" / "rows.json").read_bytes())
    assert len(boards) == len(rows) == 384
    for priority in (False, True):
        complete = certified = 0
        for row, board in zip(rows, boards):
            f = board["f"]
            rec = demonstrate(f, True)
            low, high = close(constraints(rec, priority))
            assert not low & ~f and not f & ~high
            complete += (low == high)
            certified += bool(openings(low))
            assert not row["menu"] or openings(low)
        print("Priority inequalities", priority, "fully recovered", complete,
              "certified openings", certified)

    # A remaining ambiguity. The comparator is monotone, with no claim
    # that every alternative payoff table can be realized in physical Hex.
    f = boards[77]["f"]
    g = f ^ sum(1 << s for s in [452, 454, 464, 466, 484, 486, 496, 498])
    assert all(not (g >> s) & 1 or not UP[s] & ~g for s in MASKS)
    x, y = demonstrate(f, True), demonstrate(g, True)
    assert (x.actions == y.actions).all() and (x.win == y.win).all()
    assert openings(f) == BITS[4] and openings(g) == BITS[6]
    print("Same fair-turn records, monotone alternative with unique win 6 in place of 4.")

    # Trace the five-site construction to an observed game.
    f = json.loads((SCRATCH / "study" / "boards6.json").read_bytes())[41]["f"]
    reduced = lambda a, b, c, d, e: (b and d) or (c and (a or b) and (d or e))
    g = 0
    for s in MASKS:
        x = [(s >> i) & 1 for i in SITES]
        extra = x[2] * x[5] * x[6]
        assert ((f >> s) & 1) == (extra or reduced(x[0], x[1], x[3], x[4], x[8]))
        g |= (extra or reduced(x[0], x[1], x[8], x[4], x[3])) << s
    x, y = demonstrate(f, True), demonstrate(g, True)
    assert (x.actions == y.actions).all() and (x.win == y.win).all()
    assert openings(f) == BITS[3] and openings(g) == BITS[8]
    print("The sampled ancestor of the five-site construction checks out.")
