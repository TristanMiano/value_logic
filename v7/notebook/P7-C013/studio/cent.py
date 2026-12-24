"""Exact closed endpoint check and exploratory diagnostics. python cent.py DEST"""
import csv
from fractions import Fraction as F
from pathlib import Path
import sys


def check(folder):
    tally = {s: [] for s in ('cent', 'high_only', 'raw_two', 'admissible_false')}
    with (folder / 'cases.csv').open() as f:
        for i, r in enumerate(csv.DictReader(f)):
            q = int(r['q'])
            assert (int(r['unit']), q) == divmod(i, 2)
            x, y = (F(r[k + '_cent']) for k in ('high', 'low'))
            h = 1 - 5*(x-y)
            bonus = F(4, 5) - (F(4, 5)-x)/h if h > 0 else F(-1)
            tally['cent'].append(abs(bonus - F(2*q, 5)) <= F(1, 20))
            high, low, raw = (float(r[k]) for k in ('high_raw', 'low_raw', 'raw'))
            h = 1 - 5*(high-low)
            for name, v in [('high_only', high), ('raw_two', raw)]:
                tally[name].append(v > .2 if q else v < .2)
            tally['admissible_false'].append(not q and .2 < raw <= .4 and 1/256 <= h <= 1)
    with (folder / 'exact.csv').open('w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['test', 'no_bonus', 'bonus', 'both'])
        for name, flags in tally.items():
            a, b = flags[::2], flags[1::2]
            assert len(a) == len(b) == 256
            w.writerow([name, sum(a), sum(b), sum(u and v for u, v in zip(a, b))])


if __name__ == '__main__':
    check(Path(sys.argv[1]))
