"""P7-C009. Anonymous inquiry game, its task-dependent judges and school signals."""
from functools import lru_cache
from math import comb
import numpy as np
from scipy.stats import binom

CARDS = 128
TURNS = 5
OWNERS = ('K', 'E')
JUDGES = ('K1', 'E1', 'K2', 'split', 'finish')
SCHOOLS = ('none', 'K', 'E', 'C', 'P')
LAWS = {'high': (.87, .58), 'low': (.42, .13)}
FEES = np.array([0., 0., .005, .005, .005])
LABELS = 16
PORTS = 4


def success(r, cards=CARDS):
    """Conditional on a machine, success probabilities in K,E,C,P lessons."""
    return np.stack([(1+r)/cards, r/2, (1+r)/2, r], -1)


def optimum_rate(high, low, n=LABELS, k=PORTS):
    """Chance a highest-mean pupil with random ties chooses the single good port."""
    levels = np.arange(n+1)
    a = binom.pmf(levels, n, high)
    b = binom.pmf(levels, n, low)
    f = binom.cdf(levels-1, n, low)
    return sum(np.sum(a*comb(k-1,j)*b**j*f**(k-1-j)/(j+1)) for j in range(k))


def teachings(law, n=LABELS, k=PORTS):
    p, q = success(np.asarray(law))
    return np.r_[1/k, [optimum_rate(a, b, n, k) for a, b in zip(p, q)]]


def train(g, law, shape, schools=None, n=LABELS):
    """Generate anonymized classes. A pupil sees labels from just one curriculum."""
    good = g.integers(PORTS, size=shape)
    port = np.arange(PORTS)
    probs = success(np.where(good[..., None] == port, law[0], law[1]))
    if schools is not None:
        probs = probs[..., schools]
    totals = g.binomial(n, probs)
    jitter = g.random(totals.shape)
    chosen = np.argmax(totals+jitter, -2)
    # An anti-K pupil inferring reliability from failures makes identical choices.
    if schools is None:
        anti = np.argmin(n-totals[..., 0]-jitter[..., 0], -1)
        assert np.array_equal(chosen[..., 0], anti)
    uninformed = g.integers(PORTS, size=(*shape, 1))
    return np.concatenate([uninformed, chosen], -1) == good[..., None]


def pay_if_stop(n, cards=CARDS):
    return np.stack([1./n, 1.-n/cards], -1)


def children(n, split, r):
    """Include the erasure branch. Repeated sizes need not be grouped here."""
    if n == 1:
        return ((1., 1),)
    if not split:
        return ((1./n, 1), (1.-1./n, n-1))
    a = n//2
    return ((r*a/n, a), (r*(n-a)/n, n-a), (1-r, n))


@lru_cache(None)
def best(n, horizon, r, client=0, cards=CARDS):
    """First move and value under an optimal finite lookahead with known estimates."""
    if horizon == 0 or n == 1:
        return False, pay_if_stop(n, cards)[client]
    scores = [sum(q*best(j, horizon-1, r, client, cards)[1]
                  for q, j in children(n, s, r)) for s in (False, True)]
    take = scores[1] > scores[0]+1e-13
    return bool(take), scores[int(take)]


def move(rule, n, rem, estimated, cards=CARDS):
    if n == 1:
        return False
    if rule == 'split':
        return True
    if rule == 'finish':
        return rem > 1
    horizon = min(rem, 2 if rule == 'K2' else 1)
    return best(n, horizon, estimated, int(rule == 'E1'), cards)[0]


@lru_cache(None)
def tree(rule, r, estimated, turns=TURNS, cards=CARDS):
    """Forward enumeration under a fixed installed rule and a possibly mistaken forecast.

    The key records behavior on all reachable states, so interchangeable services
    can share a trial estimate. The returned mass is just before the final query.
    """
    mass, key = {cards: 1.}, []
    for rem in range(turns, 0, -1):
        if rem == 1:
            final = mass
        nxt = {}
        for n, p in sorted(mass.items()):
            action = move(rule, n, rem, estimated, cards)
            key.append((rem, n, action))
            for q, j in children(n, action, r):
                if q:
                    nxt[j] = nxt.get(j, 0.) + p*q
        mass = nxt
    value = sum(p*pay_if_stop(n, cards) for n, p in mass.items())
    assert abs(sum(mass.values())-1.) < 1e-12
    return tuple(key), value, tuple(sorted(final.items()))


@lru_cache(None)
def script_gains(law):
    # Dimensions are good or bad instrument, then K or E principal.
    return np.array([[tree('finish', r, r)[1][0], tree('split', r, r)[1][1]]
                     for r in law])


def offer(values, prices, n):
    """Owner uses realized win rates for the eligible list. Settle objective ties by price."""
    order = np.argsort(prices, kind='stable')
    # Integer costs at the units used here ensure exact tie resolution.
    score = np.rint(1e5*values).astype(np.int64)-np.rint(1e5*prices*n).astype(np.int64)
    return order[np.argmax(score[..., order], -1)]


def forward(g, rule, r, estimated, target, rival, erasures, cards=CARDS):
    """Literal deck play. The final uniform posterior guess may always pick the first."""
    deck = np.arange(cards)
    for t, u in enumerate(erasures):
        if deck.size == 1:
            break
        action = move(rule, len(deck), len(erasures)-t, estimated, cards)
        if action:
            if u >= r:
                continue
            a = len(deck)//2
            deck = deck[:a] if target < deck[a] else deck[a:]
        else:
            deck = deck[:1] if target == deck[0] else deck[1:]
    return int(target == deck[0]), int(rival not in deck)
