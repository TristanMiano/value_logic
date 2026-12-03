"""What if the price model or the physical mix of elementary devices is unknown?"""
import numpy as np

from routing_from_reservations import ring_panel
from workshop_records import files, lamps


def rule_counts(h):
    """Signed indicator sums by old board, number of set rule bits and outside job."""
    paid = 2*lamps().astype(np.int32)-1
    weight = np.array([i.bit_count() for i in range(256)])
    rows = np.zeros((len(h.boards), 9, paid.shape[1]), dtype=np.int32)
    for b, (_, members) in enumerate(h.boards):
        for r in members:
            rows[b, weight[r]] += paid[r]
    return rows


def forecasts(table, theta):
    powers = np.arange(9)
    prob = theta**powers * (1-theta)**(8-powers)
    by_board = np.einsum("bwx,w->bx", table, prob, optimize=False)
    premium = (np.maximum(by_board, 0).sum(axis=0) - np.maximum(by_board.sum(axis=0), 0))/2
    return np.maximum(premium - .04, 0).mean()


def exact_subsets(archive, observed, graphs, controls):
    compatible = []
    for row, graph, control in zip(archive, graphs, controls):
        sale = set(row[observed])
        if sale.isdisjoint(row[~observed]):
            compatible.append((tuple(sorted(map(int,sale))), tuple(graph), int(control)))
    graph_ids = {g: j for j,g in enumerate(dict.fromkeys(g for _,g,_ in compatible))}
    labels = {}
    for sale, graph, control in compatible:
        labels.setdefault(sale, []).append((graph_ids[graph], control))
    print("all shape-invariant public rules consistent with observed file",
          {tuple(i+1 for i in subset): rows for subset,rows in labels.items()})
    return labels


def main():
    starts, levels, archive, graphs, controls = ring_panel()
    observed = archive[0] >= 4
    subsets = exact_subsets(archive, observed, graphs, controls)
    root = files("everyone wins")
    groups = [rule_counts(root[int(np.flatnonzero(archive[0] == j)[0])]) for j in range(7)]
    levels_as_float = np.array(list(map(float,levels)))
    assert np.allclose([forecasts(t,.5) for t in groups], levels_as_float)
    # Also verify the orbit shortcut on all 35 roots with an off-center device mix.
    alt = np.array([forecasts(t,.37) for t in groups])
    assert np.allclose([forecasts(rule_counts(r),.37) for r in root], alt[archive[0]])
    grid = np.linspace(.20,.80,1201)
    curves = np.array([[forecasts(table, t) for table in groups] for t in grid])
    for subset, config in subsets.items():
        kept, lost = list(subset), sorted(set(range(7)) - set(subset))
        gap = curves[:,kept].min(axis=1) - curves[:,lost].max(axis=1)
        active = grid[gap>1e-12]
        print("ranks, max possible fee gap, first and last sampled viable mix",
              tuple(i+1 for i in subset), round(gap.max(),7),
              (round(active[0],4),round(active[-1],4)) if len(active) else None)
        for radius in (.05,.10,.20,.30):
            inside = abs(grid-.5) < radius+1e-9
            print("  max gap across radius",radius,round(gap[inside].max(),7))
    for t in (.2,.3,.4,.45,.5,.55,.6,.7,.8):
        quotes = curves[np.argmin(abs(grid-t))]
        print("rule density, willingness to reserve, fee .067 selected ranks",t,
              np.round(quotes,5).tolist(),(np.flatnonzero(quotes>.067)+1).tolist())
    left,right = levels_as_float[3],levels_as_float[4]
    print("TV margins at fee .067 and at midpoint",min(.067-left,right-.067)/2,(right-left)/4)


if __name__ == "__main__":
    main()
