"""Independent enumerations of review and timing policies in study 6."""
import sys
from itertools import product
from pathlib import Path
import numpy as np

from seller import ledger, decisions, SETTINGS


def checks(dest, start, n):
    seeds, hidden, par, fit, data = ledger(dest, start, n)
    s = np.array([a[0] for a in SETTINGS])[None, :, None, None]
    ans = decisions(fit, s)
    rng = np.random.default_rng(10589)
    for _ in range(1024):
        j = tuple(rng.integers(fit.shape[:-1]))
        values = dict(zip(product(range(2), repeat=4), fit[j]))
        h, m, prep = SETTINGS[j[1]]
        assert data[j[0], j[1], j[3], 0].sum() == m
        # Recompute menu prices directly by visiting both receipt events.
        def valuation(plan, power=1):
            return sum(p * values[g, assignment, state, power]
                       for state, ((g, assignment), p) in enumerate(zip(plan, [h, 1-h])))
        now = {(x, y): valuation([(x, y)] * 2) for x in range(2) for y in range(2)}
        option = min(valuation([(1, e), (1, f)]) for e in range(2) for f in range(2))
        assert abs(min(now[1, 0], now[1, 1])-option-ans['wait'][j]) < 1e-8
        for power, leg in enumerate(['quiet', 'swapped']):
            costs = [valuation([(x, 1)] * 2, power) for x in range(2)]
            for fee in np.linspace(-2, 2, 101):
                if abs(fee-ans[leg][j]) > 1e-10:
                    assert (costs[0]+fee < costs[1]) == (ans[leg][j] > fee)
        for l in range(2):
            price = min(v for a,v in now.items() if a[l]) - min(v for a,v in now.items()
                                                                  if not a[l])
            assert abs(ans['base'][j][2+l]-price) < 1e-8
    print('Passed 1024 complete menu, timing and two fee-grid checks')


if __name__ == '__main__':
    checks(Path(sys.argv[1]), *map(int, sys.argv[2:]))
