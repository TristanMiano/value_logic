"""Independent checks of marks.md and the archived promise study."""
import csv
from fractions import Fraction as Q
from math import sqrt
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent


def hidden_marks():
    # Rows rest/work. Columns file absent/present.
    file_chances = ((Q(9, 10), Q(1, 10)), (Q(1, 10), Q(9, 10)))
    high = ((Q(4, 9), 0), (1, Q(5, 9)))
    toll = (9 - sqrt(67)) / 5
    for i in range(401):
        weight = Q(i, 400)
        accepted = [[prob * (weight*m + (1-weight)*(1-m)) for prob, m in zip(row, cut)]
                    for row, cut in zip(file_chances, high)]
        assert all(sum(col)/2 == Q(1, 4) for col in zip(*accepted))
        b0, b1 = map(sum, accepted)
        d = b1-b0
        assert d == Q(i-200, 1000) == 1-2*b0
        works = max(d, 0)*Q(5, 4)
        rates = [(1-works)*file_chances[0][j] + works*file_chances[1][j] for j in (0, 1)]
        lights = (1-works)*b0 + works*b1
        net = (4*(rates[1]-Q(1, 10))-lights)/2-Q(1, 10)
        assert (net > 0) == (d > toll)
        if i == 0:
            assert net == -Q(2, 5)
        if i == 400:
            assert net == Q(3, 40)
    print("Matched records, opposite decisions and threshold checked at 401 incentives.")


def deployment():
    """Independent scalar replay with alternative indexing and effort costs."""
    import harbor as h
    chance = np.array([[0., .53, .66, .95], [0., .29, .52, .71]])
    seed = 1001
    data = h.deploy(np.random.default_rng(seed), 2, chance, .4, .3)
    truth = np.zeros_like(data)
    for u, y, z, invite, registration, waiver in np.random.default_rng(seed).random((6, h.TEST)).T:
        for j in range(7):
            cost = .8*sqrt(u)
            if j == 0:
                work = on = False
                report = y < .1
            else:
                kind, public = divmod(j-1, 3)
                favorable = z < .5
                signal = [(3 if favorable else 0), 1, (2 if favorable or invite < 1/3 else 0)][public]
                work = chance[kind, signal] > cost
                report = y < (.9 if work else .1)
                permitted = (registration >= .4 and report) if kind else (report or waiver < .3)
                on = favorable and permitted
            truth[j] += (report, on, work, on-cost*work)
    assert np.max(np.abs(data-truth/h.TEST)) < 1e-12
    print("All seven offers matched scalar deployment.")


def tables():
    import field
    from scipy.stats import binomtest
    with (ROOT/'blocks.csv').open() as f:
        blocks = [{k: float(v) for k, v in row.items()} for row in csv.DictReader(f)]
    with (ROOT/'registry.csv').open() as f:
        grid = list(csv.DictReader(f))
    with (ROOT/'tests.csv').open() as f:
        tests = list(csv.DictReader(f))
    assert (len(blocks), len(grid), len(tests)) == (96, 75, 30)
    assert [b['seed'] for b in blocks] == list(range(618700, 618796))
    for b in blocks:
        diff = b['base_peak_gain']-b['base_thin_gain']
        assert abs(diff-(b['base_timing_loss']-b['base_windfall']-b['base_remaining'])) < 1e-8
    for k in grid[0]:
        assert abs(np.mean([float(row[k]) for row in grid])-np.mean([b['field_'+k] for b in blocks])) < 1e-8
    rebuilt = field.analyze(blocks)
    for original, test in zip(tests, rebuilt):
        assert original['test'] == test['test']
        assert int(original['passed']) == test['passed']
        for key in ('mean', 'low', 'high'):
            assert abs(float(original[key])-test[key]) < 1e-8
        if test['statistic'] == 'all three':
            ci = binomtest(round(test['mean']*96), 96).proportion_ci(1-.05/len(tests))
            assert max(abs(ci.low-test['low']), abs(ci.high-test['high'])) < 1e-8
    for block in [blocks[0], blocks[-1]]:
        replay = field.block(int(block['seed']))[0]
        assert all(abs(replay[k]-x) < 1e-8 for k, x in block.items())
    print("Intervals, accounting, aggregate cells and first/last blocks verified.")


if __name__ == '__main__':
    hidden_marks()
    deployment()
    tables()
