"""Portable authority to replace one's own reviewer on the same archived case."""
from collections import Counter
from functools import cache
from heapq import heappop, heappush
from itertools import product
from math import comb

import numpy as np

from bird_challenges import sample


def signature(graph, votes, seat, exceptions):
    """All ballots any permissible future verifier could ask for."""
    distances = {seat:0}
    visible = {seat}
    queue = [(0,seat)]
    while queue:
        spent, here = heappop(queue)
        if spent != distances[here]:
            continue
        for nxt in graph[here]:
            visible.add(nxt)
            needed = spent + int(votes[here] == votes[nxt])
            if needed <= exceptions and needed < distances.get(nxt,exceptions+1):
                distances[nxt] = needed
                heappush(queue,(needed,nxt))
    return tuple((i,votes[i]) for i in sorted(visible))


def check_by_refinement(graph, k):
    """Independent behavioral trace equivalence on every file, state and allowance."""
    n = len(graph)
    files = list(product((0,1),repeat=n))
    states = [(bits,i,b) for bits in files for i in range(n) for b in range(k+1)]
    colors = {(bits,i,b): (i,b,bits[i]) for bits,i,b in states}
    while True:
        index = {}
        refined = {}
        for bits,i,b in states:
            responses = []
            for j in graph[i]:
                same = bits[j] == bits[i]
                for waive in (False,True):
                    transfer = not same or (b>0 and waive)
                    nxt = (bits,j,b-int(same)) if transfer else (bits,i,b)
                    responses.append((bits[j],colors[nxt]))
            key = (colors[bits,i,b],tuple(responses))
            refined[bits,i,b] = index.setdefault(key,len(index))
        if len(index) == len(set(colors.values())):
            break
        colors = refined
    compressed, recovered = {}, {}
    for state in states:
        bits,i,b = state
        receipt = (i,b,signature(graph,bits,i,b))
        assert compressed.setdefault(receipt,refined[state]) == refined[state]
        assert recovered.setdefault(refined[state],receipt) == receipt


def ring_count(n,k):
    return 2*sum(comb(n-1,j) for j in range(min(n-1,k+1)+1))


def terminal(votes,k):
    for next_pos in range(1,len(votes)):
        if votes[next_pos] == votes[next_pos-1]:
            if k == 0:
                return int(votes[next_pos]), next_pos+1
            k -= 1
    return int(votes[-1]), len(votes)


@cache
def continuation(yes,no,last,k):
    """Probability of a 1 upon stopping and number of further distinct opinions."""
    if yes+no == 0:
        return float(last), 0.
    result = np.zeros(2)
    for answer,count in ((1,yes),(0,no)):
        if not count:
            continue
        if answer == last and k == 0:
            final, extra = answer, 0
        else:
            final, extra = continuation(yes-answer,no-(1-answer),answer,k-int(answer==last))
        result += count/(yes+no)*np.array([final,1+extra])
    return tuple(result)


def random_order(yes,n,k):
    result = np.zeros(2)
    for first,count in ((1,yes),(0,n-yes)):
        if count:
            final,extra = continuation(yes-first,n-yes-(1-first),first,k)
            result += count/n*np.array([final,1+extra])
    return result


def majority_probability(yes,n,m):
    return sum(comb(yes,j)*comb(n-yes,m-j) for j in range(m//2+1,m+1)
               if j <= yes and m-j <= n-yes)/comb(n,m)


def main():
    rng = np.random.default_rng(44561)
    for n in (3,4,5):
        for _ in range(8):
            g = [[j for j in range(n) if i!=j and rng.random()<.5] for i in range(n)]
            check_by_refinement(g,2)
    for n in range(1,12):
        g = [[(i+1)%n] for i in range(n)]
        for k in range(min(4,n)):
            codes = Counter(signature(g,bits,0,k) for bits in product((0,1),repeat=n))
            assert len(codes) == ring_count(n,k)
            assert all(freq == 2**(n-len(key)) for key,freq in codes.items())
    labels,truth = sample()
    n = labels.shape[1]
    print("ring classes and archive bits",
          [(k,ring_count(n,k),(ring_count(n,k)-1).bit_length()) for k in (0,1,2,n)])
    results = {}
    for fold in (0,1):
        train = np.arange(len(truth))%2 != fold
        freq = np.stack([(1+labels[train & (truth==t)].sum(axis=0))/(2+sum(train & (truth==t)))
                         for t in (0,1)])
        by_record = np.argsort(-(freq[1]+1-freq[0]),kind="stable")
        for votes,t in zip(labels[~train],truth[~train]):
            yes = int(votes.sum())
            for name,order in [("source",np.arange(n)),("verified order",by_record),("uniform",None)]:
                for k in (0,1,2):
                    a,m = random_order(yes,n,k) if order is None else terminal(votes[order],k)
                    results.setdefault((name,f"exceptions {k}"),[]).append((a if t else 1-a,m))
                for m in (1,3,5,n):
                    a = majority_probability(yes,n,m) if order is None else float(sum(votes[order[:m]])>m/2)
                    results.setdefault((name,f"majority {m}"),[]).append((a if t else 1-a,m))
    for label,data in results.items():
        print(*label,*np.mean(data,axis=0).round(6))
    for k in (0,1,2):
        # In a fair independent panel, adjacent equalities along the first n-1
        # transitions are independent fair bits, including conditioning on the first vote.
        expected = 1+sum(sum(comb(j,i) for i in range(min(j,k)+1))/2**j for j in range(n-1))
        upgrade = sum(comb(n-2,i) for i in range(k+1))/2**(n-2)
        print("fair file, exceptions, expected paid ballots, old archive already complete", k,expected,upgrade)


if __name__ == "__main__":
    main()
