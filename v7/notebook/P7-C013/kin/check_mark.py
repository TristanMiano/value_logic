"""Check the price calculation, the observational twins and all joint bounds. Codex (GPT-6)."""
from pathlib import Path
import argparse
import csv
from itertools import permutations
import math

import numpy as np

from mark import AIM, MARKETS, forecast, study


def grade(quality, old, new):
    # One state is enough. Average over the old policy's errors and all assignments
    # of two distinct nonzero targets. The error distribution need not be symmetric.
    result = np.zeros(3)
    for winner, chance in ((0,quality),(1,1-quality)):
        for child,other in permutations((1,2,3),2):
            for index,shift in enumerate((0,child,other)):
                act = (winner+shift)%4
                result[index] += chance*(old*(act==0)+new*(act==child))/6
    return result


def rules(x,z,old,new):
    return np.array([grade(x,old,new),grade(z,old,new)])


def exact_prices(rates, premium, p):
    values = np.stack([rates+premium,p*rates+premium])
    differences = np.stack([values[:,:,0]-values[:,:,1],values[:,:,0]-values[:,:,2],
                            values[:,:,1]-values[:,:,2]], axis=-1)
    hand = values[:,0,1]-values[:,1,1]
    return differences[None], hand[None]


def identities():
    for a,b in [(1.,0.),(0.,1.),(.3,.5),(.15,.85),(.5,.5)]:
        for x,z in [(.91,.33),(.65,.26),(1.,.25),(.61,.58)]:
            rates = rules(x,z,a,b)
            premium = np.random.default_rng(4).uniform(-.15,.15,(2,3))
            prices,hand = exact_prices(rates,premium,.73)
            out = forecast(prices,hand,np.array([.73]))
            assert abs(out['ticket'][0]-premium[0,1]+premium[1,1])<1e-12
            assert abs(out['three'][0]-(x-z)/(x-.25))<1e-12
            if a!=b:
                assert abs(out['two'][0]-out['three'][0])<1e-12
    # Equal interests: equal two-authority and handoff prices, unequal dependence.
    zero = np.zeros((2,3))
    a = exact_prices(rules(.85,.55,.5,.5),zero,.5)
    b = exact_prices(rules(.60,.30,.5,.5),zero,.5)
    assert np.allclose(a[0][:,:,:,0], b[0][:,:,:,0]) and np.allclose(a[1],b[1])
    assert not np.allclose(a[0],b[0])
    # Different backup beliefs: even the extra authority leaves direct prices ambiguous.
    first = np.array([[0.,.10,0.],[0.,0.,0.]])
    adjusted = first - (rules(.925,.475,0.,1.)-rules(.70,.40,0.,1.))
    u = exact_prices(rules(.70,.40,0.,1.),first,.5)
    v = exact_prices(rules(.925,.475,0.,1.),adjusted,2/3)
    assert np.allclose(u[0],v[0]) and np.allclose(u[1],v[1])
    assert abs(adjusted[0,1]-adjusted[1,1]+.05)<1e-12
    print("Role prices, direct-interest and information twins OK")


def tables(folder):
    with (folder/'mark_pairs.csv').open(encoding='utf8') as f:
        pairs = list(csv.DictReader(f))
    with (folder/'mark_bounds.csv').open(encoding='utf8') as f:
        scores = list(csv.DictReader(f))
    with (folder/'mark.csv').open(encoding='utf8') as f:
        records = list(csv.DictReader(f))
    assert len(pairs)==MARKETS and len(scores)==len(AIM)
    for (label,threshold,width),row in zip(AIM,scores):
        col = [int(r[label]) for r in pairs]
        assert row['test']==label and max(col)-min(col)<=width
        mean = sum(col)/MARKETS
        lower = mean-width*math.sqrt(math.log(len(AIM)/.05)/(2*MARKETS))
        assert abs(float(row['mean'])-mean)<1e-7
        assert abs(float(row['lower'])-lower)<1e-7
        assert float(row['margin'])==threshold and int(row['cleared'])==int(lower>threshold)
    new,data = study()
    for r,s in zip(records,new):
        for key,v in s.items():
            assert abs(float(r[key])-v)<1e-7
    np.testing.assert_array_equal(data,[[int(v) for v in r.values()] for r in pairs])
    print("Authority estimates and all paired rows replayed")


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('out',type=Path)
    identities()
    tables(parser.parse_args().out)
