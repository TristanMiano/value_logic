"""Which release payments could be corrected at no new information cost? Codex (GPT-6)."""
from pathlib import Path
import argparse
import csv

import numpy as np

from cases import CASES, GENOMES, MENU, RULES, READ, W, outcomes
from evolve import N, M, T, LAST, SEED, reproduce, save


def payments(law):
    # Each row is one protocol, each column one combination of teacher and river.
    rules = np.stack([RULES[r^h] for r in range(2) for h in range(2)],axis=1)
    role = np.array([0,0,1,1])
    gates = MENU[rules,0]
    active = MENU[rules,role+1] == 1
    stamp = MENU[rules,role+3] == 1
    informed = gates >= 2
    optional = (gates==1) & (not law.split)
    canceled = (active & ~stamp).any(axis=1,keepdims=True)
    # Keep every active decision and fee, adding free coverage fields and
    # suppressing all release stamps after paid or freely available inspections.
    fixed = []
    for original in range(W):
        gate,a,b,c,d = MENU[original]
        new = 3 if gate==1 and not law.split else gate
        fixed.append(next(i for i,(g,x,y,z,w) in enumerate(MENU)
                          if g==new and x==a and y==b and
                          z==(0 if new>1 else c) and w==(0 if new>1 else d)))
    fixed = np.asarray(fixed)
    alt = (READ*W + fixed[RULES[1]])*W+fixed[RULES[0]]
    scores = outcomes(law)
    for key in ('fee','role','A','X','W'):
        np.testing.assert_array_equal(scores[key][alt],scores[key])
    repair = (stamp & (informed | optional)).mean(axis=1)
    np.testing.assert_array_equal(scores['R']-scores['R'][alt],repair)
    diff = scores['net'][alt]-scores['net']
    np.testing.assert_allclose(diff, (.32-law.bonus)*(.5**law.jobs)*repair,atol=1e-12)
    # Store integer counts over the four contracts, apart from expected earnings.
    return {k:s.sum(axis=1) for k,s in dict(
        R=stamp, see=stamp & informed, add=stamp & ~active,
        free=stamp & optional, extra=stamp & ~(optional | informed),
        repeat=stamp & active & informed, elsewhere=stamp & active & informed & canceled,
        exact=stamp & active & informed & canceled & scores["F"][:,None]).items()}


def analyze(folder):
    with (folder/'history.csv').open(encoding="utf8") as f:
        original = {(r['case'],r['generation']):float(r['R']) for r in csv.DictReader(f)}
    rows = []
    for name in ('S','N','D','D_split','D_bonus'):
        law = CASES[name]
        counts = payments(law)
        weight = np.exp(law.selection*outcomes(law)['net'])
        rng = np.random.default_rng(SEED)
        a = rng.integers(0,16,(N,M))*W**2
        totals = np.zeros(len(GENOMES),dtype=int)

        def observe(generation,freq):
            data = {k:(v@freq)/(4*freq.sum()) for k,v in counts.items()}
            assert abs(data['R']-original[name,str(generation)])<1e-7
            assert abs(data['R']-data['see']-data['free']-data['extra'])<1e-12
            assert abs(data['see']-data['add']-data['repeat'])<1e-12
            gain = (data['free']+data['see'])*(.32-law.bonus)*.5**law.jobs
            rows.append(dict(case=name,generation=generation,**data,net_gain=gain))

        for t in range(1,T+1):
            a = reproduce(a,weight,rng)
            if t in (128,256,512):
                observe(t, np.bincount(a.ravel(),minlength=len(GENOMES)))
            if t>T-LAST:
                totals += np.bincount(a.ravel(),minlength=len(GENOMES))
        observe('late',totals)
    save(folder,'access.csv',rows)


if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('out',type=Path)
    analyze(parser.parse_args().out)
