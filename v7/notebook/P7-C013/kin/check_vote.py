"""Independent scalar tests of votes, and a linear program for payoff separation."""
from pathlib import Path
from itertools import product
import argparse
import csv
import math
import warnings

import numpy as np
from scipy.optimize import OptimizeWarning, linprog

from check_mark import rules
from vote import ask,holder,trial,SIZE,TESTS


def prices():
    x = .75
    premiums = np.array([[[0.,.110,.01],[.10,.123,-.12]]])
    for s,p,a in product((.014,.245,.375,.5,.935),(.1,.8,.55),(0.,.17,.5,.92,1.)):
        z = x-s*(x-.25)
        rates = rules(x,z,a,1-a)[None]
        # Infer the expected difference from the noise amount needed to reverse it.
        def observed(j,t):
            left,right = -1.,1.
            for _ in range(42):
                mid=(left+right)/2
                vote=holder(rates,premiums,np.array([p]),np.array([p]),np.full((1,5,1),mid))
                if vote(j,np.array([t]))[0]:
                    right=mid
                else:
                    left=mid
            return -(left+right)/2
        for t in (.001,.25,.66,.95):
            expected = (1-p)*(x-.25)*(t-s)/(3*(2-t))
            assert abs(observed(1,t)-expected)<1e-10
        assert abs(observed(4,.5)-(1-p)*(.110-.123-.05)/2)<1e-10
        vote=holder(rates,premiums,np.array([p]),np.array([p]),np.zeros((1,5,1)))
        pred, direct = ask(vote,1)
        assert abs(pred[0]-s)<=1/32+1e-10 and not direct[0]


def margin(t):
    # Optimize directly in the two distributions on 2 records x 2 rates x 3 mandates.
    # Last variable is the lesser of the two bare/full recommendation coefficients.
    shape = (2,2,2,3)
    index = np.arange(24).reshape(shape)
    direction = np.zeros((2,2,3,25))
    for e,j,r in product(range(2),range(2),range(3)):
        direction[e,j,r,index[0,e,j,r]]=1.
        direction[e,j,r,index[1,e,j,r]]=-1.
    eq = [*direction.sum(axis=1).reshape(-1,25),  # arbitrary fixed premiums
          *direction.sum(axis=2).reshape(-1,25),  # fixed exposure and record marginals
          *((1-t)*direction[0,0,:2]+direction[1,0,:2])]  # switch at t for either motive
    target = [0.]*len(eq)
    for choice in (0,1):
        v=np.zeros(25)
        v[index[choice].ravel()] = 1.
        eq.append(v)
        target.append(1.)
    limit = -direction[0,0,:2]
    limit[:,-1] = 1.
    goal = np.zeros(25)
    goal[-1] = -1.
    with warnings.catch_warnings():
        warnings.filterwarnings('ignore', 'Unrecognized options detected.*threads', OptimizeWarning)
        answer = linprog(goal, A_eq=eq, b_eq=target, A_ub=limit, b_ub=[0.,0.],
                         options={'presolve':True, 'threads':1})
    assert answer.success and abs(answer.fun + 1/(4*(2-t)))<1e-9


def measurements(folder):
    def table(path):
        with (folder/path).open(encoding='utf8') as f:
            return list(csv.DictReader(f))
    data,bounds,pairs = table('votes.csv'),table('vote_bounds.csv'),table('vote_pairs.csv')
    redo,units = trial()
    assert len(pairs)==SIZE and len(bounds)==len(TESTS) and len(data)==len(redo)
    np.testing.assert_array_equal(units,[[int(v) for v in row.values()] for row in pairs])
    for (test,margin0,width),row in zip(TESTS,bounds):
        assert test==row['test']
        mean = sum(int(d[test]) for d in pairs)/SIZE
        lower = mean-width*math.sqrt(math.log(100)/(2*SIZE))
        assert abs(mean-float(row['mean']))<1e-7 and abs(lower-float(row['lower']))<1e-7
        assert margin0==float(row['margin']) and int(row['cleared'])==int(lower>margin0)
    for a,b in zip(data,redo):
        for key,v in b.items():
            if isinstance(v,str):
                assert a[key]==v
            else:
                assert abs(float(a[key])-v)<1e-7


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('out',type=Path)
    folder=parser.parse_args().out
    prices()
    for step in range(1,16):
        margin(step/16)
    measurements(folder)
    print('Prices, 15 lottery optima, joint bounds and empirical replay OK')
