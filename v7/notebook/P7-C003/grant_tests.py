"""Frozen comparisons and alternative mechanisms. Codex (GPT-6)."""
import sys
from pathlib import Path
import numpy as np
from scipy.stats import beta

from grants import TRACK, WORLDS, SPEC, score
from measure import contrasts, table


def pair(x):
    return x.reshape(-1,2).mean(axis=1)


def joint(x):
    return x.reshape(-1,2).all(axis=1)


def agree(a, b):
    # Fraction taking same action, on independent roles and independent
    # temptations. A unilateral transfer produces the same recipient.
    return a*(1.-b) + b*(1.-a)


def compute(folder):
    estimates = {}
    paths, summaries = [], []
    for i,world in enumerate(WORLDS):
        for f in SPEC:
            raw = np.load(folder/f'grant_{i}_{f}.npz')['history']
            for clock, pool in zip(TRACK,raw):
                out = score(pool,world,f,True)
                actual = out['donations'].reshape(-1,2)
                choice = out['q'].reshape(-1,2)
                # Same price across a matched pair, both installed and free.
                overlap = np.abs(choice[:,1]-choice[:,0])
                stats = {k:v.mean() for k,v in out.items()}
                row = dict(index=i, tech=world[0], rate=world[1], subsidy=world[2],
                           form=f, generation=clock, **stats,
                           abs_M=np.abs(out['M']).mean(),
                           pair_M=np.abs(np.diff(out['M'].reshape(-1,2),axis=1)).mean(),
                           paired_free_agree=overlap.mean(),
                           same_recipient=agree(actual[:,0],actual[:,1]).mean(),
                           both_hold=out['accept'].reshape(-1,2).prod(axis=1).mean(),
                           strong=(out['q']>.9).mean())
                if clock==64:
                    estimates[i,f] = out
                    summaries.append(row)
                if f=='personal':
                    paths.append(row)
    table(folder,'grant_choice',summaries)
    table(folder,'grant_path',paths)
    return estimates


def forecast(folder,u):
    def v(i,k='profit',f='personal'):
        return u[i,f][k]
    tests = [
        ('any_bid',pair(v(0,'M')),'>',.05),
        ('all_bid',pair(v(1,'M')),'<',-.09),
        ('control',pair(abs(v(2,'M'))),'<',.025),
        ('retain',joint(v(0,'buy')),'>',.80),
        ('both_give_and_sell',joint(v(1,'sell')&(v(1,'q')>.8**2)),'>',.70),
        ('benefit_any',pair(v(0)-v(0,f='outcomes')),'>',.00025),
        ('benefit_all',pair(v(1)-v(1,f='outcomes')),'>',.001),
        ('context',pair(sum(abs(v(i)-v(i,f='degrees')) for i in (0,1))*.5),'<',.0003),
        ('less_generous',pair(v(3,'q')-v(4,'q')),'>',.30),
        ('take_more',pair(v(4,'accept')-v(3,'accept')),'>',.10)]
    rows = contrasts(folder,'grant_tests',tests)
    print(sum(z['cleared'] for z in rows),'of',len(tests))
    extra = []
    for label,x,_,_ in tests[3:5]:
        n, k = len(x), x.sum()
        extra.append(dict(outcome=label,count=k,n=n,
                          lower=beta.ppf(.0025,k,n-k+1) if k else 0.,
                          upper=beta.ppf(.9975,k+1,n-k) if k<n else 1.))
    table(folder,'grant_counts',extra)


if __name__=='__main__':
    root = Path(sys.argv[1])
    forecast(root,compute(root))
