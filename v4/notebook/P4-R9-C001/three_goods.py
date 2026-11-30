"""Connected, equally priced triples with a common bounded visual decoder."""

from collections import defaultdict
from itertools import combinations

import numpy as np

from pattern_edits import components, path
from patterns import balanced, orbit, signature
from seeing_patterns import views


def classify(words, width, error_tenths=0):
    counts = np.stack([views(w, width) for w in words])
    if error_tenths:
        kernel = np.array([[error_tenths**((i^j).bit_count())*
                            (10-error_tenths)**(width-(i^j).bit_count())
                            for j in range(2**width)] for i in range(2**width)], dtype=np.int64)
        counts = counts @ kernel
    winners = counts == counts.max(axis=0)
    # Each of 1, 2, or 3 ties receives an equal share. Units are sixths of a pose.
    correct = (counts * winners * (6//winners.sum(axis=0))).sum(axis=2)
    least, total = correct.min(axis=0), correct.sum(axis=0)
    i = max(range(len(least)), key=lambda j: (least[j], total[j], -j))
    offsets = list(combinations(range(1,len(words[0])),width-1))[i]
    return int(least[i]), int(total[i]), (0,)+offsets, correct[:,i]


def catalog():
    groups = defaultdict(list)
    for word in balanced(12):
        groups[signature(word,3)].append(word)
    best = None
    triples = 0
    for group in groups.values():
        for component, graph in components(group,3):
            reps = {}
            for word in component:
                reps.setdefault(min(orbit(word)), word)
            for words in combinations(sorted(reps.values()),3):
                triples += 1
                least, total, offsets, correct = classify(words, 4)
                paths = [path(graph, a, b) for a, b in combinations(words,2)]
                longest = max(len(p)-1 for p in paths)
                rank = (-least, -total, longest, words)
                if best is None or rank < best[0]:
                    best = (rank, words, offsets, correct, paths)
    print("component/representative triples", triples)
    rank, words, offsets, correct, paths = best
    print("goods", words, "winning view", offsets, "class counts / 288", correct, "paths", paths)
    for width in (2,3,4,5,6):
        for error in (0,1,2):
            _, _, offsets, counts = classify(words, width, error)
            rates = counts / (288*(10**width if error else 1))
            print("width, error, best offsets and recognition per good",
                  width, error/10, offsets, rates.round(5).tolist())
    return words


if __name__ == "__main__":
    catalog()
