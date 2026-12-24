"""Where pressure changed in the replay of alarm.py. Codex (GPT-6)."""
import argparse
from copy import deepcopy
import csv
from pathlib import Path

import numpy as np

from cases import Law, W, outcomes
from evolve import reproduce, save
from alarm import N, M, START, FIRST, NEXT, LAST, Variants, tickets, rates


def replay(folder):
    with (folder/'alarm.csv').open(encoding='utf8') as f:
        archive = {r['arm']:r for r in csv.DictReader(f)}
    rows = []
    for arm in 'HL':
        b,wage,split = START[arm]
        rng = Variants()
        rng.deck = tickets(b)
        born = rng.integers(0,16,(N,M))*W**2
        scarce,frequent = [Law(k,.5,split=split,bonus=wage) for k in (9,1)]
        rare_pressure,data = rates(scarce)
        for _ in range(FIRST):
            born = reproduce(born,rare_pressure,rng)
        rng.deck = tickets(4)
        prior = outcomes(scarce)
        scaling = .5-.5**9
        conditions = dict(
            rare=rare_pressure,
            active=np.exp(8*(prior['net']+scaling*.32*prior['W'])),
            retired=np.exp(8*(prior['net']+scaling*(wage-.32)*prior['R'])),
            frequent=rates(frequent)[0])
        for name,pressure in conditions.items():
            population = born.copy()
            follow = deepcopy(rng)
            scores = {k:np.zeros(N) for k in ('A','F','Y','R')}
            for i in range(NEXT):
                population = reproduce(population,pressure,follow)
                if i>=NEXT-LAST:
                    for k in scores:
                        scores[k] += data[k][population].sum(1)/(M*LAST)
            if name in ('rare','frequent'):
                for k,col in scores.items():
                    assert abs(float(archive[arm+name[0]][k])-col.mean())<1e-7
            rows.append(dict(arm=arm,update=name,**{k:v.mean() for k,v in scores.items()}))
    save(folder,'stress.csv',rows)


if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('out',type=Path)
    replay(parser.parse_args().out)
