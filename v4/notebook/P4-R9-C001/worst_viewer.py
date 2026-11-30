"""Worst-class recognition for the equal-cost triple at a fixed four-tile view."""

from itertools import product

import numpy as np
from scipy.optimize import linprog

from seeing_patterns import poses


WORDS = ("001001011011", "001001101011", "001011001011")
OFFSETS = (0, 3, 6, 9)


def classes(error):
    counts = []
    for word in WORDS:
        bits = poses(word)[:, OFFSETS]
        hist = np.bincount(bits @ (1<<np.arange(4)), minlength=16)
        weight = np.array([[error**((a^b).bit_count())*(10-error)**(4-(a^b).bit_count())
                            for b in range(16)] for a in range(16)], dtype=np.int64)
        counts.append(weight @ hist)
    # Pool response words having identical likelihoods under every good.
    y, multiples = np.unique(np.array(counts).T, axis=0, return_counts=True)
    return y.T*multiples/(48*10**4)


def repeat_observation(base, times):
    likelihood = np.ones((3,1))
    for _ in range(times):
        likelihood = (likelihood[:, :, None]*base[:, None, :]).reshape(3,-1)
    return likelihood[:, likelihood.max(axis=0)>0]


def guaranteed(likelihood):
    goods, outcomes = likelihood.shape
    eq = np.zeros((outcomes, goods*outcomes+1))
    lower = np.zeros((goods, goods*outcomes+1))
    for j in range(goods):
        where = slice(j*outcomes,(j+1)*outcomes)
        eq[:, where] = np.eye(outcomes)
        lower[j, where] = -likelihood[j]
    lower[:, -1] = 1
    objective = np.zeros(goods*outcomes+1)
    objective[-1] = -1
    sol = linprog(objective, A_ub=lower, b_ub=np.zeros(goods), A_eq=eq, b_eq=np.ones(outcomes),
                  bounds=(0,1), method="highs")
    assert sol.success
    rule = sol.x[:-1].reshape(goods,outcomes)
    per_good = (rule*likelihood).sum(axis=1)
    assert abs(per_good.min()+sol.fun)<1e-8
    return per_good


if __name__ == "__main__":
    for error in (0,1,2):
        base = classes(error)
        for n in (1,2,3):
            likelihood = repeat_observation(base,n)
            per_good = guaranteed(likelihood)
            print("error, remounts, worst and uniform-prior optimal average",
                  error/10, n, round(per_good.min(),6), round(likelihood.max(axis=0).sum()/3,6))
