"""Exhaust the edge/anchor observation classes and run a revisable courier example."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product


def components(nodes, edges):
    pending = set(nodes)
    groups = []
    while pending:
        group = {pending.pop()}
        while True:
            grown = group | {v for edge in edges if group.intersection(edge) for v in edge}
            if grown == group:
                break
            group = grown
        pending -= group
        groups.append(group)
    return groups


def signature(signs, edges, anchors):
    return tuple(signs[i] * signs[j] for i, j in edges) + tuple(signs[i] for i in anchors)


def graph_test(n):
    nodes = tuple(range(n))
    directions = tuple(product((-1, 1), repeat=n))
    all_edges = tuple(combinations(nodes, 2))
    cases = 0
    for edge_flags in product((False, True), repeat=len(all_edges)):
        edges = tuple(edge for edge, use in zip(all_edges, edge_flags) if use)
        groups = components(nodes, edges)
        for flags in product((False, True), repeat=n):
            anchors = tuple(i for i in nodes if flags[i])
            predicted = 2 ** sum(not group.intersection(anchors) for group in groups)
            sizes = Counter(signature(x, edges, anchors) for x in directions)
            assert set(sizes.values()) == {predicted}
            cases += 1
    return cases


def adaptive_club(signs, rounds):
    edges = ((0, 1), (1, 2), (3, 4))
    receipts = []
    for t in range(rounds):
        # The current evaluator replaces its edge priority after the last comparison.
        edge_index = (t + sum(r[1] for r in receipts)) % len(edges)
        i, j = edges[edge_index]
        agree = int(signs[i] == signs[j])
        receipts.append((edge_index, agree))
        if not agree:
            signs[i] = signs[j]  # local revision in this specified club
    return receipts, signs


def purchase(end):
    # Staying home is free. Both signed trips cost the same real fee.
    returns = {0: F(0)}
    for trajectory in (-1, 1):
        returns[trajectory] = F(trajectory == end, 5) - F(1, 20)
    return max(returns, key=returns.get)


def main():
    print("all four-courier graph and anchor menus", graph_test(4))
    edges = ((0, 1), (1, 2), (3, 4))
    for initial in product((-1, 1), repeat=5):
        flipped = [-v if i < 3 else v for i, v in enumerate(initial)]
        log, final = adaptive_club(list(initial), 8)
        other_log, other_final = adaptive_club(flipped, 8)
        assert log == other_log and final[0] == -other_final[0]
        assert purchase(final[0]) == -purchase(other_final[0]) != 0
        assert signature(final, edges, ()) == signature(other_final, edges, ())
        assert signature(final, edges, (0,)) != signature(other_final, edges, (0,))
    for horizon in (10, 100):
        accuracy = 1 - (1 - F(1, 100))**horizon / 2
        print("one percent revealing sensor", horizon, round(float(accuracy), 6))
    print("opposite paid trips and matched adaptive receipts for all 32 starting states")


if __name__ == "__main__":
    main()
