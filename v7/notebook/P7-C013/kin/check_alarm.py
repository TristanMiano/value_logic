"""Check developmental biases, scoring and paired bounds. Codex (GPT-6)."""
import argparse
from collections import Counter
import csv
import itertools
from math import log, sqrt
from pathlib import Path

import numpy as np

from alarm import N, M, LAST, TESTS, tickets, rates
from cases import Law, DECK, MENU, outcomes


def laws():
    neutral = Counter(map(tuple,MENU[DECK]))
    for b in (1,4,7):
        sample = Counter(map(tuple,MENU[DECK[tickets(b)]]))
        assert set(sample)==set(neutral)
        for (gate,w0,w1,r0,r1),num in sample.items():
            if gate < 3:
                assert num==16*neutral[gate,w0,w1,r0,r1]
            else:
                assert num==(b if r0 else 8-b)*(b if r1 else 8-b)
    for wage,split in itertools.product((0.,.52),(False,True)):
        scarce,frequent = (outcomes(Law(k,.5,bonus=wage,split=split)) for k in (9,1))
        # Every change in selection pressure across duties is explicitly accounted for.
        predicted = ( .5-.5**9 )*(.32*scarce['W']+(wage-.32)*scarce['R'])
        np.testing.assert_allclose(frequent['net']-scarce['net'],predicted,atol=1e-12)
        for k in (9,1):
            law = Law(k,.5,bonus=wage,split=split)
            v = outcomes(law)
            _,d = rates(law)
            assert (d['Y']<=d['new']).all() and (d['new']<=d['R']).all()
            assert (d['Y']<=d['F']/2).all()
            winners = v['net']>=v['net'].max()-1e-12
            if not split:
                assert (v['F'][winners]==1).all()
                assert (d['Y'][winners]==(.5 if wage else 0.)).all()


def tables(folder):
    def read(name):
        with (folder/name).open(encoding='utf8') as f:
            return list(csv.DictReader(f))
    rows = {r['arm']:r for r in read("alarm.csv")}
    paired = read('alarm_pairs.csv')
    bounds = read('alarm_bounds.csv')
    assert len(rows)==9 and len(paired)==N and len(bounds)==len(TESTS)
    for (key,arm,base,margin),row in zip(TESTS,bounds):
        label = key+'_'+arm+('-'+base if base else '')
        assert row['test']==label
        sample = [int(p[label])/(4*M*LAST) for p in paired]
        assert all((0<=x<=1 if key=='F' else -.5<=x<=.5) for x in sample)
        averaged = sum(sample)/N
        low = averaged-sqrt(log(7/.05)/(2*N))
        assert abs(float(rows[arm][key])-(float(rows[base][key]) if base else 0.)-averaged)<1e-7
        assert abs(averaged-float(row['mean']))<1e-7 and abs(low-float(row['lower']))<1e-7
        assert int(row['cleared'])==int(low>margin) and margin==float(row['margin'])


if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('out',type=Path)
    laws()
    tables(parser.parse_args().out)
    print("Developmental pressures, exact optima and seven paired bounds OK")
