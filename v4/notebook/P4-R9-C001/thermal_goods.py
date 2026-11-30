"""Boundary response of a material chain, with exact polynomial identity checks."""

from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations

import numpy as np

from pattern_edits import components
from patterns import balanced, orbit, signature
from worst_viewer import WORDS


def determinant(word, conductance):
    g = [1 if c == "0" else conductance for c in word]
    prev, current = [], [1]
    for i in range(len(g)-1):
        nxt = [0]*(len(current)+1)
        for k, v in enumerate(current):
            nxt[k] += (g[i]+g[i+1])*v
            nxt[k+1] += v
        for k, v in enumerate(prev):
            nxt[k] -= g[i]**2*v
        prev, current = current, nxt
    return current


@cache
def response(word):
    # Twelve scalar evaluations determine each polynomial in conductance ratio.
    return tuple(zip(*(determinant(word, g) for g in range(1,len(word)+1))))


def step_response(word, ratio, times):
    g = np.array([1 if c == "0" else ratio for c in word], dtype=float)
    L = np.diag(g[:-1]+g[1:]) - np.diag(g[1:-1],1) - np.diag(g[1:-1],-1)
    source = np.zeros(len(g)-1)
    source[0] = g[0]
    eig, vec = np.linalg.eigh(L)
    temps = vec @ ((vec.T @ source / eig)[:,None]*(1-np.exp(-eig[:,None]*times)))
    equilibrium = np.linalg.solve(L, source)
    return g[-1]*temps[-1], g[0]*(1-temps[0]), equilibrium


def diagnose(words):
    times = np.array([1., 3., 10., 30., 100.])
    for w in words:
        poly = determinant(w,2)
        far, near, _ = step_response(w,2,times)
        reverse,_,_ = step_response(w[::-1],2,times)
        assert np.allclose(far, reverse, atol=1e-13)
        assert abs(far[-1]-2/18)<1e-4
        print(w, "delay per unit capacitance", F(poly[1], poly[0]), "out / in at t=10",
              round(far[2], 8), round(near[2],8))
    _, _, t0 = step_response(words[0],2,times)
    _, _, t1 = step_response(words[-1],2,times)
    delta = abs(t0-t1)
    print("first/last max internal DC gap, node", round(delta.max(),6), int(delta.argmax())+1)


def catalog():
    pool = defaultdict(list)
    for w in balanced(12):
        pool[signature(w,3)].append(w)
    for order in (0,1,2,3,5,11):
        groups = defaultdict(list)
        for local, words in pool.items():
            for w in words:
                groups[local,response(w)[:order+1]].append(w)
        participating, editable, count = set(), set(), 0
        example = None
        for group in groups.values():
            for a,b in combinations(sorted(group),2):
                if int(b,2) in orbit(a):
                    continue
                participating.update((a,b))
                count += 1
                if example is None or (a,b)<example:
                    example=a,b
            for component,_ in components(group,3):
                if len({min(orbit(w)) for w in component}) > 1:
                    editable.update(component)
        print("matched order, pairs, strips, connected throughout (width 3), pair",
              order,count,len(participating),len(editable),example)
        if order in (1,2,11) and example:
            diagnose(example)


if __name__ == "__main__":
    print("preselected visible triple")
    diagnose(WORDS)
    catalog()
