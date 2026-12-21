"""Arithmetic audits of the four-symbol conclusions. No simulation or fit."""
from collections import Counter
import csv
from fractions import Fraction as F
from itertools import product, permutations
from pathlib import Path
import sys

import numpy as np

sys.path.append(str(Path(__file__).resolve().parents[2] / "P7-C005"))
from book import table

TYPES = np.array(list(product([1, 9], repeat=2)), dtype=np.int64)
x, y = TYPES.T
BLOCKS = np.array(list(product(range(5), repeat=4)), dtype=np.int64)
END = BLOCKS @ np.array([10-x, x, 10-y, y])
LOSS = F(1, 950)


def words(row):
    return ''.join(map(str, row))


def mass(indices):
    """P(symbol | class) as integer numerators q over one denominator per table."""
    first, second = END[indices // 625], END[indices % 625]
    lo = np.minimum(first, second)
    hi = np.maximum(first, second)
    width = np.maximum(hi-lo, 1)
    den = width.prod(axis=1)
    q = []
    for label in range(4):
        span = np.maximum(0, np.minimum(hi, 20*(label+1))-np.maximum(lo, 20*label))
        n = np.where(lo == hi, np.minimum(lo//20, 3) == label, span)
        q.append(n * (den[:, None] // width))
    q = np.stack(q, axis=2)
    assert np.array_equal(q.sum(2), np.tile(den[:, None], 4))
    return q, den


def exact_loss(q, den, entries):
    """Full-information advantage minus that of the mixed pair judge, by role."""
    results = []
    certificate = F(1, 50)
    for j in (0, 1):
        m = q.sum(0)
        w = q.T @ np.sign(TYPES[:, j]-5)
        n = np.bincount(np.minimum(entries[1+2*j:5+2*j], 3), minlength=4)
        gain = F(0)
        for i, k in permutations(range(4), 2):
            if not m[i]*m[k]:
                continue
            # Signed gain over the indifferent bid, integrated over fees.
            r = F(int(m[i]*m[k]), int((4*den)**2))
            d = F(int(w[i]), int(10*m[i]))-F(int(w[k]), int(10*m[k]))
            e = F(int(n[i]*n[k]), 12)
            gain += (r*d)**2/(2*(r+e))
            certificate -= d**2 * (r - min(r, 3*e/16))/2
        results.append(F(1, 100)-gain)
    assert min(results) >= 0
    return results, certificate


def best():
    """Exact minimum by a safe integer filter followed by rational arithmetic."""
    values = []
    perfect = []
    for start in range(0, 5**8, 4096):
        ids = np.arange(start, min(start+4096, 5**8), dtype=np.int64)
        q, den = mass(ids)
        minority = sum(np.minimum(q[:, TYPES[:, j] == 1].sum(1),
                                  q[:, TYPES[:, j] == 9].sum(1)).sum(1)
                       for j in (0, 1))
        # For full derivation see laws.md. The threshold is 1/400.
        for i in np.flatnonzero(2*minority <= den):
            ent = np.r_[BLOCKS[ids[i]//625], BLOCKS[ids[i]%625]]
            cost, certificate = exact_loss(q[i], int(den[i]), ent)
            assert certificate >= F(1, 400)
            name = words(ent)
            values.append((sum(cost)/2, name, *cost, certificate))
            if not minority[i]:
                perfect.append(name)
    assert len(perfect) == 56 and len(values) == 216
    assert min(values)[0] == LOSS
    assert sorted((s, c0, c1) for value, s, c0, c1, _ in values if value == LOSS) == [
        ('03411340', F(0), 2*LOSS), ('04311430', 2*LOSS, F(0))]
    return sorted(values)


def weak():
    """Superset of outcome labels when the two endpoints are negligible."""
    basic = [(0, 3, c, d) for c, d in product((0, 1), (2, 3))]
    basic += [(0, 2, 1, 3), (1, 3, 0, 2), (1, 3, 0, 3)]
    result = Counter()
    for order in permutations(range(4)):
        if order[0] // 2 != order[1] // 2:
            continue
        # Decoder row i gives original high/low flags when signal i is read.
        raw = np.array([0, 1, 2, 3])
        bits = np.stack([raw//2, raw%2], 1)
        idx = np.argsort(order)
        actual = np.stack([bits[:, idx[k]//2] ^ (idx[k] % 2) for k in (0, 2)], 1)
        for head, tail in product(basic, repeat=2):
            z = np.r_[np.array(head)[idx], np.array(tail)[idx]]
            total = 0
            for j in (0, 1):
                tags = z[1+2*j:5+2*j]
                assert np.bincount(tags).max() <= 2
                high = sum(actual[tags, j])
                total += int(high*(4-high))
            result[total] += 1
    assert result == {4:12, 7:200, 8:180}
    return result


def monotone():
    """Verify the sharp bound over the 495 monotone integer instances."""
    best_gain = F(0)
    for lo in BLOCKS:
        if np.any(np.diff(lo)<0):
            continue
        for hi in BLOCKS:
            if lo[-1] > hi[0] or np.any(np.diff(hi)<0) or lo[0] == hi[-1]:
                continue
            ends = np.array([lo, hi]) @ np.array([10-x, x, 10-y, y])
            edges = sorted(set(map(int, ends.ravel())))
            gain = F(0)
            for a, b in zip(edges, edges[1:]):
                for j in (0, 1):
                    net = sum(F(int(s-5)*(b-a), 320*int(h-l))
                              for (l,h),s in zip(ends.T,TYPES[:, j])
                              if l <= a and b <= h)
                    gain += max(net, 0)
            best_gain = max(gain, best_gain)
            if words(np.r_[lo, hi]) == '01111112':
                assert gain == F(7, 225)
    assert best_gain == F(7, 225)


def inspect_runs(out):
    possible = set()
    for t, row in zip(BLOCKS, END):
        if len(set(np.minimum(row//20, 3))) == 4:
            possible.add(2*words(t))
    assert len(possible) == 8
    # Every integer champion can hide one direct contrast in each league.
    for name in possible:
        for j in (0,1):
            scores = [int(s) for s in name[1+2*j:5+2*j]]
            assert sorted(scores) == [0, 1, 3, 4]
            public = [min(s,3) for s in scores]
            direct = [F(int(s==4)-int(s==3),10) for s in scores]
            hidden = Counter()
            gain = F(0)
            for i, k in permutations(range(4), 2):
                difference = direct[i]-direct[k]
                hidden[public[i],public[k]] += difference
                gain += difference**2/12
            assert all(amount==0 for amount in hidden.values())
            assert gain == F(1,75)
    for name, x, y in [('champions', 'b4club0', 'b4club1'), ('new_schools', 'first', 'second')]:
        with (out/'tables'/(name+'.csv')).open() as f:
            rows = list(csv.DictReader(f))
        freq = Counter(r[k] for r in rows for k in (x, y))
        assert len(rows) == 128 and set(freq) == possible
        print(name, sum(row[x] == row[y] for row in rows), 'identical, counts', sorted(freq.items()))
        # Endpoints of the full four rectangles of aptitude levels,
        # with start rate zero or one. Affine interpolation covers the rest.
        a, b = np.array(list(product([3, 5, 35, 37], repeat=2))).T
        q = np.array([40-a, a, 40-b, b])
        for t in possible:
            labels = np.array(list(map(int, t))).reshape(2,4) @ q // 80
            masks = [((a > 20)==bit1) & ((b > 20)==bit2)
                     for bit1,bit2 in product((0,1),repeat=2)]
            assert all(np.ptp(labels[:,mask])==0 for mask in masks)
            assert len(set(labels.ravel()))==4
        if name == 'champions':
            for j in (0,1):
                low = np.array([list(map(int, row[f'b2club{j}'])) for row in rows])
                code = low.reshape(-1,2,4) @ q >= 160
                robust = [int((np.all(code==(axis>20),axis=(1,2)) |
                                np.all(code==(axis<20),axis=(1,2))).sum()) for axis in (a,b)]
                assert robust == ([124,0] if j == 0 else [0,123])
                print('binary robust', j, robust)
    # Replace zero-width intervals by conservative bounds on constant samples.
    rows = []
    for file in ('relay_tests','power_tests','limit_tests'):
        with (out/'tables'/(file+'_units.csv')).open() as f:
            units = list(csv.DictReader(f))
        with (out/'tables'/(file+'.csv')).open() as f:
            results = list(csv.DictReader(f))
        for row in results:
            test = row['test']
            vals = np.array([float({'True':'1','False':'0'}.get(it[test], it[test])) for it in units])
            assert abs(vals.mean()-float(row['mean'])) < 1.e-9
            if np.ptp(vals) > 1.e-10:
                continue
            # Exit is nonnegative since no fee is ever paid when g=0.
            contrast = test in ('displace', 'opportunity', 'precision', 'powers', 'atom', 'decline')
            v = vals[0]
            keep = (.025/12)**(1/len(vals))
            low = v*keep-(1-keep)*contrast
            high = v*keep+(1-keep)
            assert (low > float(row['target']) if row['direction']=='>' else high < float(row['target']))
            rows.append(dict(family=file,test=test,mean=v,lower=low,upper=high))
    table(out,'constant',rows)


if __name__ == '__main__':
    out = Path(sys.argv[1])
    monotone()
    print('Endpoints may be omitted', weak())
    values = best()
    table(out,'exact',[dict(marks=s,loss=g,league0=a,league1=b,bound=c) for g,s,a,b,c in values])
    inspect_runs(out)
