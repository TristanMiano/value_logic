"""Exploratory near-optimal teachers. Read stress_note.md before interpreting."""

from collections import defaultdict
from dataclasses import asdict
from functools import cache
import json
from random import Random

from run import SCRATCH, interval, np, receipt
from decide import lift
from teach import (ALL, BITS, COUNT, DOWN, LAYER, N, ON, ONES, SITES, UP,
                   demonstrate, draw, inferred_layer, openings)

RATE = .01
START = 81172000
GROUPS = 384


def best_responses(f):
    """Both roles' exact best responses, evaluated in floating point."""
    @cache
    def value(state, possible):
        wins = f & possible
        if not wins or wins == possible:
            return (1., 1.) if wins else (0., 0.)
        free = [i for i in SITES if state & BITS[i]]
        scores = [(wins & ON[i]).bit_count() for i in free]
        top = max(scores)
        ir, ib = scores.index(top), len(free) - 1 - scores[::-1].index(top)
        red = [value(state ^ BITS[i], possible & ON[i]) for i in free]
        blue = [value(state ^ BITS[i], possible & ~ON[i]) for i in free]
        lapse_red = (1 - RATE) * red[ir][0] + RATE * sum(x[0] for x in red) / len(free)
        lapse_blue = (1 - RATE) * blue[ib][1] + RATE * sum(x[1] for x in blue) / len(free)
        return ((lapse_red + min(x[0] for x in blue)) / 2,
                (lapse_blue + max(x[1] for x in red)) / 2)

    low, high = value(ALL, ONES)
    value.cache_clear()
    v = f.bit_count() / COUNT
    assert low <= v + 1e-12 and high >= v - 1e-12
    return v - low, high - v


def classify(f, wins, low, high, exact):
    wrong = bool((low & ~f) | (f & LAYER & ~high))
    claims = openings(low)
    if exact:
        assert not wrong and not claims & ~wins
    clash = bool(low & ~high)
    bad = (claims & ~wins).bit_count() / claims.bit_count() if claims else 0
    return {
        "cert": int(bool(claims)), "false": int(wrong),
        "conflict": int(clash), "unsound": int(bad > 0),
        "wrong_pick": bad, "consistent_cert": int(bool(claims) and not clash),
        "consistent_bad": bad * (not clash),
    }


def replay(f, rng, m, history, facts, rate):
    """At each state retain actual choices, immediate victories and true outcome bounds."""
    for _ in range(m):
        r = b = 0
        possible = ONES
        while True:
            free = [i for i in SITES if not ((r | b) & BITS[i])]
            counts = [(possible & f & ON[i]).bit_count() for i in free]
            top = max(counts)
            red = rng.getrandbits(1)
            use_lapse, substitute = rng.random() < rate, rng.choice(free)
            ix = counts.index(top) if red else len(free) - 1 - counts[::-1].index(top)
            k = BITS[substitute if use_lapse else free[ix]]
            log = history[(r, b)]
            log[red].append(k)
            if red:
                r |= k
                possible &= ON[k.bit_length() - 1]
                if (f >> r) & 1:
                    log[3] = True
                    facts[0] |= UP[r]
                    break
            else:
                b |= k
                possible &= ~ON[k.bit_length() - 1]
                if not ((f >> (ALL ^ b)) & 1):
                    log[2] = True
                    facts[1] &= ~DOWN[ALL ^ b]
                    break


def infer(history, facts, strict):
    def choices(seq):
        if not strict:
            return set(seq)
        return {seq[0]} if len(seq) >= 3 and seq[0] == seq[1] == seq[2] else set()
    low, high = facts
    for (r, b), (blue, red, blue_ends, red_ends) in history.items():
        if red_ends:
            for k in choices(blue):
                low |= UP[r | k]
        if blue_ends:
            for k in choices(red):
                high &= ~DOWN[ALL ^ (b | k)]
    return low, high


def full_menu(f, rec):
    """All winning moves tied at reached immediate Red wins. No off-path states."""
    low = 0
    for path, won in set(zip(rec.actions.tolist(), rec.win.tolist())):
        if not won:
            continue
        path //= 20
        r = b = 0
        while path:
            path, k = divmod(path, 20)
            if k >= 10:
                r |= BITS[k-10]
            else:
                b |= BITS[k-1]
        for x in BITS:
            if not ((r | b) & x) and ((f >> (r | x)) & 1):
                low |= UP[r | x]
    return low


def study(seed):
    board = draw(seed, 6, False)[0][0]
    f = board.f
    wins = openings(f)
    rec = demonstrate(f, True)
    all_idx = slice(None)
    stop = inferred_layer(rec, all_idx, True)
    inferred, _ = lift(rec, all_idx, *stop)
    menu = full_menu(f, rec)
    assert not inferred & ~menu and not menu & ~f
    red, blue = best_responses(f)
    row = {"menu": int(bool(openings(menu))), "support": int(bool(openings(inferred))),
           "red_loss": red, "blue_loss": blue}
    for rate in (0, RATE):
        history = defaultdict(lambda: [[], [], False, False])
        facts = [0, LAYER]
        rng = Random(seed + 1099333)
        for total, more in ((16, 16), (128, 112)):
            replay(f, rng, more, history, facts, rate)
            modes = (("exact", infer(history, facts, False)),) if not rate else (
                ("stop", facts), ("any", infer(history, facts, False)),
                ("three", infer(history, facts, True)))
            for mode, (low, high) in modes:
                stats = classify(f, wins, low, high, mode in ("exact", "stop"))
                row.update({f"{mode}_{total}_{k}": v for k, v in stats.items()})
    return row, asdict(board)


def main():
    out = SCRATCH / "stress"
    out.mkdir(parents=True, exist_ok=True)
    rows, boards = zip(*(study(START + j) for j in range(GROUPS)))
    stats = {k: np.array([row[k] for row in rows]) for k in sorted(rows[0])}
    stats["menu_gain"] = stats["menu"] - stats["support"]
    stats["extra_false"] = stats["any_128_false"] - stats["any_16_false"]
    result = {k: interval(v) for k, v in stats.items()}
    result["hashes"] = {name: receipt(out, name, values)
                        for name, values in (("rows", rows), ("boards", boards))}
    (out / "stress.json").write_bytes((json.dumps(result, indent=2) + "\n").encode())
    print(out / "stress.json")


if __name__ == "__main__":
    main()
