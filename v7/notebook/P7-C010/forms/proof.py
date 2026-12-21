"""Exact certificates from two physical boards and the frozen archive moments."""
from fractions import Fraction as F
from functools import cache
import json
from pathlib import Path


def offer(grid, left, right):
    assert len(grid) == 13 and all(len(row) == 13 for row in grid)
    cells = "".join(grid)
    assert cells.count("R") == cells.count("B") == 80
    spots = [cells.index(str(i)) for i in range(9)]
    old = {x for x, c in enumerate(cells) if c == "R"}

    def wins(mask):
        red = old | {x for i, x in enumerate(spots) if mask & (1 << i)}
        seen = {x for x in red if x < 13}
        stack = list(seen)
        while stack:
            x = stack.pop()
            r, c = divmod(x, 13)
            for a, b in [(r+1, c), (r-1, c), (r, c+1), (r, c-1), (r+1, c-1), (r-1, c+1)]:
                j = 13*a+b
                if 0 <= a < 13 and 0 <= b < 13 and j in red and j not in seen:
                    stack.append(j)
                    seen.add(j)
        return any(x >= 12*13 for x in seen)

    f = [wins(s) for s in range(512)]
    assert not f[0] and f[-1]
    levels = [-4, -3, -2, -1, 1, 2, 3, 4]
    counts = [0]*9
    for s in range(512):
        sign = ((s >> left) & 1)-((s >> right) & 1)
        dist = min((s ^ other).bit_count() for other in range(512) if f[other] != f[s])
        counts[levels.index(min(4, dist)*(1 if f[s] else -1))] += sign
        if f[s] and s.bit_count() == 5:
            counts[-1] += sign

    @cache
    def play(red, remaining):
        if not remaining:
            return F(1 if f[red] else -1)
        if len(remaining) % 2:
            return max(play(red | site, remaining-{site}) for site in remaining)
        return sum(play(red, remaining-{site}) for site in remaining)/len(remaining)

    moves = frozenset(1 << i for i in range(9))
    delta = play(1 << left, moves-{1 << left})-play(1 << right, moves-{1 << right})
    return counts, delta


def inertia(matrix, gram, level):
    # Congruence via symmetric elimination. Nonzero pivots on every call.
    # For G positive definite, this counts generalized eigenvalues above level.
    a = [[x-level*g for x, g in zip(xs, gs)] for xs, gs in zip(matrix, gram)]
    count = 0
    while a:
        pivot = a[0][0]
        assert pivot != 0
        count += pivot > 0
        a = [[x-row[0]*y/pivot for x, y in zip(row[1:], a[0][1:])] for row in a[1:]]
    return count


def bound(record, contrast, weight, sign, multiplier, fraction, lower, upper, promised):
    """Bounds on ordered eigenvalues in millionths, checked using integers and fractions."""
    n = len(contrast)
    gram = [r[:n] for r in record["gram"][:n]]
    assert inertia(gram, gram, F(0)) == n
    cross, size = record["cross"], record["norms"]
    weights = [weight]+[(1-weight)/14]*14
    scale = record["y_scale"]
    delta = [F(x*record["x_scale"], 256) for x in contrast]
    rows = range(n)
    matrix = [[sum(F(cross[i][k]*cross[j][k], size[k])*w
                   for k, w in enumerate(weights)) for j in rows] for i in rows]

    def edge(i, j):
        linear = (delta[i]*cross[j][0]+delta[j]*cross[i][0])/(2*scale)
        quad = delta[i]*delta[j]*size[0]/(4*weight*scale**2)
        return matrix[i][j]-sign*multiplier*linear+multiplier**2*quad

    tilted = [[edge(i, j) for j in rows] for i in rows]
    assert len(upper) == len(lower)
    for j, (lo, hi) in enumerate(zip(lower, upper)):
        assert inertia(matrix, gram, F(lo, 10**6)) > j
        assert inertia(tilted, gram, F(hi, 10**6)) <= j
    margin = (fraction*sum(lower)-sum(upper))/(10**6*multiplier)
    assert margin > promised
    print(f"d={n} m={len(lower)} weight={weight} coverage={fraction} "
          f"sign={sign} certified margin > {promised} ({float(margin):.7f})")


def own_gain(record):
    # Bound this client's share of attainable gain at each original demand.
    # The alternative-market upper bounds assume optimal readers everywhere.
    def ceiling(n, weight, limits):
        gram = [r[:n] for r in record["gram"][:n]]
        cross, size = record["cross"], record["norms"]
        weights = [weight]+[(1-weight)/14]*14
        matrix = [[sum(F(cross[i][k]*cross[j][k], size[k])*w
                       for k, w in enumerate(weights)) for j in range(n)] for i in range(n)]
        for j, limit in enumerate(limits):
            assert inertia(matrix, gram, F(limit, 10**6)) <= j
        return F(sum(limits), 10**6)

    equal, middle, heavy = F(1, 15), F(3, 10), F(4, 5)
    mid = ceiling(7, middle, [463622])
    low = F(99, 100)*F(436423, 10**6)
    high = F(99, 100)*F(733734, 10**6)
    maximum = ((1-equal)*mid-(1-middle)*low)/(middle-equal)
    minimum = ((1-middle)*high-(1-heavy)*mid)/(heavy-middle)
    assert maximum < F(56, 100) and minimum > F(83, 100)
    print("Own gain, one signal, equal upper and priority lower", float(maximum), float(minimum))
    for n, h, limits, threshold in [
        (7, F(99, 100)*F(436423+136995, 10**6), [444671, 113289], 70),
        (8, F(999, 1000)*F(436755+155204, 10**6), [445638, 133249], 76)]:
        bound = (h-(1-equal)*ceiling(n, F(0), limits))/equal
        assert bound > F(threshold, 100)
        print("Own gain, two signals, lower bound", n, float(bound))


def exception(record, a, b):
    # An explicit pair of extended grades. Perturb only the first reader.
    r = [[25, 4, -51, -169, -22, 32, 13, -419],
         [171, 210, 161, 135, 36, 18, -12, 99]]
    gram = record["gram"]
    cross, size = list(zip(*record["cross"])), record["norms"]
    scale = record["y_scale"]

    def dot(u, v):
        return sum(x*y for x, y in zip(u, v))

    g, h = ([dot(row, v) for row in gram] for v in r)
    xx, xy, yy = dot(r[0], g), dot(r[0], h), dot(r[1], h)
    assert xx*yy > xy*xy

    def projected(u, v):
        i, j = (dot(row, u) for row in r)
        k, l = (dot(row, v) for row in r)
        return F(i*k*yy+j*l*xx-(i*l+j*k)*xy, xx*yy-xy*xy)

    def alpha(values):
        return [F(x*record["x_scale"], 256) for x in values[:7]+values[8:]]

    matrix = [[sum(F(row[i]*row[j], 15*d) for row, d in zip(cross, size))
               for j in range(8)] for i in range(8)]
    for j, hi in enumerate([436756, 155205]):
        assert inertia(matrix, gram, F(hi, 10**6)) <= j
    u = alpha(a)
    gain = sum(projected(v, v)/d for v, d in zip(cross, size))/15
    gain -= F(3, 4)**2*size[0]*projected(u, u)/(15*scale**2)

    def bid(v):
        return projected(v, cross[0])/scale + F(3, 4)*size[0]*projected(v, u)/scale**2

    assert gain > F(995, 1000)*F(436756+155205, 10**6)
    assert bid(u) > F(12, 1000) and bid(alpha(b)) < F(-39, 1000)
    print("Expanded exception", float(gain), float(bid(u)), float(bid(alpha(b))))


def main():
    if not __debug__:
        raise RuntimeError("Run without -O")
    record = json.loads(Path(__file__).with_name("witness.json").read_text())
    a, va = offer(record["positions"][0], 1, 4)
    b, vb = offer(record["positions"][1], 3, 8)
    print("A", a, va)
    print("B", b, vb)
    assert a == [0, 0, -8, 16, 0, -8, 0, 0, -5] and va == F(-1, 16)
    assert b == [0, 0, 2, -4, 0, 2, 0, 0, -1] and vb == F(-1, 48)
    # A and B differ by -4 on every margin feature. Omit the redundant eighth bin.
    equal = F(1, 15)
    near = F(99, 100)
    bound(record, a[:7], equal, -1, F(2, 3), near, [436423], [424366], F(11, 1000))
    bound(record, a[:7], equal, +1, F(1, 4), near, [436423, 136995], [444090, 119406],
          F(16, 1000))
    bound(record, a[:7], F(4, 5), +1, F(2, 3), near, [733734], [707953], F(27, 1000))
    # A final-event indicator supplies an additional factual distinction.
    for z, t, hi, gap in [(a, F(1, 20), [435934, 154847], 11),
                          (b, F(1, 8), [438003, 148663], 37)]:
        bound(record, z[:7]+z[8:], equal, -1, t, F(999, 1000),
              [436755, 155204], hi, F(gap, 1000))
    own_gain(record)
    exception(record, a, b)


if __name__ == "__main__":
    main()
