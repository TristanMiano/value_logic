"""Recover scores from the sets an opener can force. P7-C013, Codex (GPT-6)."""
from itertools import permutations
from math import comb
import numpy as np
from league import WIDTH, K

U = (1 << K) - 1
IMPORTANT = tuple(s for s in range(1, U) if s.bit_count() in (2, 3))
ORDERS = tuple(permutations(range(K)))
# Preferred to least preferred, around a pentagon and a star.
RING = tuple(tuple((start + i*stride) % K for i in range(K))
             for stride in (1, 2) for start in range(K))
ASC = tuple(reversed(range(K)))
DESC = tuple(range(K))


def chain(order):
    return tuple(sum(1 << i for i in order[:j]) for j in range(1, len(order)))


def reward(order):
    return tuple((len(order)-1 - order.index(i))/(len(order)-1) for i in range(len(order)))


def queries(scores):
    """Positive proper superlevel sets for each score table."""
    return tuple(sum(1 << i for i, x in enumerate(u) if x >= t)
                 for u in scores for t in sorted(set(u))[1:])


def weights(scores):
    """Linear evaluation coefficients, including the constant in the full-set slot."""
    W = np.zeros((WIDTH, len(scores)), np.float32)
    for j, u in enumerate(scores):
        prev = 0.
        for t in sorted(set(u)):
            s = sum(1 << i for i, v in enumerate(u) if v >= t)
            W[s, j] = t-prev
            prev = t
    return W


def read(bits, which=range(WIDTH)):
    return (bits[..., None] >> np.asarray(which, dtype=np.uint32) & 1).astype(np.float32)


def scores(bits, tasks):
    return read(bits) @ weights(tasks)


def mask(values):
    return np.uint32(sum(1 << s for s in set(values)))


# Each bit of a bit set is itself indexed by a set of terminal outcomes.
SUP = np.array([mask(y for y in range(WIDTH) if x & y == x) for x in range(WIDTH)])
SUB = np.array([mask(y for y in range(WIDTH) if x & y == y) for x in range(WIDTH)])
BIT = np.array([mask([i]) for i in range(WIDTH)])


def implications(bits, q):
    """Under the unrestricted game class, classify each query as known yes or no."""
    yes = np.full_like(bits, BIT[U])
    no = np.full_like(bits, BIT[0])
    valid = bits != 0
    for u in set(q):
        hit = (bits & BIT[u]) != 0
        yes |= SUP[u]*hit
        no |= SUB[u]*(~hit)
    yes[~valid] = 0
    no[~valid] = np.uint32(2**WIDTH - 1)
    assert not np.any(yes & no)
    assert not np.any((~bits) & yes)
    assert not np.any(bits & no)
    return yes, no


def risk(bits, q, tasks=IMPORTANT):
    """Fleet averages per binary task. Uniform among possible winners unless certified."""
    yes, no = implications(bits, q)
    y, top = read(bits, tasks).astype(float), read(yes, tasks).astype(float)
    possible = 1-read(no, tasks).astype(float)
    p = np.where(top.any(1, keepdims=True), top, possible)
    cnt = p.sum(1)
    exposure = (~top.any(1)) & (cnt >= 2)
    regret = y.max(1) - (y*p).sum(1)/np.maximum(1., cnt)
    premium = exposure * (1 - 1/np.maximum(1., cnt))
    assert (regret <= premium + 1e-6).all() and regret.min() >= -1e-6
    return np.array([exposure.mean(0), premium.mean(0), regret.mean(0)])


def select(bits, limit):
    """Greedy reduction in unresolved force answers at actual afterstates.

    Count every legal choice equally. Learn without seeing learner rewards.
    """
    legal = bits[bits != 0]
    types, counts = np.unique(legal, return_counts=True)
    yes, no = implications(types, [])
    names, loss = [], []
    for _ in range(limit):
        def objective(order):
            # For a strict schedule the force answers are 0...0,1...1.
            # Only the last no and the first yes can tighten implications.
            y, z = yes.copy(), no.copy()
            for s in chain(order):
                positive = (types & BIT[s]) != 0
                y |= SUP[s]*positive
                z |= SUB[s]*(~positive)
            return int(np.bitwise_count(~(y | z)) @ counts)
        best = min(ORDERS, key=objective)
        names.append(best)
        yes, no = implications(types, sum((chain(o) for o in names), ()))
        loss.append(float(np.bitwise_count(~(yes | no)) @ counts / (len(legal)*30)))
    return names, loss


def flip(archive, changed):
    return tuple(tuple(reversed(o)) if i in changed else o for i, o in enumerate(archive))


def covered(archive):
    return {s for order in archive for s in chain(order)}


def movesets(k):
    """Partition by symmetric chains, then extend each to a maximal chain."""
    parts = [[()]]
    for i in range(k):
        nxt = []
        for c in parts:
            nxt.append(c+[c[-1]+(i,)])
            if len(c)>1:
                nxt.append([p+(i,) for p in c[:-1]])
        parts = nxt
    return [c[0]+tuple(next(x for x in b if x not in a) for a,b in zip(c,c[1:]))
            +tuple(i for i in range(k) if i not in c[-1]) for c in parts]


def checks():
    for n in range(2, 13):
        a = movesets(n)
        assert len(a) == comb(n, n//2)
        assert covered(a) == set(range(1, (1 << n)-1))
    goal = set(range(1, U))
    valid = []
    for m in range(1 << len(RING)):
        a = flip(RING, {i for i in range(len(RING)) if m & (1 << i)})
        if covered(a) == goal:
            valid.append(m)
    assert valid == [0, 31, 992, 1023]
    for t in (0, 5):
        for m in range(32):
            a = flip(RING, {t+i for i in range(5) if m & (1 << i)})
            missed = goal-covered(a)
            blocked = any(missed <= set(chain(o)) for o in ORDERS)
            assert blocked == (m.bit_count() not in (2,3))
            assert missed <= set(IMPORTANT)
            stride = 1 if t == 0 else 2
            print_count = 2*sum(bool(m & (1 << j)) and not m & (1 << ((j+2*stride)%5))
                                for j in range(5))
            assert len(missed) == print_count
    # Allow arbitrary changes of goals and a single spare slot.
    a = list(RING)
    for t in (0, 5):
        # Sequence indices in the direction of the induced pair cycle.
        idx = lambda i: t + (3*i*(1+t//5)) % 5
        a.append(tuple(reversed(RING[idx(0)])))
        assert covered(a) == goal
        for step in (1, 3, 0, 2):
            a[idx(step)] = tuple(reversed(RING[idx(step+1)]))
            assert covered(a) == goal
        del a[idx(4)]
        assert covered(a) == goal
        # Slots may be relabeled by permutation. The other five are unaffected.
        if t == 0:
            a.insert(4, a.pop())
    assert set(a) == set(flip(RING, range(10)))
    print('2..12 outcomes, 1,024 sign assignments, single spare transitions OK')


if __name__ == '__main__':
    checks()
