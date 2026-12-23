"""P7-C012, Codex (GPT-6). Exact arithmetic, no training or random data.

Two computations: a sorted-interval optimizer for covered-only clearing and
exhaustive independent fits using every first-shift action table.
"""

from fractions import Fraction as F
from itertools import product
from typing import NamedTuple

W = F(1, 5)
ZERO = F(0)


class Port(NamedTuple):
    wages: tuple
    counts: tuple
    clear: F
    reload: F
    q: F = F(3, 5)

    def law(self):
        assert all(0 <= r <= 2 for r in self.wages)
        assert list(self.wages) == sorted(set(self.wages))
        assert len(self.wages) == len(self.counts) and min(self.counts) > 0
        return [(r, F(n, sum(self.counts))) for r, n in zip(self.wages, self.counts)]


class Fit(NamedTuple):
    loss: F
    covered: int
    needed: int
    restore: bool
    slope: F
    blank: F


def solve(port, side, restore):
    """Profile a covered-only branch. Sorted intervals, O(n²) arithmetic operations."""
    a = (1 - port.q + W + side) / (1 + W + side)
    t = side if restore else side + W
    b = t / (1 + t)
    fee = port.clear + restore * port.reload
    prefix = [(ZERO, ZERO, ZERO)]
    for r, p in port.law():
        m, x, y = prefix[-1]
        prefix.append((m + p, x + p * r, y + p * r**2))
    n = len(port.wages)
    total, mean, square = prefix[-1]
    best = None
    for i in range(n + 1):
        for j in range(i, n + 1):
            e, h, v = (u - l for l, u in zip(prefix[i], prefix[j]))
            mask = (1 << j) - (1 << i)
            if a >= t:  # The kept wages form the interval.
                e, h, v = total - e, mean - h, square - v
                mask ^= (1 << n) - 1
            mass = a * (1 - e) + b * e
            g = (a * (mean - h) + b * h) / mass if mass else mean
            mu = h / e if e else g
            u = b * (mu - g)
            kept = a * (square - v - 2 * g * (mean - h) + g**2 * (1 - e))
            erased = t * (v - h * mu) + b * e * (mu - g)**2
            loss = port.q * ((kept + erased) / 8 + fee * e)
            if best is None or loss < best.loss:
                best = Fit(loss, mask, 0, restore, g, u)
    return best


def raw(port, side, covered, needed, restore):
    """Expand all encounters and fit the common slope after centering per record."""
    blank = len(port.wages)
    cleared = ZERO
    jobs = [[] for _ in range(blank + 1)]
    for i, (r, p) in enumerate(port.law()):
        for s, weight, mask in ((0, port.q, covered), (1, 1 - port.q, needed)):
            erase = bool(mask & (1 << i))
            m = p * weight
            cleared += m * erase
            first = blank if erase else i
            jobs[first].append((m, s, s * r))
            jobs[first].append((side * m, 1, r))
            jobs[i if restore else first].append((W * m, 1, r))

    # Ordinary weighted least squares with a separate intercept per record.
    ss, sy = ZERO, ZERO
    means = []
    for rows in jobs:
        weight = sum(w for w, _, _ in rows)
        sbar = sum(w * s for w, s, _ in rows) / weight if weight else ZERO
        ybar = sum(w * y for w, _, y in rows) / weight if weight else ZERO
        means.append((sbar, ybar))
        for w, s, y in rows:
            ss += w * (s - sbar)**2
            sy += w * (s - sbar) * (y - ybar)
    g = sy / ss if ss else port.wages[0]
    loss = cleared * (port.clear + restore * port.reload)
    for rows, (sbar, ybar) in zip(jobs, means):
        intercept = ybar - g * sbar
        assert -2 <= intercept <= 2 and -2 <= intercept + g <= 2
        loss += sum(w * (intercept + g * s - y)**2 / 8 for w, s, y in rows)
    return Fit(loss, covered, needed, restore, g, intercept)


def breakdown(port, side, fit):
    cases = [(r, p) for i, (r, p) in enumerate(port.law()) if fit.covered & (1 << i)]
    if not cases:
        return ZERO, ZERO, ZERO
    mass = sum(p for _, p in cases)
    mean = sum(r * p for r, p in cases) / mass
    info = W * sum(p * (r - mean)**2 for r, p in cases) / (8 * mass)
    gap = W * (mean - fit.blank - fit.slope)**2 / 8
    assert gap == W * (mean - fit.slope)**2 / (8 * (1 + side)**2)
    return info, gap, mass


def verify(port, side, full=True):
    fitted = [solve(port, side, r) for r in (False, True)]
    masks = range(1 << len(port.wages))
    trials = []
    for x, y, r in product(masks, masks if full else [0], (False, True)):
        if not x and not y and not r:
            continue  # No blank, so the two restore choices coincide.
        trials.append(raw(port, side, x, y, r))
    base = raw(port, side, 0, 0, False).loss
    for f in fitted:
        assert f.loss == min([base] + [
            h.loss for h in trials if not h.needed and h.restore == f.restore
        ])
    restricted = min(fitted)
    trials.sort()
    best, runner = trials[:2]
    # A minimizer can be chosen with <=5 runs from K, C, N in wage order.
    def short(t):
        if t.covered & t.needed:
            return False
        labels = [((t.covered >> i) & 1) + 2 * ((t.needed >> i) & 1)
                  for i in range(len(port.wages))]
        return 1 + sum(x != y for x, y in zip(labels, labels[1:])) <= 5

    assert min(t.loss for t in trials if short(t)) == best.loss
    mandatory = fitted[1]
    info, gap, mass = breakdown(port, side, mandatory)
    def fmt(v):
        return f"{float(v):.8f}"

    print("side", str(side), "mandatory mask", mandatory.covered, "mass", mass,
          "gain", fmt(base - mandatory.loss), "raw info", fmt(info), "implementation", fmt(gap),
          "optional mask", restricted.covered, "best", (best.covered, best.needed, best.restore),
          "loss", fmt(best.loss), "margin", fmt(runner.loss - best.loss))
    return mandatory, restricted, best, runner.loss - best.loss


def run():
    pilot = Port(tuple(map(F, (".01", ".8", "1.5", "1.99"))), (4, 6, 3, 3), F(".036"), F(".004"))
    for value, x, y, reload in [
        ("0", 12, 0, True), (".06", 9, 0, True), (".2", 8, 0, True),
        (".4", 0, 8, False), (".8", 0, 8, False), ("1.2", 0, 0, True),
    ]:
        mandatory, restricted, best, margin = verify(pilot, F(value))
        assert (best.covered, best.needed, best.restore) == (x, y, reload)
        assert margin > F(".00008")
        if x:
            assert mandatory == restricted == best
            assert margin > F(".0002")
    cheap = Port(tuple(map(F, (".2", ".3", "1.8"))), (3, 5, 9), F(".0058"), F(".0002"))
    for value, x in [("0", 3), (".15", 7), (".30", 3)]:
        mandatory, restricted, best, _ = verify(cheap, F(value))
        assert mandatory == restricted == best and best.covered == x
    middle = Port(tuple(map(F, (".2", ".5", "1.5", "1.8"))), (8, 1, 3, 1), F(".0038"), F(".0002"))
    mandatory, restricted, best, _ = verify(middle, F(3))
    assert mandatory == restricted and mandatory.covered == 4
    assert best.loss < restricted.loss
    twins = Port((F(".2"), F("1.8")), (1, 1), F(".0058"), F(".0002"), F(8, 15))
    for value, masks, components in [
        (".15", {3}, (F(".016"), 0)),
        (".4", {1, 2}, (0, F(".016"))),
    ]:
        side = F(value)
        fit, restricted, best, _ = verify(twins, side)
        assert fit.loss == restricted.loss == best.loss
        trials = [raw(twins, side, x, y, r) for x, y, r in product(
            range(4), range(4), (False, True))]
        winners = [t for t in trials if t.loss == fit.loss]
        assert {(t.covered, t.needed, t.restore) for t in winners} == {
            (x, 0, True) for x in masks}
        for t in winners:
            assert t.blank + t.slope == 1
            assert breakdown(twins, side, t)[:2] == components
    print("Both binary workplaces bid 1 on a later blank. Their .016 gains swap components.")
    six = Port(tuple(map(F, (".02", ".55", ".65", "1.35", "1.7", "1.98"))),
               (1, 2, 9, 9, 8, 8), F(".0001"), F(".00001"))
    _, _, best, _ = verify(six, F(5))
    assert (best.covered, best.needed, best.restore) == (2, 4, False)
    print("All interval results matched exhaustive fits.")


if __name__ == "__main__":
    run()
