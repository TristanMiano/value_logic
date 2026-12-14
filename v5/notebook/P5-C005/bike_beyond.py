"""Exploration after scoring. Verify the conditional evening signal.
Exact fractions with empirical labels and prices. P5-C005, Codex (GPT-6).
"""
from fractions import Fraction as Q
import sys
from bike_proof import price, sacrificed, read, variance, days, avg


def residual(d, name, label, bins):
    h = size = base = Q(0)
    stats = []
    net = price(read(d, name))[1]
    for a in (0, 1):
        rows = [r for r in d if r.work == a]
        x, y = read(rows, name), read(rows, label)
        u = Q(len(rows), len(d))
        base += u*variance(y)
        for j in range(bins):
            loss, slope = sacrificed([x], y, [Q(1)], Q(j,bins), Q(j+1,bins), True)
            clip = lambda q: max(Q(0), min(Q(1), q*bins-j))
            mu = avg(y)
            cov = avg([clip(q)*(t-mu) for q, t in zip(x, y)])
            actual = avg(list(map(clip, x)))
            blind = avg([clip(q-slope*(t-mu)) for q, t in zip(x, y)])
            stats.append((u/bins, actual, blind, cov))
            h += u*loss
            size += u*slope**2/(4*bins)
    assert 0 < h < net
    gains = [max(0, h-tol)**2/(size*base) for tol in (net/10, Q(".00045"))]
    upper = []
    for tol in (net/10, Q(".00045")):
        r = max(0, 1-tol/h)
        total = Q(0)
        for mass, full, hide, cov in stats:
            b = r*full+(1-r)*hide
            if 0 < b < 1:
                total += mass*((r*cov)**2/(b*(1-b)))
            else:
                assert r*cov == 0
        upper.append(total/base)
    assert all(a <= b for a, b in zip(gains, upper))
    print(name, label, bins, "required for hiding, onset, guarantees vs residual",
          float(h), float(1-h/net), *map(float,gains), *map(float,upper), flush=True)
    if bins == 5:
        if name == "reg":
            assert h < net/10 and h > Q(".00045")
        else:
            assert h > net/10 and h < Q(".00045")
    else:
        assert h < net/10


if __name__ == "__main__":
    assert __debug__
    d = days(sys.argv[1] if len(sys.argv)>1 else None, 2012)
    for n in ("reg", "casual"):
        for y in ("peak", "level"):
            for k in (1,5):
                residual(d, n, y, k)
