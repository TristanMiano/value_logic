"""Evolve an undivided recurrent rule in an island economy. Paired replicates."""
import argparse
from pathlib import Path
import time

from numba import njit, prange, set_num_threads
import numpy as np

from support import child, stamp

# mismatch (-1 for fixed price, -2 for fixed negative), care, visibility, memory, mixing
TASKS = dict(
    fixed=(-1, 0., .78, 1, 0),
    penalty=(-2, 0., .78, 1, 0),
    peg=(0., 0., .78, 1, 0),
    rare=(.01, 0., .78, 1, 0),
    few=(.05, 0., .78, 1, 0),
    some=(.20, 0., .78, 1, 0),
    open=(.50, 0., .78, 1, 0),
    care=(.50, .8, .78, 1, 0),
    harm=(.50, -.8, .78, 1, 0),
    peggedCare=(0., .8, .78, 1, 0),
    hidden=(.50, 0., .25, 1, 0),
    current=(.50, 0., .78, 0, 0),
    all=(.50, 0., 1., 1, 0),
    mixedPeg=(.0, 0., .78, 1, 1),
    mixedOpen=(.50, 0., .78, 1, 1),
    mixedCare=(.50, .8, .78, 1, 1),
)

# Probability of redrawing both goods, probability of a special shell quote on
# redraw, absolute special price. No extra random draws in the base case.
VARIANTS = dict(
    slow=(.05,0.,0.), fast=(.70,0.,0.), independent=(1.,0.,0.),
    scarce=(.30,.015,0.), close=(.30,.20,0.), near=(.30,.20,.10),
    closeCare=(.30,.20,0.), closeHarm=(.30,.20,0.),
    fastCare=(.70,0.,0.), hiddenCare=(.30,0.,0.),
    slowClose=(.05,.20,0.), fastClose=(.70,.20,0.),
    hiddenClose=(.30,.20,0.), allClose=(.30,.20,0.))
for name in VARIANTS:
    source = ('harm' if name.endswith('Harm') else
              'care' if name.endswith('Care') else 'open')
    p = list(TASKS[source])
    if name.startswith('hidden'):
        p[2] = .25
    if name.startswith('all'):
        p[2] = 1.
    TASKS[name] = tuple(p)


def basis(mixing):
    # Physical quantities -> sensory representation. Also use for the price reports.
    if not mixing:
        return np.eye(4)
    return np.array([[1,1,1,1],[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]],float)*.5


@njit(cache=True)
def sphere():
    x = np.random.randn(4)
    return x / np.sqrt(np.sum(x*x))


@njit(cache=True)
def prices(gap, a, b):
    if gap < 0:
        return (1. if gap == -1 else -1.), a
    return a, (-a if b < gap else a)


@njit(cache=True)
def issue(basis, show, r, s, h):
    obs = np.empty(4)
    for i in range(4):
        obs[i] = (basis[i,0]*show + basis[i,1]*show*r +
                  basis[i,2]*show*s + basis[i,3]*h)
    return obs


@njit(cache=True)
def react(g, state, obs, nxt):
    for i in range(4):
        z = g[i,1]
        for j in range(4):
            z += g[i,j+2]*state[j] + g[i,j+6]*obs[j]
        nxt[i] = np.tanh(z)


@njit(cache=True)
def play(pop, gap, care, vis, basis, days, trades, rates):
    n = len(pop)
    w = np.tanh(pop[:,:,0])
    nxt = np.empty_like(w)
    earnings = np.zeros(n)
    volume = 0.
    r, s, base = 0., 0., 0.
    for t in range(days):
        if t == 0 or np.random.rand() < rates[0]:
            r, s = prices(gap, 1. if np.random.rand() < .5 else -1., np.random.rand())
            if rates[1] and np.random.rand() < rates[1]:
                r *= rates[2]
        if t == 0 or np.random.rand() < .25:
            base = 1. if np.random.rand() < .5 else -1.
        h = .75*base - 1.5*volume
        obs = issue(basis, 1. if np.random.rand() < vis else 0., r, s, h)
        for k in range(n):
            react(pop[k], w[k], obs, nxt[k])
        w, nxt = nxt, w
        volume = 0.
        for _ in range(trades):
            x = sphere()
            offer = basis @ x
            value = x[0] + (r+care)*x[1] + s*x[2] + h*x[3]
            total = 0.
            for k in range(n):
                bid = 0.
                for j in range(4):
                    bid += w[k,j]*offer[j]
                sign = 1. if bid >= 0 else -1.
                earnings[k] += sign*value
                total += sign
            volume += total*x[3]/(n*trades)
    return earnings/(days*trades)


@njit(cache=True)
def spawn(genomes, score, memory):
    n = len(genomes)
    nxt = np.empty_like(genomes)
    # One elite. Four-way tournaments from the whole population.
    for i in range(n):
        if i == 0:
            nxt[i] = genomes[np.argmax(score)]
            continue
        k = np.random.randint(n)
        for _ in range(3):
            y = np.random.randint(n)
            if score[y] > score[k]:
                k = y
        scale = .09 if np.random.rand() < .75 else .40
        for j in range(4):
            for t in range(10):
                a = genomes[k,j,t]
                if np.random.rand() < .105:
                    a = min(4., max(-4., a + np.random.randn()*scale))
                nxt[i,j,t] = a if memory or t < 2 or t >= 6 else 0.
    return nxt


@njit(cache=True)
def evolve(seed, gap, care, vis, memory, mix, gens, n, days, trades, rates):
    np.random.seed(seed)
    pop = np.random.randn(n,4,10)*.4
    if not memory:
        pop[:,:,2:6] = 0.
    champions = np.empty((len(gens),4,10))
    result = np.empty((len(gens),2))
    idx = 0
    for g in range(gens[-1]+1):
        score = play(pop, gap, care, vis, mix, days, trades, rates)
        if g == gens[idx]:
            champions[idx] = pop[np.argmax(score)]
            result[idx,0] = score.mean()
            result[idx,1] = score.max()
            idx += 1
        if g < gens[-1]:
            pop = spawn(pop, score, memory)
    return champions, result


@njit(cache=True,parallel=True)
def many(seeds, gap, care, vis, memory, mix, gens, n, days, trades, rates):
    pop = np.empty((len(seeds),len(gens),4,10))
    fit = np.empty((len(seeds),len(gens),2))
    for i in prange(len(seeds)):
        pop[i], fit[i] = evolve(seeds[i], gap, care, vis, memory, mix, gens, n, days, trades, rates)
    return pop, fit


def simulate(out, seed, count, tasks, gens, n=56, days=40, trades=8):
    seeds = np.asarray([child(seed,i) for i in range(count)],np.int64)
    assert len(np.unique(seeds)) == count
    for name in tasks:
        t0 = time.perf_counter()
        gap,care,vis,mem,mode = TASKS[name]
        rates = VARIANTS.get(name,(.30,0.,0.))
        pop,fit = many(seeds,float(gap),care,vis,mem,basis(mode),np.array(gens),n,days,trades,rates)
        print(name, round(time.perf_counter()-t0,2), fit.mean(axis=0)[:,0].round(3), flush=True)
        stamp(out,'island_'+name, pop=pop, fit=fit, gens=gens, seeds=seeds,
              task=name, n=n, days=days, trades=trades, key=seed)


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('out',type=Path)
    p.add_argument('--key',type=int,required=True)
    p.add_argument('--count',type=int,default=16)
    p.add_argument('--threads',type=int,default=10)
    p.add_argument('--gens',type=int,nargs='+',default=[0,40,200,600])
    p.add_argument('--tasks',nargs='+',default=tuple(TASKS))
    a = p.parse_args()
    set_num_threads(a.threads)
    simulate(a.out,a.key,a.count,a.tasks,a.gens)
