"""Exact solo stopping boundary and the price of genuinely voluntary public discovery."""

from math import ceil, log, log10, sqrt

import numpy as np

from funding_a_test import TestMarket
from lifetime_certificate import markets
from private_receipts import laws


def solo_certificate():
    baseline, _, _, market = markets()
    rows = list(market)
    vmax = max(abs(b) for _, _, _, terms in rows for _, b, _ in terms)
    # The two (light and dark) entries for each board both carry m*v^2.
    prices = []
    for g0, g1, g2, terms in rows:
        absolute = sum(w / abs(b) for _, b, w in terms) / 2
        scale = vmax * absolute / 2
        prices.append((g0 + scale - baseline, g1, g2-scale))
    A, B, D = max(prices, key=lambda x:x[0])
    assert B == 0 and A > 0 and D < 0
    for a,b,d in prices:
        u,v,w = A-a,B-b,D-d
        assert u-v+w >= 0 and u+v+w >= 0
        if w > 0 and abs(v) < 2*w:
            assert 4*w*u >= v*v
    print("exact maximal individual net by z: A+D*z^2, all informative geometries",
          len(prices), float(A), float(D))
    print("squared stopping threshold", -A/D, "maximum mean sign buying threshold", sqrt(-A/D))


def best_committee(law, total):
    if len(law.knots) == 1:
        return ceil(total / law.mean), 0.
    positive = min(1., float(law.tail(np.nextafter(0., 1.))[0]))
    assert 0 < positive < 1
    start = max(1, ceil(total / law.maximum))
    end = start + 16
    best_log, best_size = -np.inf, None
    while True:
        sizes = np.arange(start,end+1)
        chance = law.tail(total / sizes)[0]
        with np.errstate(divide='ignore'):
            scores = sizes * np.log(chance.clip(0,1))
        i = np.argmax(scores)
        if scores[i] > best_log:
            best_log, best_size = scores[i], int(sizes[i])
        # Every larger committee must also draw all members from positive-value types.
        if (end+1)*log(positive) <= best_log:
            break
        start, end = end + 1, 2*end
    return best_size, -best_log/log(10)


def main():
    solo_certificate()
    m = TestMarket()
    c0, _ = laws(market=m)
    fee = .05*c0
    print("fixed success fee",fee,"entries are committee size / log10 expected invitations rounds")
    for z in (0., .5, .8, .95, .99, .999):
        cost, regimes = laws(z, m)
        print(f"mean sign {z:.3f}, project cost {cost:.7f}",
              [(n, round(wait,3)) for n, wait in (best_committee(law,cost+fee) for law in regimes)])


if __name__ == "__main__":
    main()
