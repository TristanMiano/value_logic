"""Exploratory cost accounting on the same histories, per generation and job. Codex (GPT-6)."""
from pathlib import Path
import argparse

import numpy as np

from evolve import save
from town import K,SIZE,BILL,born,decision
from town_test import paths,N,SEED


def replay(name):
    rng = np.random.default_rng(SEED)
    counts = np.full((N,K,6),SIZE//6,dtype=int)
    sequence = []
    for length,method,uses,assigned in paths(name):
        for _ in range(length):
            grades,res = decision(counts,method,uses,assigned)
            sequence.append(res['gross']-BILL/uses if assigned else res['net'])
            counts = born(rng,counts,grades)
    return np.stack(sequence)


def account(folder):
    # V has the same right to buy from the archive throughout. The chosen-question
    # alternative requires an otherwise matched voluntary program with that right.
    base = replay("V")
    voluntary_choice = []
    rng = np.random.default_rng(SEED)
    counts = np.full((N,K,6),SIZE//6,dtype=int)
    for period in range(len(base)):
        grades,res = decision(counts,'choice',8,False)
        voluntary_choice.append(res['net'])
        counts = born(rng,counts,grades)
    rows = []
    for plan,alternative,bench in [('A','V',base),('C','free_choice',np.stack(voluntary_choice))]:
        diff = replay(plan)-bench
        for discount in (1.,.99,.97):
            acc = np.cumsum(diff * (discount**np.arange(len(diff)))[:,None],axis=0)
            first = np.flatnonzero(acc.mean(axis=1)>0.)
            for t in (64,192,448):
                x = acc[t-1]
                rows.append(dict(path=plan,benchmark=alternative,factor=discount,horizon=t,
                                 gain=x.mean(),sd=x.std(ddof=1),better=(x>0).mean(),
                                 initial_cross=int(first[0]+1) if len(first) else 'none'))
    save(folder,'outlay.csv',rows)


if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('out', type=Path)
    account(parser.parse_args().out)
