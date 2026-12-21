"""Nine-cell Hex endgames and exact optimal demonstrations for the tie study."""

from dataclasses import dataclass
from functools import cache, lru_cache
from random import Random

import numpy as np

N = 9
COUNT = 1 << N
ALL = COUNT - 1
ONES = (1 << COUNT) - 1
SITES = range(N)
MASKS = range(COUNT)
BITS = [1 << i for i in SITES]
ON = [sum(1 << s for s in MASKS if s & k) for k in BITS]
LAYER = sum(1 << s for s in MASKS if s.bit_count() == 5)
UP = [sum(1 << t for t in MASKS if s & t == s and t.bit_count() == 5) for s in MASKS]
DOWN = [sum(1 << t for t in MASKS if s & t == t and t.bit_count() == 5) for s in MASKS]


def game(side, blank, red):
    """An integer packs the results of all 512 ways to fill nine blanks."""
    on = [0] * side**2
    for i, site in enumerate(blank):
        on[site] = ON[i]
    for site in red:
        on[site] = ONES
    seen = on[:side] + [0] * (side * (side - 1))
    while True:
        old = seen.copy()
        for v in range(side**2):
            if not on[v]:
                continue
            i, j = divmod(v, side)
            r = seen[v]
            if i:
                r |= seen[v - side]
                if j + 1 < side:
                    r |= seen[v - side + 1]
            if j:
                r |= seen[v - 1]
            if j + 1 < side:
                r |= seen[v + 1]
            if i + 1 < side:
                r |= seen[v + side]
                if j:
                    r |= seen[v + side - 1]
            seen[v] = r & on[v]
        if seen == old:
            break
    f = 0
    for r in seen[-side:]:
        f |= r
    return f


@lru_cache(maxsize=8192)
def openings(table):
    """Exact minimax on alternating play. Only the five-Red layer matters."""
    if table & ~LAYER:
        return openings(table & LAYER)
    if not table:
        return 0
    if table == LAYER:
        return ALL

    @cache
    def red_wins(free, remaining, blue_turn):
        if not remaining:
            return False
        if not free:
            return True
        todo = free
        while todo:
            k = todo & -todo
            todo ^= k
            on = ON[k.bit_length() - 1]
            if blue_turn:
                if not red_wins(free ^ k, remaining & ~on, False):
                    return False
            elif red_wins(free ^ k, remaining & on, True):
                return True
        return blue_turn

    wins = sum(k for k, on in zip(BITS, ON) if red_wins(ALL ^ k, table & on, True))
    red_wins.cache_clear()
    return wins


@dataclass
class Board:
    side: int
    blank: list
    red: list
    f: int


def eligible(f):
    if not f or f == ONES:
        return False
    if any((f >> k) & 1 or not ((f >> (ALL ^ k)) & 1) for k in BITS):
        return False
    return sum(2 * (f & on).bit_count() > f.bit_count() for on in ON) >= 7


def draw(seed, side, paired):
    """One independently drawn pair, or a single board without pair matching."""
    rng = Random(seed)
    blanks = attempts = 0
    while True:
        blank = rng.sample(range(side**2), N)
        blanks += 1
        rest = sorted(set(range(side**2)) - set(blank))
        by_count = {}
        for _ in range(320 if paired else 1):
            attempts += 1
            red = sorted(rng.sample(rest, len(rest) // 2))
            f = game(side, blank, red)
            if not eligible(f):
                continue
            current = Board(side, blank, red, f)
            if not paired:
                if openings(f) not in (0, ALL):
                    return [current], blanks, attempts
                continue
            bucket = by_count.setdefault(f.bit_count(), [])
            for old in bucket:
                g = old.f
                if f != g and openings(f) and openings(g) and not (openings(f) & openings(g)):
                    return [old, current], blanks, attempts
            bucket.append(current)


@dataclass
class Records:
    color: np.ndarray
    win: np.ndarray
    witness: np.ndarray
    length: np.ndarray
    actions: np.ndarray


def demonstrate(f, opposed):
    """Each row is one fair nine-bit toss string, low bit first. Pad after stopping."""
    out = Records(*(np.zeros(COUNT, dtype=np.int64) for _ in range(5)))

    def visit(r, b, possible, tosses, depth, actions):
        wins = possible & f
        free = [i for i in SITES if not (r | b) & BITS[i]]
        if not wins or wins == possible:
            # Unused tosses fill the remaining sites in increasing label order.
            idx = np.arange(tosses, COUNT, 1 << depth)
            color = np.full(len(idx), r, dtype=np.int64)
            for j, i in enumerate(free):
                color |= ((idx >> (depth + j)) & 1) << i
            out.color[idx] = color
            out.win[idx] = int(bool(wins))
            out.witness[idx] = r if wins else ALL ^ b
            out.length[idx] = depth
            out.actions[idx] = actions
            return
        score = [(wins & ON[i]).bit_count() for i in free]
        best = max(score)
        red = free[score.index(best)]
        blue = free[-1 - score[::-1].index(best)] if opposed else red
        visit(r | BITS[red], b, possible & ON[red], tosses | (1 << depth),
              depth + 1, 20 * actions + 10 + red)
        visit(r, b | BITS[blue], possible & ~ON[blue], tosses,
              depth + 1, 20 * actions + 1 + blue)

    visit(0, 0, ONES, 0, 0, 0)
    assert out.win.sum() == f.bit_count()
    assert np.all(out.length > 0)
    if not opposed:
        assert np.all(np.bincount(out.color, minlength=COUNT) == 1)
    return out


def inferred_layer(records, idx, use_witness):
    """Bounds on the 126 relevant outcomes from monotonicity alone."""
    lower, upper = 0, LAYER
    labels = records.witness if use_witness else records.color
    for s, red in zip(labels[idx], records.win[idx]):
        if red:
            lower |= UP[s]
        else:
            upper &= ~DOWN[s]
    assert lower & ~upper == 0
    return lower, upper


def accuracy_on_pair(a, b):
    """One-record Bayes success, in the two-candidate classroom."""
    result = {}
    for name, u, v, bins in [
        ("winner", a.win, b.win, 2),
        ("color", a.color, b.color, COUNT),
        ("both", a.color + COUNT * a.win, b.color + COUNT * b.win, 2 * COUNT),
    ]:
        diff = np.bincount(u, minlength=bins) - np.bincount(v, minlength=bins)
        result[name] = .5 + np.abs(diff).sum() / (4 * COUNT)
    # Equal unpadded records determine equal prefixes of the same length.
    same = (a.actions == b.actions) & (a.length == b.length) & (a.win == b.win)
    result["actions"] = 1 - .5 * same.mean()
    return result
