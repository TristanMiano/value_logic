"""Estimate opening quality without giving the students the board."""

import numpy as np

from teach import (ALL, BITS, COUNT, DOWN, LAYER, N, ON, SITES, UP,
                   inferred_layer, openings)

COLUMNS = np.arange(N)
SPINS = 2 * ((np.arange(COUNT)[:, None] >> COLUMNS) & 1) - 1
LENGTHS = np.array([i.bit_count() for i in range(COUNT)])


def hit(score, wins, permitted=ALL):
    """Expected chance of a forcing opening under uniform ties."""
    assert wins & permitted
    allowed = ((permitted >> COLUMNS) & 1).astype(bool)
    top = (score == score[allowed].max()) & allowed
    return float(((wins >> COLUMNS[top]) & 1).mean())


def lift(rows, idx, lower, upper):
    """Reuse a terminal proof for the other role's maximizing site at that state."""
    claims = {}
    for path, won in set(zip(rows.actions[idx].tolist(), rows.win[idx].tolist())):
        digits = []
        while path:
            path, k = divmod(path, 20)
            digits.append(k)
        r = b = 0
        while digits:
            k = digits.pop()
            red = int(k >= 10)
            bit = BITS[k - (10 if red else 1)]
            record = claims.setdefault((r, b), [0, 0, 0, 0])
            record[red] |= bit
            if not digits:
                assert red == won
                record[red + 2] = 1
            if red:
                r |= bit
            else:
                b |= bit
    for (r, b), (blue_choice, red_choice, blue_final, red_final) in claims.items():
        if red_final and blue_choice:
            lower |= UP[r | blue_choice]
        if blue_final and red_choice:
            upper &= ~DOWN[ALL ^ (b | red_choice)]
    return lower, upper


def shape(v):
    """Per-site shape of its relations with the other sites."""
    x = v[~np.eye(N, dtype=bool)].reshape(N, N - 1)
    return [x.min(1), x.max(1), x.mean(1), x.std(1)]


def features(rec, idx):
    """A deliberately lossy summary of completed colors and winners."""
    x, z = SPINS[rec.color[idx]], 2 * rec.win[idx] - 1
    m = len(z)
    score = z @ x / m
    bias = x.mean(0)
    corr = x.T @ x / m
    joint = (x.T * z) @ x / m
    xx = np.column_stack([
        np.repeat(z.mean(), N), score, score.max() - score, score.mean() - score,
        bias, np.abs(bias), score - bias * z.mean(), *shape(corr), *shape(joint),
        corr @ score - score, joint @ score - z.mean() * score,
    ])
    return score, xx


def fingerprint(f):
    """A necessary invariant of equality up to relabeling, which can collide."""
    layers = [sum(1 << x for x in np.flatnonzero(LENGTHS == d).tolist()) for d in SITES]
    return tuple(sorted(tuple((f & row & k).bit_count() for k in layers) for row in ON))


def observe(board, rec, stream):
    f = board.f
    wins = openings(f)
    assert wins and wins != ALL
    summary = {
        "claims": rec.length.mean(),
        "support": len(np.unique(rec.color)) / COUNT,
        "chance": wins.bit_count() / N,
        "exact": hit(np.array([(f & x).bit_count() for x in ON]), wins),
    }
    for m in (16, 128, COUNT):
        idx = stream[:m] if m != COUNT else slice(None)
        prefix = str(m) if m != COUNT else "all"
        low, high = inferred_layer(rec, idx, False)
        stops = inferred_layer(rec, idx, True)
        lifted = lift(rec, idx, *stops)
        for stage, (lower, upper) in zip(("pad", "stop", "lift"), [(low, high), stops, lifted]):
            assert not lower & ~f and not (f & LAYER & ~upper)
            known = 1 - (upper ^ lower).bit_count() / LAYER.bit_count()
            assert not openings(lower) & ~wins
            summary[f"{prefix}_{stage}_cert"] = int(bool(openings(lower)))
            summary[f"{prefix}_{stage}_known"] = known
        score, xx = features(rec, idx)
        summary[f"{prefix}_direct"] = hit(score, wins)
        if m == 16:
            inputs = xx
            allowed = openings(lifted[0]) or openings(lifted[1])
            assert not openings(lifted[0]) & ~wins and not wins & ~openings(lifted[1])
            summary["16_guard"] = hit(score, wins, allowed)
        if m == COUNT:
            assert (low, high) == stops
    return summary, inputs, allowed, wins
