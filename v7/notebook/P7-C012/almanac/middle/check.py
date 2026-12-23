"""Exact two-wage affine check, P7-C012 / Codex (GPT-6), 22 Dec 2026.

No imports from the learner. Enumerate every first clearing table and
one common reload action after a blank. Each used work bid can be clipped
at either end or legal. Relaxing those region constraints gives a valid
lower bound. A legal attaining profile certifies each reported optimum.
"""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product

WAGES = Q(1, 5), Q(9, 5)
CLEAR, RELOAD = Q(36, 1000), Q(4, 1000)
KEEP = ((0, 0, 0, 0), 0)
COVERED = ((0, 0, 1, 0), 1)
NEEDED = ((0, 0, 0, 1), 0)


def jobs(pattern, reload, lam):
    """Return administrative cost and work targets grouped by active input."""
    edits = Q(0)
    cells = defaultdict(list)
    for i, flag in product(range(2), repeat=2):
        w = Q(2 if flag else 3, 10)
        wage = WAGES[i]
        erase = pattern[2*i+flag]
        edits += w*erase*(CLEAR + reload*RELOAD)
        first = 2 if erase else i
        second = i if reload else first
        cells[first, flag].append((w, flag*wage))
        if lam:
            cells[first, 1].append((w*lam, wage))
        cells[second, 1].append((w/5, wage))
    return edits, cells


def summary(targets, boundary):
    # Outside the range each target v incurs (v-boundary)^2 and the
    # remaining loss is (raw-boundary)^2. Otherwise fit the weighted mean.
    mass = sum(w for w, _ in targets)
    center = boundary if boundary else sum(w*v for w, v in targets)/mass
    residual = sum(w*(v-center)**2 for w, v in targets)
    return mass, center, residual


def least_squares(work):
    """Project onto one shared slope and one intercept per active register."""
    pairs = []
    for h in range(3):
        if (h, 0) in work and (h, 1) in work:
            a, x, _ = work[h, 0]
            b, y, _ = work[h, 1]
            pairs.append((a*b/(a+b), y-x))
    g = sum(w*v for w, v in pairs)/sum(w for w, v in pairs) if pairs else Q(0)
    error = sum((w*(g-v)**2 for w, v in pairs), Q(0))
    return error, g


def certify(pattern, reload, lam):
    edits, cells = jobs(pattern, reload, lam)
    table = [[summary(targets, b) for b in (0, -2, 2)] for targets in cells.values()]
    best = None
    for index, choice in enumerate(product(*table)):
        unavoidable = edits + sum(term[2] for term in choice)/8
        if index and unavoidable > best:
            continue
        extra, g = least_squares(dict(zip(cells, choice)))
        loss = unavoidable + extra/8
        if index:
            assert loss >= best
        else:
            # First tuple has no clipping. Rebuild the work bids and
            # re-price the individual jobs, without aggregated residuals.
            best, slope = loss, g
            used = defaultdict(list)
            for (h, s), outcomes in cells.items():
                used[h].extend((w, v-s*g) for w, v in outcomes)
            a = {h: sum(w*v for w, v in jobs)/sum(w for w, v in jobs)
                 for h, jobs in used.items()}
            assert all(-2 <= a[h]+s*g <= 2 for h, s in cells)
            recomputed = sum(w*(a[h]+s*g-v)**2 for (h, s), outcomes in cells.items()
                             for w, v in outcomes)
            assert edits + recomputed/8 == best
    return best, slope


def certified_minima(lam):
    solved = {(pattern, reload): certify(pattern, reload, lam)
              for pattern in product(range(2), repeat=4) for reload in (0, 1)}
    low = min(value for value, _ in solved.values())
    winners = {key for key, (value, _) in solved.items() if value == low}
    # Independently check the three closed forms and the crossover tests.
    x = lam
    p = 6*(5*x+3)/(125*(5*x+6))
    r = 3*(50*x*x+38*x+3)/(250*(10*x*x+14*x+3))
    n = 3*(575*x*x+520*x+96)/(1250*(5*x+2)*(5*x+6))
    assert (r, n, p) == tuple(solved[case][0] for case in (COVERED, NEEDED, KEEP))
    assert r-n == 3*(250*x**4+750*x**3+505*x*x-12*x-54)/(
        625*(5*x+2)*(5*x+6)*(10*x*x+14*x+3))
    assert n-p == 3*(75*x*x+20*x-24)/(1250*(5*x+2)*(5*x+6))
    if low == r:
        preferred, label = {COVERED, ((1, 0, 0, 0), 1)}, "covered"
    elif low == n:
        preferred, label = {NEEDED, ((0, 1, 0, 0), 0)}, "needed"
    else:
        preferred, label = {KEEP, (KEEP[0], 1)}, "neither"
    assert winners == preferred
    if x == Q(7, 20):
        assert solved[NEEDED] == (Q(223, 7750), Q(59, 75))
    print(f"{float(x):.6f} {float(r):.8f} {float(n):.8f} {float(p):.8f} {label}")


if __name__ == "__main__":
    print("weight   covered    needed     neither    clear on")
    for weight in ("0", ".2", ".279503", ".279504", ".35", ".447853", ".447854", ".5", "1"):
        certified_minima(Q(weight))
