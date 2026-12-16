"""Change the interpretation of a program. P7-C003, Codex (GPT-6)."""
from pathlib import Path
import argparse
import numpy as np

from compile_values import GRID, H, ALPHA, value, shifts, best, proposal, chances
from recover import schedule
from private_prices import panel_view,cell

CORNERS = np.flatnonzero(((GRID==0)|(GRID==1)).all(axis=1))
SETS = GRID[CORNERS]
COUNTS = SETS.sum(axis=1).astype(int)
PROB = np.prod(np.where(SETS,GRID[:,None,:],1-GRID[:,None,:]),axis=-1)
assert np.allclose(PROB.sum(axis=1),1.) and np.allclose(PROB[CORNERS],np.eye(8))


def data(seed, law, amount):
    gen = np.random.default_rng(seed)
    need = gen.choice(3,(amount,len(GRID)),p=law)+1
    got = gen.random((amount,len(GRID),3))<GRID
    hits = got.sum(axis=-1)>=need
    pay = hits.mean(axis=0)
    cell_id = got @ np.array([4,2,1])
    # Each realized set has samples at least from its corner.
    freq = np.bincount(cell_id.ravel())
    logged = np.bincount(cell_id.ravel(),weights=hits.ravel())/freq
    return pay, logged


def body(seed, schedule, kind, fee=.00008, budget=96, amount=6, archive=0.,
         init=None):
    """If archive=1 the original founder ratifies every proposed change."""
    state = [] if init is None else list(init)
    history = []
    for age,law in enumerate(schedule):
        rng = np.random.default_rng([479139,seed,age])
        A, raw = proposal(rng,state,budget)
        r,logged = data([85573,seed,age],law,amount)
        if kind in ('sets','corners','records'):
            A = np.ascontiguousarray(A[:,CORNERS]) @ PROB.T
        if kind in ('corners','records'):
            evidence = logged if kind=='records' else r[CORNERS]
            A = np.vstack([A, PROB@evidence])
            raw.append('t')
        # Scoring a realized set and averaging in advance uses all
        # actual outcome probabilities, not an independence approximation
        # at the time of the correlation tests.
        target = (1.-archive)*value(state)
        target[1] += H*shifts(r)
        state,code,gain = best(state,A,raw,target,fee,True,ALPHA,H)
        history.append((value(state),code))
    return np.array([s for s,_ in history]),[a for _,a in history],state


def measure(y, kind):
    # Same marginal chances in both offers. In the first offer everyone
    # succeeds together or nobody does. In the second, one or two equally
    # likely and randomized recipients do. Each marginal is 1/2.
    if kind=='raw':
        return np.zeros(len(y))
    return y[:,CORNERS] @ np.where((COUNTS==3)|(COUNTS==0),.5,-1./6)


def run(work,i,kind,budget=96,amount=6,offset=0,count=64,extra=''):
    laws = schedule(i)[offset:offset+count]
    V, gates, words = [],[],[]
    for j,l in enumerate(laws):
        for player in (0,1):
            seed=73320000+1000*i+2*(j+offset)+player
            y,acts,st=body(seed,[l]*6,kind,budget=budget,amount=amount)
            V.append(y)
            gates.append([a.endswith('_if') for a in acts])
            words.append('|'.join(f'{k.word}:{k.weight:.6g}:{k.typed}' for k in st))
    np.savez(work/f'mean_{kind}_{budget}_{amount}_{i}{extra}.npz',
             values=V,laws=laws,gates=gates,words=words)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('work',type=Path)
    p.add_argument('label',choices=['sets','corners','records','data','long','plain'])
    args=p.parse_args()
    for i in range(6):
        group=args.label
        run(args.work,i,'raw' if group in ('data','long','plain') else group,
            768 if group=='long' else 96,96 if group=='data' else 6)
        print(group,i,flush=True)
