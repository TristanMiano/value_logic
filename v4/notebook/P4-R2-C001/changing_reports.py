"""Finite witnesses for W2 on what changes of observable let later judges say."""

from fractions import Fraction as F
from itertools import combinations, product
from math import exp, log1p


def components(worlds, links):
    groups = [{h} for h in worlds]
    for left, right in links:
        first = next(s for s in groups if left in s)
        second = next(s for s in groups if right in s)
        if first != second:
            groups.remove(second)
            first.update(second)
    return groups


def constant(event, groups):
    return all(all(h in event for h in group) or event.isdisjoint(group) for group in groups)


def periodic_check():
    # Entries give the number of one reports per three equiprobable tickets.
    worlds = range(3)
    pairs = list(combinations(worlds, 2))
    channels = list(product(range(4), repeat=3))
    events = [set(h for h in worlds if mask >> h & 1) for mask in range(8)]
    cases = 0
    for first, second in product(channels, repeat=2):
        shared = components(worlds, [(a, b) for a, b in pairs
                                    if any(min(ch[a], ch[b]) + min(3-ch[a], 3-ch[b]) > 0
                                           for ch in (first, second))])
        indistinguishable = components(worlds, [(a, b) for a, b in pairs
                                                if (first[a], second[a]) == (first[b], second[b])])
        for event in events:
            def mistakes(ch):
                pos = sum(ch[h] for h in event)
                neg = sum(ch[h] for h in worlds if h not in event)
                return min(pos, neg) + min(3*len(event)-pos, 3*(len(worlds)-len(event))-neg)

            assert constant(event, shared) == (mistakes(first) + mistakes(second) == 0)
            # The two empirical frequencies identify the row of probabilities in the limit.
            positive = {(first[h], second[h]) for h in event}
            negative = {(first[h], second[h]) for h in worlds if h not in event}
            assert constant(event, indistinguishable) == positive.isdisjoint(negative)
            cases += 1
    print("Periodic channels: 4096 ordered pairs, checked event comparisons", cases)


def alternating_observables():
    worlds = list(product(range(2), repeat=3))
    # Each instrument reads the fixture label exactly and a different bit noisily.
    def law(h, instrument):
        return {(h[0], signal): F(9 if signal == h[instrument] else 1, 10)
                for signal in range(2)}

    jointly_possible = []
    same_laws = []
    for h, other in combinations(worlds, 2):
        rows = [(law(h, j), law(other, j)) for j in (1, 2)]
        if any(a.keys() & b.keys() for a, b in rows):
            jointly_possible.append((h, other))
        if all(a == b for a, b in rows):
            same_laws.append((h, other))
    fresh = components(worlds, jointly_possible)
    archived = components(worlds, same_laws)
    assert len(fresh) == 2 and len(archived) == 8
    print("Alternating instruments, decidable events with fresh reports / archive:",
          2**len(fresh), 2**len(archived))


def matched_jobs():
    # Same marginal readings on fresh specimens under both physical mechanisms.
    laws = {}
    for mechanism in ("same", "opposite"):
        rows = {}
        for bit, e1, e2 in product(range(2), repeat=3):
            second = bit if mechanism == "same" else 1-bit
            observation = (bit ^ e1, second ^ e2)
            weight = F(1, 2) * F(1 if e1 else 9, 10) * F(1 if e2 else 9, 10)
            rows[observation] = rows.get(observation, 0) + weight
        assert sum(rows.values()) == 1
        assert all(sum(p for bits, p in rows.items() if bits[j]) == F(1, 2) for j in (0, 1))
        laws[mechanism] = sum(p for (a, b), p in rows.items() if a == b)
    p1, p0 = laws.values()
    assert (p1, p0) == (F(41, 50), F(9, 50))
    posterior_after_match = p1 / (p1+p0)
    next_match = posterior_after_match*p1 + (1-posterior_after_match)*p0
    gain = (next_match-F(1, 2))**2/2
    assert gain == F(8192, 390625)
    fee = F(1, 40)
    print("Paired readings: laws", p1, p0, "next match forecast", next_match)
    print("One future offer, gross value", gain, "one user / two users after fee",
          float(gain-fee), float(2*gain-fee))


def growing_frontier():
    start, end = 100, 10000
    shared = exp(sum(log1p(-1/(t+1)**2) for t in range(start, end+1)))
    separate = exp(sum(t*log1p(-1/(t+1)**2) for t in range(start, end+1)))
    assert abs(shared - start*(end+2)/((start+1)*(end+1))) < 1e-12
    print("Every judge right throughout dates 100 to 10000, shared / separate error:",
          round(shared, 8), round(separate, 8))


def four_state():
    # The scheduler broadcasts the proposed sign and position in the current block.
    # Within a block only the persistent decision and an all-matched flag are needed.
    error = {0: 1.0, 1: 1.0}  # track the worst initial decision separately in either world
    observations = 0
    for block in range(1, 10001):
        length = block.bit_length()
        target = block % 2
        observations += length
        for truth in (0, 1):
            if target == truth:
                error[truth] *= 1-.75**length
            else:
                error[truth] += (1-error[truth])*.25**length
        if block in (10, 100, 1000, 10000):
            worst = max(error.values())
            print("Four states, blocks / readings / worst current error / any future bound",
                  block, observations, round(worst, 9), round(worst+1/block, 9))
    assert max(error.values()) < .0001


if __name__ == "__main__":
    periodic_check()
    alternating_observables()
    matched_jobs()
    growing_frontier()
    four_state()
