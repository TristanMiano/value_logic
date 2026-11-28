"""Open succession, finite Boolean checks, and resource-limited precision."""
from fractions import Fraction as F
from itertools import product
from math import log, sqrt

import numpy as np

THETA = sqrt(2) - 1


def verify_logic():
    # Three recurring seasons, any subset of the four two-bit valuations.
    space = 15
    checks = 0
    for seasons in product(range(16), repeat=3):
        limit = seasons[0] | seasons[1] | seasons[2]
        if not limit:
            continue
        positives = [f for f in range(16)
                     if all(not (season & (space ^ f)) for season in seasons)]
        models = space
        for f in positives:
            models &= f
        assert models == limit
        decided = [f for f in range(16) if f in positives or (space ^ f) in positives]
        for f, g in product(decided, repeat=2):
            assert (f & g) in decided and (space ^ f) in decided
        checks += 16
    print("periodic schedule / Boolean event checks", checks)


def candidates(depth):
    j = np.concatenate([np.full(2**(i-1), i) for i in range(1, depth + 1)])
    q = np.concatenate([np.arange(1, 2**i, 2) / 2**i for i in range(1, depth + 1)])
    return j, q


def precision(depth=12):
    js, qs = candidates(depth)
    best = [(j, qs[js == j][np.argmin(abs(qs[js == j] - THETA))])
            for j in range(1, depth + 1)]
    print("funded complexity, unique optimum for an open interval of fees")
    for j, q in best:
        loss = 2 * (q - THETA)**2
        low, high = 0., float("inf")
        for k, r in best:
            if k > j:
                low = max(low, (loss - 2*(r-THETA)**2) / (k-j))
            if k < j:
                high = min(high, (2*(r-THETA)**2 - loss) / (j-k))
        if low < high:
            print(j, F(q), f"lambda=({low:.9g}, {high:.9g})", "buy at .4", q > .4)


def open_replay(depth=13):
    js, qs = candidates(depth)
    rng = np.random.default_rng(314159)
    # Positive summable initial stakes; data arrive in blocks of progressively
    # weaker instruments whose orientation depends on the previous batch.
    wealth = (1 - 2*js) * log(2)
    info, direction = 0., 1
    for epoch in range(1, 31):
        count = 2**(epoch-1)
        d = direction * .8 * (1 + count)**(-.2)
        true_p = .5 + d * (THETA - .5)
        s = rng.binomial(count, true_p)
        delta = d * (qs - THETA)
        wealth += s*np.log1p(delta/true_p) + (count-s)*np.log1p(-delta/(1-true_p))
        info += count*d*d
        direction = 1 if 2*s >= count else -1
        if epoch in (10, 20, 30):
            maxw = max(wealth)
            band = qs[wealth >= maxw - .005*info]
            print(f"epoch={epoch} I={info:.2f} leader={qs[wealth.argmax()]:.7f} "
                  f"band=[{min(band):.6f},{max(band):.6f}]")
    radius = sqrt(.005/2)
    print("limiting constant in information units", THETA-radius, THETA+radius)
    # Training uses the published sign. The replay selection depends only on
    # observations and known design, even though truth normalizes all scores.
    print("gain standard fee tolerance for theta>.63", (.12/.26-.4)**2/2)


if __name__ == "__main__":
    verify_logic()
    precision()
    open_replay()
