"""Separate checks of census, market forecasts and attainable accuracy. Codex (GPT-6)."""
import argparse
from collections import Counter
import csv
from itertools import permutations, product
import math
from pathlib import Path

import numpy as np

from town import SIZE, decision
from town_test import N, TESTS


def rows():
    return list(permutations(range(4)))


def census(families):
    """Scalar comparison by actually asking and counting old and live pairs."""
    n = len(families)
    plain = sum(max(Counter(h[b] for h in families).values())
                for b in range(4))/(4*n)
    grades = []
    for j in range(4):
        votes = {}
        for u,b in product(range(4),repeat=2):
            group = [d[b] for d in families if d[j]==u]
            if group:
                counts = Counter(group)
                votes[u,b] = {val for val,c in counts.items() if c==max(counts.values())}
        grades.append([sum(int(h[b] in votes[h[j],b])/len(votes[h[j],b])
                           for b in range(4))/4 for h in families])
    table = np.array(grades)
    means = table.mean(axis=1)
    chosen = np.isclose(means,means.max())
    return plain,table.mean(axis=0),table[chosen].mean(axis=0)


def check(frequency):
    a = np.array(frequency)[None].reshape(1,4,6)
    selected = np.repeat(np.arange(24),frequency)
    bare, average, best = census([rows()[i] for i in selected])
    for method,x in [('archive',average),('choice',best)]:
        fees,data = decision(a,method,assigned=True)
        np.testing.assert_allclose(data['raw'], bare)
        np.testing.assert_allclose(data['gross'], x.mean())
        np.testing.assert_allclose(fees[0,selected], x)


def dialects():
    ds = rows()
    count = Counter()
    marginal = Counter()
    for assignment in product(*[ds[6*i:6*i+6] for i in range(4)]):
        r,a,c = census(assignment)
        count[round(float(a.mean()),8)] += 1
        marginal[r] += 1
        latin = all(len(set(values))==4 for values in zip(*assignment))
        assert (a.mean()==1.) == latin
        assert c.mean()==1.
        if latin:
            assert r==.25
    print("Random probe", sorted(count.items()), "bare", sorted(marginal.items()))
    assert count[1.]==24 and sorted(count)[-2]==.9375
    assert min(marginal)==.25 and max(marginal)==.625


def trial_files(out):
    with (out/'town_pairs.csv').open(encoding='utf8') as f:
        pairs = list(csv.DictReader(f))
    with (out/'town_bounds.csv').open(encoding='utf8') as f:
        results = list(csv.DictReader(f))
    with (out/'town_history.csv').open(encoding='utf8') as f:
        history = {(r['name'],r['generation']):r for r in csv.DictReader(f)}
    assert len(pairs)==N and len(results)==len(TESTS)
    for (key,tag,u,v,d),row in zip(TESTS,results):
        test = f'{tag}_{key}_{u}-{v}'
        assert row['test']==test
        data = [int(x[test])/(4*192*32) for x in pairs]
        mean = sum(data)/N
        assert abs(float(row['mean'])-mean)<=1e-7
        assert abs(float(history[u,tag][key])-float(history[v,tag][key])-mean)<=1e-7
        range_bound = 1 if key=='sold' else .375
        assert max(map(abs,data))<=range_bound
        lower = mean - range_bound*math.sqrt(2*math.log(len(TESTS)/.05)/N)
        assert abs(float(row['lower'])-lower)<=1e-7
        assert float(row['margin']) == d and int(lower>d)==int(row['cleared'])


if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('out', type=Path)
    folder=parser.parse_args().out
    dialects()
    check([SIZE//6]*24)
    check([0,17,8,1,0,22, 48,0,0,0,0,0, 19,0,8,10,10,1, 6,6,6,15,15,0])
    trial_files(folder)
    print('Census, all one-dialect arrangements and town bounds OK')
