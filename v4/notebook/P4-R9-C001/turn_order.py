"""Fair rotations, one-slot live edits, and memory of a founder's chosen order."""

from collections import deque
from itertools import permutations

import numpy as np


def matched_swaps(order):
    """Every ordering reachable by disjoint adjacent swaps in a single block."""
    if len(order) < 2:
        yield order
        return
    for tail in matched_swaps(order[1:]):
        yield order[:1] + tail
    for tail in matched_swaps(order[2:]):
        yield (order[1], order[0]) + tail


def adjacent(order, i):
    return order[:i] + (order[i+1],order[i]) + order[i+2:]


def reach(n):
    home = tuple(range(n))
    distance = {home:0}
    queue = deque([home])
    while queue:
        a=queue.popleft()
        for b in matched_swaps(a):
            assert max(abs(a.index(i)-b.index(i)) for i in a) <= 1
            if b not in distance:
                distance[b] = 1 + distance[a]
                queue.append(b)
    assert set(distance) == set(permutations(home))
    return len(distance), max(distance.values()), distance[home[::-1]]


def founders_order(n):
    states = list(permutations(range(n)))
    ids = {p:i for i,p in enumerate(states)}
    adjacent_ids = np.array([[ids[adjacent(p,i)] for i in range(n-1)] for p in states])
    assert all(np.array_equal(adjacent_ids[adjacent_ids[:,i],i],np.arange(len(states)))
               for i in range(n-1))
    prob = np.zeros(len(states))
    prob[0] = 1.
    follow = np.array([p[(p.index(0)+1)%n] == 1 for p in states])
    for t in range(201):
        if t in (0,1,5,10,25,50,100,200):
            print(t, "first two remain adjacent in order / whole schedule distance from uniform",
                  round(float(prob[follow].sum()),6),
                  round(float(abs(prob-1/len(states)).sum()/2),6))
        prob = .5*prob + .5*prob[adjacent_ids].mean(axis=1)
    assert abs(prob.sum()-1) < 1e-12


def swap_cost(start, target, early, late):
    """Moving a consecutive pair in the old order incurs one late and one early gap."""
    destination = {person:i for i,person in enumerate(target)}
    return sum(late[first]+early[second] for i,first in enumerate(start)
               for second in start[i+1:] if destination[first] > destination[second])


if __name__ == "__main__":
    for n in range(2,8):
        print("people, reachable orders, most blocks, reverse",n,*reach(n))
    founders_order(6)
    order = tuple(range(6))
    target = order[::-1]
    early, late = [2]*6, [2]*6   # hundredths of one common unit
    rotations = [target[i:]+target[:i] for i in range(6)]
    costs = [swap_cost(order,t,early,late) for t in rotations]
    print("hundredths for reversal, date anchored / best free phase",costs[0],min(costs))
    assert (costs[0],min(costs)) == (60,24)
