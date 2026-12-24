"""Audit a candidate constitution, allow recording and practice to vary, replay bounds."""
from itertools import product
import csv
from pathlib import Path

import numpy as np
from market import C, SIG, BET, FLIP, branch, evaluate

L = .94
R = .1
OUT = (.94 * SIG / (SIG+C))**2 / (2*SIG)
COST = .003


def candidates(boundary):
    """Every pair of deterministic two-color functions and purchase rules."""
    for route in product(range(2), repeat=4):
        for actions in product(range(2), repeat=4):
            choices = np.array(actions).reshape(2, 2)
            if (choices[:, 0] < choices[:, 1]).any():
                continue  # accepting a more costly bin alone cannot be optimal
            p = choices @ np.array([boundary, 1-boundary])
            v, b, _ = evaluate(p, L, R, route)
            advantage = (b[:, None] - [boundary/2, (1+boundary)/2]) * (2*choices-1)
            margin = min(advantage.min(), min(v)-OUT-COST/SIG)
            yield margin, route, actions, v, b


def three():
    p = np.array([0., 0., .5])
    refuse = np.eye(3)[[2, 1, 0]]*.8+.2/3
    accept = np.eye(3)[[0, 0, 1]]*.8+.2/3
    mat = np.eye(3)-BET*(refuse+p[:, None]*(accept-refuse))
    count = np.linalg.solve(mat, p)
    v = np.linalg.solve(mat, p*(L-C*accept@count-p/2))
    b = L-C*accept@count+BET*(accept-refuse)@v
    assert np.ptp(accept@p) == 0.
    assert (b[:2] < .25).all() and .25 < b[2] < .75 and min(v)>OUT+COST/SIG
    print("Three states. Value, bid, count after change, immediate after change")
    print(np.stack((v, b, accept@count, accept@p), axis=1))


def bounds():
    rows = []
    with Path(__file__).with_name("signed.csv").open() as f:
        for row in csv.DictReader(f):
            if row['name'] != 'signed':
                continue
            p = np.array([float(row['p0']), float(row['p1'])])
            v, b, n = evaluate(p, L, R, FLIP)
            h = np.argmax(v)
            j = 1-h
            a = np.clip(b[j],0,1)
            error = a*(b[j]-a/2)-p[j]*(b[j]-p[j]/2)
            lower = (SIG*np.ptp(v)-error)/(C*p[h])
            actual = (1-2*R)*(n[h]-n[j])
            assert actual >= lower > 0
            rows.append([lower,actual])
    print("Schools, mean bound and mean actual, minima", len(rows), np.mean(rows,0), np.min(rows,0))


if __name__ == '__main__':
    for x in [.2,.3,1/3,.35,.4,.5,.6,.7,.8]:
        solutions = list(candidates(x))
        print("Price split", x, "passed", sum(s[0]>0 for s in solutions))
        if x == 1/3:
            assert len(solutions) == 144
            print("closest to threshold", min(abs(s[0]) for s in solutions))
            for margin, route, policy, v, b in solutions:
                if margin > 0:
                    print(route, policy, margin, v, b)
    for p in [branch(L,R), np.array([1/3,0.]), np.array([.375, 0.])]:
        v,b,_ = evaluate(p,L,R,FLIP)
        print("Cutoffs, values, bids, private precision", p, v, b, (p-b)**2/2)
    three()
    bounds()
