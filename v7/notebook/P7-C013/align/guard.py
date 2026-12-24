"""P7-C013. Exhaust the probability law with 1..4 old calendars.
Codex (GPT-6). python -B guard.py. No Monte Carlo.
"""
from itertools import combinations_with_replacement, islice
from math import factorial, sqrt
import numpy as np
from scipy.stats import binom
from estimator import moments
from option import RHO, GAP, FEE, RENT, distribution


def totals(n, years, errors=(0.,1/6)):
    m,mass,err = distribution(n,4)
    assert m==56
    vote = np.arange(m+1)
    positive = binom.pmf(vote,m,RHO)
    # Flip the public margin in the calendars where the service is wrong.
    prob = np.stack([(1-h)*positive+h*positive[::-1] for h in errors])
    sign = 2*vote-m
    choice = combinations_with_replacement(vote, years)
    guard = 2*np.arange(len(mass))<=sqrt(years)
    gains = np.array([n*GAP*(err-h)-FEE for h in errors])
    oracle = (np.maximum(0.,gains)@mass)-RENT
    freq, take, raw, safe, loss, mistake = np.zeros((6,len(errors)))
    while True:
        block = np.array(list(islice(choice,4096)))
        if not len(block):
            break
        multiplicity = np.full(len(block),factorial(years))
        run = 1
        for i in range(1,years):
            run = np.where(block[:,i]==block[:,i-1],run+1,1)
            multiplicity //= run
        p = prob[:,block].prod(axis=2)*multiplicity
        sold, gate = moments(n,m,sign[block],FEE,RENT)
        unguarded = sold*((gains*mass)@gate.T-RENT)
        guarded = sold*((gains*mass*guard)@gate.T-RENT)
        assert (unguarded<=oracle[:,None]+1e-8).all()
        assert (guarded<=oracle[:,None]+1e-8).all()
        freq += p.sum(axis=1)
        take += p@sold
        raw += (p*unguarded).sum(axis=1)
        safe += (p*guarded).sum(axis=1)
        loss += (p*(unguarded<0)).sum(axis=1)
        mistake += (p*(guarded<0)).sum(axis=1)
    assert np.allclose(freq,1,atol=1e-10,rtol=0)
    return np.column_stack((errors,oracle,take,raw,safe,loss,mistake))


if __name__=='__main__':
    print('B, error, informed, renew, raw, guarded, P(negative raw), P(negative guarded)')
    for years in [1,2,3,4]:
        for row in totals(2**20,years):
            print(years, *(round(x,7) for x in row))
