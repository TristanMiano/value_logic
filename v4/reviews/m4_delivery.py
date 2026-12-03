"""Price the W8 reservation offer when the delivery workshop can be rewired.

Run with Python and NumPy. The old quotes come from the W9 game's actual
transitions via W8. Only the transition to the new delivery is varied here.
"""

from fractions import Fraction as F
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "notebook" / "P4-R8-C001"))
from routing_from_reservations import ring_panel


def offer_costs(prices, ranks):
    """Cheapest offer producing each response pattern on the three old rings."""
    fulfillment = F(7, 100)
    best_immediate_profit = prices[-1] - fulfillment
    costs = {}
    for column in ranks.T:
        for rank, price in enumerate(prices):
            sales = tuple(column >= rank)
            sale_probability = F(sum(map(int, sales)), len(sales))
            cost = best_immediate_profit - sale_probability * (price - fulfillment)
            if sales not in costs or cost < costs[sales]:
                costs[sales] = cost
    # The high-fee file identifies a triple that sells at the highest quote on every ring.
    assert costs[(True,) * len(ranks)] == 0
    return costs


def best_net(current_chances, costs):
    """A fair prior on old rings. The delivery customer sees just the sale or refusal."""
    best = F(0)
    for sales, cost in costs.items():
        gross = F(0)
        for outcome in (False, True):
            margin = sum(
                (p - F(1, 2) for p, sold in zip(current_chances, sales) if sold == outcome), F(0)
            )
            gross += max(F(0), margin) / len(sales)
        best = max(best, gross - cost)
    return best


def main():
    starts, prices, ranks, edges, _ = ring_panel()
    assert len(starts) == 35 and len(prices) == 7
    moderate = ranks >= sum(p < F(67, 1000) for p in prices)
    assert moderate[0].sum() == 17 and len(np.unique(moderate, axis=0)) == 2520
    high = ranks == len(prices) - 1
    archives, groups, sizes = np.unique(high, axis=0, return_inverse=True, return_counts=True)
    assert len(archives) == 840 and np.all(sizes == 3) and np.all(archives.sum(axis=1) == 8)
    edge_counts = np.zeros((len(archives), edges.shape[1]), dtype=int)
    np.add.at(edge_counts, groups, edges)
    assert np.all(edge_counts == 1)

    # Relabeling sockets transfers this archive to any other. Price all 21 named requests.
    retained = groups == groups[0]
    old_edges = edges[retained].astype(int)
    costs = offer_costs(prices, ranks[retained])
    split_cost = min(cost for sales, cost in costs.items() if len(set(sales)) == 2)
    assert split_cost == F(11171, 1209600)
    cutoff = F(1, 4) + F(9, 2) * split_cost
    print(f"Foregone profit {split_cost}. Break-even carryover {cutoff} ({float(cutoff):.6f}).")
    for q in (F(0), F(1, 4), cutoff - F(1, 10000), cutoff, cutoff + F(1, 10000),
              F(3, 10), F(1, 2), F(1)):
        expected = max(F(0), (4 * q - 1) / 18 - split_cost)
        for pair in old_edges.T:
            chances = [q * int(adjacent) + (1 - q) / 3 for adjacent in pair]
            assert best_net(chances, costs) == expected
        print(f"Carryover {float(q):.6f}, optimal net {float(expected):.8f}")

    # A known cyclic replacement changes every edge, while a random redraw erases its link.
    full_net = F(1, 6) - split_cost
    for pair in old_edges.T:
        successor = np.roll(pair, -1)
        assert not np.array_equal(pair, successor)
        assert best_net(list(map(int, successor)), costs) == full_net
    print(f"Known cyclic replacement, optimal net {float(full_net):.8f}.")


if __name__ == "__main__":
    main()
